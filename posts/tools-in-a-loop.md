[category]: <> (Agents)
[date]: <> (2026/01/13)
[title]: <> (LLM Agents as Partially Observable Decision Processes (Tools in a loop))
[pandoc]: <> (--mathjax)

Last year everyone said 2025 would be "the year of agents". Looking back, I think they were half right. Agents did arrive, mostly in coding: tools that read your repository, run the tests, fix what broke and open a pull request. Research assistants that search for twenty minutes and come back with a report. Customer support bots that can actually issue a refund. But the word "agent" also got stretched until it meant nothing. I've seen it used for a chatbot with a system prompt, a cron job that calls an LLM, and a fully autonomous system that runs for hours.

So this year I want to write a proper series about agents, the way I wish someone had explained them to me: with a bit of math, some code, and an honest account of what works and what doesn't. The audience I have in mind is a final-year student who knows some probability and linear algebra, has used ChatGPT or Claude, and wonders what's actually happening when people say "agentic". If you've read my LLM series from last year, this is the sequel: that series was about how the model works inside, this one is about what you build around it.

This first post sets up the vocabulary and one piece of math that explains, I think, most of why agents are hard.

## What an agent is (the boring definition that turns out to be useful)

The cleanest definition I know is the one Simon Willison settled on after collecting dozens of competing ones: **an LLM agent runs tools in a loop to achieve a goal.** Anthropic's engineering team said something similar in their December 2024 post *Building effective agents*: agents are systems where the LLM *dynamically directs its own processes and tool usage*, as opposed to workflows, where LLMs and tools are wired together along paths that a programmer chose in advance.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="The agent loop: a goal goes into an LLM, which writes an action; a tool runs it; the observation is appended to the context and the LLM decides again, until it decides to stop and answer" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="95" width="110" height="56" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="75" y="119" text-anchor="middle" font-size="13" font-weight="600">goal</text><text x="75" y="135" text-anchor="middle" font-size="11" font-weight="400">from the user</text>
<line x1="130" y1="123" x2="185" y2="123" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="185" y="80" width="150" height="86" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="260" y="112" text-anchor="middle" font-size="13" font-weight="600">LLM policy</text><text x="260" y="128" text-anchor="middle" font-size="11" font-weight="400">reads the context,</text><text x="260" y="143" text-anchor="middle" font-size="11" font-weight="400">writes the next action</text>
<line x1="335" y1="105" x2="420" y2="60" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="420" y="30" width="160" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="500" y="54" text-anchor="middle" font-size="13" font-weight="600">tool / environment</text><text x="500" y="70" text-anchor="middle" font-size="11" font-weight="400">search, code, API, files</text>
<line x1="500" y1="86" x2="500" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="420" y="160" width="160" height="56" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="500" y="184" text-anchor="middle" font-size="13" font-weight="600">observation</text><text x="500" y="200" text-anchor="middle" font-size="11" font-weight="400">result, error, new page</text>
<line x1="420" y1="188" x2="335" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="380" y="70" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">action</text>
<text x="510" y="128" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--muted)">runs</text>
<text x="380" y="188" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">appended</text>
<line x1="260" y1="166" x2="260" y2="225" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="195" y="225" width="130" height="40" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="260" y="249.7" text-anchor="middle" font-size="13" font-weight="600">stop: answer</text>
<text x="270" y="205" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--muted)">when done</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Tools in a loop. Everything the model knows about the world arrives as text appended to its context.</figcaption>
</figure>

Three things in that picture matter.

1. **The model only sees text.** The search results, the error message from the compiler, the contents of the file: everything comes back as tokens appended to the context. The model never sees the world directly.
2. **The model chooses the next action.** Which tool, with which arguments, or whether to stop. Nobody wrote an `if` statement for that decision.
3. **It's a loop.** The number of steps isn't fixed. A simple question takes one step, a nasty bug takes eighty.

The difference between a workflow and an agent is who owns the control flow:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 190" role="img" aria-label="Left, a workflow: three steps in a fixed order chosen by the programmer. Right, an agent: an LLM chooses at run time which tool to call next" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="22" text-anchor="middle" font-size="13" font-weight="600">workflow: you draw the arrows</text>
<rect x="20" y="45" width="80" height="40" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="60" y="69.3" text-anchor="middle" font-size="12" font-weight="600">extract</text>
<rect x="110" y="45" width="80" height="40" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="150" y="69.3" text-anchor="middle" font-size="12" font-weight="600">check</text>
<rect x="200" y="45" width="80" height="40" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="240" y="69.3" text-anchor="middle" font-size="12" font-weight="600">write</text>
<line x1="100" y1="65" x2="110" y2="65" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="190" y1="65" x2="200" y2="65" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="150" y="115" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">fixed path, easy to test</text>
<text x="460" y="22" text-anchor="middle" font-size="13" font-weight="600">agent: the model draws them</text>
<rect x="410" y="45" width="100" height="40" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="460" y="69.3" text-anchor="middle" font-size="12" font-weight="600">LLM</text>
<rect x="324" y="115" width="76" height="34" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="362" y="136" text-anchor="middle" font-size="11" font-weight="600">search</text>
<line x1="435.5" y1="85" x2="362" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="422" y="115" width="76" height="34" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="460" y="136" text-anchor="middle" font-size="11" font-weight="600">code</text>
<line x1="460" y1="85" x2="460" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="520" y="115" width="76" height="34" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="558" y="136" text-anchor="middle" font-size="11" font-weight="600">ask user</text>
<line x1="484.5" y1="85" x2="558" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="460" y="175" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">path chosen at run time, step by step</text>
<line x1="300" y1="15" x2="300" y2="180" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same building blocks, different owner of the control flow.</figcaption>
</figure>

This is a spectrum, not a binary. A workflow with one "should I retry?" decision made by the LLM is slightly agentic. A coding agent that can spawn sub-agents, write its own tools and decide when it's finished is very agentic. Anthropic's advice, which I think is right, was to use the least agency that solves the problem. Workflows are cheaper, faster and much easier to test. You reach for an agent when you genuinely can't predict the steps in advance: debugging, open-ended research, anything where what you do next depends on what you just found.

## The math: an agent is a policy in a POMDP

If you've taken a reinforcement learning course, the loop above should look familiar. It's the classic agent-environment interaction, and the right formal object is a **partially observable Markov decision process** (POMDP). Let me set it up, because the notation will come back throughout the series.

A POMDP is a tuple $(\mathcal{S}, \mathcal{A}, \mathcal{O}, T, Z, R)$:

- $\mathcal{S}$: the states of the world. For a coding agent, the full state is the repository, the file system, the running processes, what the user actually wants.
- $\mathcal{A}$: actions. Tool calls with arguments, plus "write a message" and "stop".
- $\mathcal{O}$: observations. The text that comes back.
- $T(s' \mid s, a)$: how the world changes when you act. Running `rm` changes it a lot.
- $Z(o \mid s', a)$: what you get to see after acting. Usually a tiny slice of the state: one file, the last 50 lines of a log.
- $R$: the reward. In practice, did the task get done.

The agent never observes $s$. It only has the **history**

$$h_t = (g, a_1, o_1, a_2, o_2, \dots, a_{t-1}, o_{t-1}),$$

where $g$ is the goal (the user's request, plus the system prompt). An LLM agent is a policy over histories:

$$a_t \sim \pi_\theta(\,\cdot \mid h_t\,),$$

and the history *is* the context window. That's the key identification. In classical POMDP theory you'd compress the history into a **belief state** $b_t(s) = P(s_t = s \mid h_t)$, a probability distribution over what the world might look like, and act on that. An LLM does something like that implicitly: when it reads a stack trace, it updates its "beliefs" about where the bug is. But it does it inside its activations, with no guarantee of being calibrated, and with a hard limit on how much history fits.

Why is this framing useful and not just fancy notation? Because it tells you where errors come from:

- **Bad belief**: the model misread an observation, or the observation didn't contain what it needed. (Fix: better tools, better observations. That's post 4.)
- **Bad policy**: the model believed the right thing and still picked a bad action. (Fix: better prompting, examples, training. Posts 6 and 9.)
- **History too long or too noisy**: the right information is in the context but gets ignored. (Fix: context engineering. Post 2.)
- **Missing information**: the state that matters was never observed. (Fix: retrieval and memory. Posts 3 and 7.)

## Why long tasks are hard: reliability compounds

Here's the one calculation I'd like everyone building agents to have in their head.

Suppose each step of the agent is correct with probability $p$, independently. A task needs $n$ steps, and one wrong step ruins the run (deleted the wrong file, used the wrong customer ID, misread the requirement). Then

$$P(\text{clean run}) = p^n.$$

That's it. But look at the numbers:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Probability that every one of n steps is right, for per-step accuracy 0.9, 0.95, 0.99 and 0.999. At 0.95 a 50-step run succeeds 7.7 percent of the time; catching 80 percent of mistakes lifts it to 59 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="215" x2="200" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="234" text-anchor="middle" font-size="11" font-weight="400">50</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="440" y1="215" x2="440" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="234" text-anchor="middle" font-size="11" font-weight="400">150</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">200</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">25%</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="80" y1="68.8" x2="560" y2="68.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.8" x2="80" y2="68.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.8" text-anchor="end" font-size="11" font-weight="400">75%</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">number of steps n</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">probability of a clean run</text>
<path d="M80 117.5 L560 117.5" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M82.4 39.5 L84.8 57 L87.2 72.8 L89.6 87.1 L92 99.9 L94.4 111.4 L96.8 121.7 L99.2 131.1 L101.6 139.5 L104 147 L106.4 153.8 L108.8 159.9 L111.2 165.4 L113.6 170.4 L116 174.9 L118.4 178.9 L120.8 182.5 L123.2 185.7 L125.6 188.7 L128 191.3 L130.4 193.7 L132.8 195.8 L135.2 197.7 L137.6 199.4 L140 201 L142.4 202.4 L144.8 203.7 L147.2 204.8 L149.6 205.8 L152 206.7 L154.4 207.6 L156.8 208.3 L159.2 209 L161.6 209.6 L164 210.1 L166.4 210.6 L168.8 211 L171.2 211.4 L173.6 211.8 L176 212.1 L178.4 212.4 L180.8 212.7 L183.2 212.9 L185.6 213.1 L188 213.3 L190.4 213.5 L192.8 213.6 L195.2 213.8 L197.6 213.9 L200 214 L202.4 214.1 L204.8 214.2 L207.2 214.3 L209.6 214.3 L212 214.4 L214.4 214.5 L216.8 214.5 L219.2 214.6 L221.6 214.6 L224 214.6 L226.4 214.7 L228.8 214.7 L231.2 214.7 L233.6 214.8 L236 214.8 L238.4 214.8 L240.8 214.8 L243.2 214.8 L245.6 214.9 L248 214.9 L250.4 214.9 L252.8 214.9 L255.2 214.9 L257.6 214.9 L260 214.9 L262.4 214.9 L264.8 214.9 L267.2 214.9 L269.6 215 L272 215 L274.4 215 L276.8 215 L279.2 215 L281.6 215 L284 215 L286.4 215 L288.8 215 L291.2 215 L293.6 215 L296 215 L298.4 215 L300.8 215 L303.2 215 L305.6 215 L308 215 L310.4 215 L312.8 215 L315.2 215 L317.6 215 L320 215 L322.4 215 L324.8 215 L327.2 215 L329.6 215 L332 215 L334.4 215 L336.8 215 L339.2 215 L341.6 215 L344 215 L346.4 215 L348.8 215 L351.2 215 L353.6 215 L356 215 L358.4 215 L360.8 215 L363.2 215 L365.6 215 L368 215 L370.4 215 L372.8 215 L375.2 215 L377.6 215 L380 215 L382.4 215 L384.8 215 L387.2 215 L389.6 215 L392 215 L394.4 215 L396.8 215 L399.2 215 L401.6 215 L404 215 L406.4 215 L408.8 215 L411.2 215 L413.6 215 L416 215 L418.4 215 L420.8 215 L423.2 215 L425.6 215 L428 215 L430.4 215 L432.8 215 L435.2 215 L437.6 215 L440 215 L442.4 215 L444.8 215 L447.2 215 L449.6 215 L452 215 L454.4 215 L456.8 215 L459.2 215 L461.6 215 L464 215 L466.4 215 L468.8 215 L471.2 215 L473.6 215 L476 215 L478.4 215 L480.8 215 L483.2 215 L485.6 215 L488 215 L490.4 215 L492.8 215 L495.2 215 L497.6 215 L500 215 L502.4 215 L504.8 215 L507.2 215 L509.6 215 L512 215 L514.4 215 L516.8 215 L519.2 215 L521.6 215 L524 215 L526.4 215 L528.8 215 L531.2 215 L533.6 215 L536 215 L538.4 215 L540.8 215 L543.2 215 L545.6 215 L548 215 L550.4 215 L552.8 215 L555.2 215 L557.6 215 L560 215" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M82.4 29.8 L84.8 39 L87.2 47.8 L89.6 56.2 L92 64.1 L94.4 71.7 L96.8 78.8 L99.2 85.6 L101.6 92.1 L104 98.2 L106.4 104.1 L108.8 109.6 L111.2 114.9 L113.6 119.9 L116 124.7 L118.4 129.2 L120.8 133.5 L123.2 137.5 L125.6 141.4 L128 145.1 L130.4 148.6 L132.8 151.9 L135.2 155.1 L137.6 158.1 L140 160.9 L142.4 163.6 L144.8 166.2 L147.2 168.6 L149.6 170.9 L152 173.1 L154.4 175.2 L156.8 177.2 L159.2 179.1 L161.6 180.9 L164 182.6 L166.4 184.2 L168.8 185.8 L171.2 187.2 L173.6 188.6 L176 189.9 L178.4 191.2 L180.8 192.4 L183.2 193.5 L185.6 194.6 L188 195.6 L190.4 196.6 L192.8 197.5 L195.2 198.4 L197.6 199.2 L200 200 L202.4 200.7 L204.8 201.5 L207.2 202.1 L209.6 202.8 L212 203.4 L214.4 204 L216.8 204.5 L219.2 205 L221.6 205.5 L224 206 L226.4 206.5 L228.8 206.9 L231.2 207.3 L233.6 207.7 L236 208 L238.4 208.4 L240.8 208.7 L243.2 209 L245.6 209.3 L248 209.6 L250.4 209.9 L252.8 210.1 L255.2 210.4 L257.6 210.6 L260 210.8 L262.4 211 L264.8 211.2 L267.2 211.4 L269.6 211.6 L272 211.8 L274.4 211.9 L276.8 212.1 L279.2 212.2 L281.6 212.4 L284 212.5 L286.4 212.6 L288.8 212.8 L291.2 212.9 L293.6 213 L296 213.1 L298.4 213.2 L300.8 213.3 L303.2 213.3 L305.6 213.4 L308 213.5 L310.4 213.6 L312.8 213.7 L315.2 213.7 L317.6 213.8 L320 213.8 L322.4 213.9 L324.8 214 L327.2 214 L329.6 214.1 L332 214.1 L334.4 214.2 L336.8 214.2 L339.2 214.2 L341.6 214.3 L344 214.3 L346.4 214.3 L348.8 214.4 L351.2 214.4 L353.6 214.4 L356 214.5 L358.4 214.5 L360.8 214.5 L363.2 214.5 L365.6 214.6 L368 214.6 L370.4 214.6 L372.8 214.6 L375.2 214.6 L377.6 214.7 L380 214.7 L382.4 214.7 L384.8 214.7 L387.2 214.7 L389.6 214.7 L392 214.8 L394.4 214.8 L396.8 214.8 L399.2 214.8 L401.6 214.8 L404 214.8 L406.4 214.8 L408.8 214.8 L411.2 214.8 L413.6 214.8 L416 214.9 L418.4 214.9 L420.8 214.9 L423.2 214.9 L425.6 214.9 L428 214.9 L430.4 214.9 L432.8 214.9 L435.2 214.9 L437.6 214.9 L440 214.9 L442.4 214.9 L444.8 214.9 L447.2 214.9 L449.6 214.9 L452 214.9 L454.4 214.9 L456.8 214.9 L459.2 214.9 L461.6 214.9 L464 214.9 L466.4 214.9 L468.8 215 L471.2 215 L473.6 215 L476 215 L478.4 215 L480.8 215 L483.2 215 L485.6 215 L488 215 L490.4 215 L492.8 215 L495.2 215 L497.6 215 L500 215 L502.4 215 L504.8 215 L507.2 215 L509.6 215 L512 215 L514.4 215 L516.8 215 L519.2 215 L521.6 215 L524 215 L526.4 215 L528.8 215 L531.2 215 L533.6 215 L536 215 L538.4 215 L540.8 215 L543.2 215 L545.6 215 L548 215 L550.4 215 L552.8 215 L555.2 215 L557.6 215 L560 215" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<path d="M82.4 21.9 L84.8 23.9 L87.2 25.8 L89.6 27.7 L92 29.6 L94.4 31.4 L96.8 33.2 L99.2 35.1 L101.6 36.9 L104 38.6 L106.4 40.4 L108.8 42.2 L111.2 43.9 L113.6 45.6 L116 47.3 L118.4 49 L120.8 50.6 L123.2 52.3 L125.6 53.9 L128 55.5 L130.4 57.1 L132.8 58.7 L135.2 60.2 L137.6 61.8 L140 63.3 L142.4 64.8 L144.8 66.3 L147.2 67.8 L149.6 69.3 L152 70.8 L154.4 72.2 L156.8 73.6 L159.2 75 L161.6 76.4 L164 77.8 L166.4 79.2 L168.8 80.6 L171.2 81.9 L173.6 83.2 L176 84.6 L178.4 85.9 L180.8 87.1 L183.2 88.4 L185.6 89.7 L188 90.9 L190.4 92.2 L192.8 93.4 L195.2 94.6 L197.6 95.8 L200 97 L202.4 98.2 L204.8 99.4 L207.2 100.5 L209.6 101.7 L212 102.8 L214.4 103.9 L216.8 105 L219.2 106.1 L221.6 107.2 L224 108.3 L226.4 109.4 L228.8 110.4 L231.2 111.5 L233.6 112.5 L236 113.5 L238.4 114.5 L240.8 115.6 L243.2 116.5 L245.6 117.5 L248 118.5 L250.4 119.5 L252.8 120.4 L255.2 121.4 L257.6 122.3 L260 123.2 L262.4 124.2 L264.8 125.1 L267.2 126 L269.6 126.9 L272 127.7 L274.4 128.6 L276.8 129.5 L279.2 130.3 L281.6 131.2 L284 132 L286.4 132.8 L288.8 133.7 L291.2 134.5 L293.6 135.3 L296 136.1 L298.4 136.9 L300.8 137.6 L303.2 138.4 L305.6 139.2 L308 139.9 L310.4 140.7 L312.8 141.4 L315.2 142.2 L317.6 142.9 L320 143.6 L322.4 144.3 L324.8 145 L327.2 145.7 L329.6 146.4 L332 147.1 L334.4 147.8 L336.8 148.5 L339.2 149.1 L341.6 149.8 L344 150.4 L346.4 151.1 L348.8 151.7 L351.2 152.4 L353.6 153 L356 153.6 L358.4 154.2 L360.8 154.8 L363.2 155.4 L365.6 156 L368 156.6 L370.4 157.2 L372.8 157.8 L375.2 158.4 L377.6 158.9 L380 159.5 L382.4 160 L384.8 160.6 L387.2 161.1 L389.6 161.7 L392 162.2 L394.4 162.7 L396.8 163.3 L399.2 163.8 L401.6 164.3 L404 164.8 L406.4 165.3 L408.8 165.8 L411.2 166.3 L413.6 166.8 L416 167.3 L418.4 167.7 L420.8 168.2 L423.2 168.7 L425.6 169.1 L428 169.6 L430.4 170 L432.8 170.5 L435.2 170.9 L437.6 171.4 L440 171.8 L442.4 172.2 L444.8 172.7 L447.2 173.1 L449.6 173.5 L452 173.9 L454.4 174.3 L456.8 174.8 L459.2 175.2 L461.6 175.6 L464 175.9 L466.4 176.3 L468.8 176.7 L471.2 177.1 L473.6 177.5 L476 177.9 L478.4 178.2 L480.8 178.6 L483.2 179 L485.6 179.3 L488 179.7 L490.4 180 L492.8 180.4 L495.2 180.7 L497.6 181.1 L500 181.4 L502.4 181.7 L504.8 182.1 L507.2 182.4 L509.6 182.7 L512 183.1 L514.4 183.4 L516.8 183.7 L519.2 184 L521.6 184.3 L524 184.6 L526.4 184.9 L528.8 185.2 L531.2 185.5 L533.6 185.8 L536 186.1 L538.4 186.4 L540.8 186.7 L543.2 187 L545.6 187.3 L548 187.5 L550.4 187.8 L552.8 188.1 L555.2 188.3 L557.6 188.6 L560 188.9" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M82.4 20.2 L84.8 20.4 L87.2 20.6 L89.6 20.8 L92 21 L94.4 21.2 L96.8 21.4 L99.2 21.6 L101.6 21.7 L104 21.9 L106.4 22.1 L108.8 22.3 L111.2 22.5 L113.6 22.7 L116 22.9 L118.4 23.1 L120.8 23.3 L123.2 23.5 L125.6 23.7 L128 23.9 L130.4 24.1 L132.8 24.2 L135.2 24.4 L137.6 24.6 L140 24.8 L142.4 25 L144.8 25.2 L147.2 25.4 L149.6 25.6 L152 25.8 L154.4 26 L156.8 26.1 L159.2 26.3 L161.6 26.5 L164 26.7 L166.4 26.9 L168.8 27.1 L171.2 27.3 L173.6 27.5 L176 27.6 L178.4 27.8 L180.8 28 L183.2 28.2 L185.6 28.4 L188 28.6 L190.4 28.8 L192.8 29 L195.2 29.1 L197.6 29.3 L200 29.5 L202.4 29.7 L204.8 29.9 L207.2 30.1 L209.6 30.3 L212 30.4 L214.4 30.6 L216.8 30.8 L219.2 31 L221.6 31.2 L224 31.4 L226.4 31.5 L228.8 31.7 L231.2 31.9 L233.6 32.1 L236 32.3 L238.4 32.5 L240.8 32.6 L243.2 32.8 L245.6 33 L248 33.2 L250.4 33.4 L252.8 33.6 L255.2 33.7 L257.6 33.9 L260 34.1 L262.4 34.3 L264.8 34.5 L267.2 34.6 L269.6 34.8 L272 35 L274.4 35.2 L276.8 35.4 L279.2 35.5 L281.6 35.7 L284 35.9 L286.4 36.1 L288.8 36.3 L291.2 36.4 L293.6 36.6 L296 36.8 L298.4 37 L300.8 37.1 L303.2 37.3 L305.6 37.5 L308 37.7 L310.4 37.9 L312.8 38 L315.2 38.2 L317.6 38.4 L320 38.6 L322.4 38.7 L324.8 38.9 L327.2 39.1 L329.6 39.3 L332 39.4 L334.4 39.6 L336.8 39.8 L339.2 40 L341.6 40.1 L344 40.3 L346.4 40.5 L348.8 40.7 L351.2 40.8 L353.6 41 L356 41.2 L358.4 41.4 L360.8 41.5 L363.2 41.7 L365.6 41.9 L368 42.1 L370.4 42.2 L372.8 42.4 L375.2 42.6 L377.6 42.8 L380 42.9 L382.4 43.1 L384.8 43.3 L387.2 43.4 L389.6 43.6 L392 43.8 L394.4 44 L396.8 44.1 L399.2 44.3 L401.6 44.5 L404 44.6 L406.4 44.8 L408.8 45 L411.2 45.1 L413.6 45.3 L416 45.5 L418.4 45.7 L420.8 45.8 L423.2 46 L425.6 46.2 L428 46.3 L430.4 46.5 L432.8 46.7 L435.2 46.8 L437.6 47 L440 47.2 L442.4 47.3 L444.8 47.5 L447.2 47.7 L449.6 47.8 L452 48 L454.4 48.2 L456.8 48.3 L459.2 48.5 L461.6 48.7 L464 48.8 L466.4 49 L468.8 49.2 L471.2 49.3 L473.6 49.5 L476 49.7 L478.4 49.8 L480.8 50 L483.2 50.2 L485.6 50.3 L488 50.5 L490.4 50.7 L492.8 50.8 L495.2 51 L497.6 51.2 L500 51.3 L502.4 51.5 L504.8 51.6 L507.2 51.8 L509.6 52 L512 52.1 L514.4 52.3 L516.8 52.5 L519.2 52.6 L521.6 52.8 L524 52.9 L526.4 53.1 L528.8 53.3 L531.2 53.4 L533.6 53.6 L536 53.8 L538.4 53.9 L540.8 54.1 L543.2 54.2 L545.6 54.4 L548 54.6 L550.4 54.7 L552.8 54.9 L555.2 55 L557.6 55.2 L560 55.4" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<path d="M82.4 22 L84.8 24 L87.2 26 L89.6 28 L92 29.9 L94.4 31.9 L96.8 33.8 L99.2 35.7 L101.6 37.5 L104 39.4 L106.4 41.2 L108.8 43 L111.2 44.8 L113.6 46.6 L116 48.3 L118.4 50.1 L120.8 51.8 L123.2 53.5 L125.6 55.2 L128 56.8 L130.4 58.5 L132.8 60.1 L135.2 61.7 L137.6 63.3 L140 64.9 L142.4 66.5 L144.8 68 L147.2 69.6 L149.6 71.1 L152 72.6 L154.4 74.1 L156.8 75.5 L159.2 77 L161.6 78.4 L164 79.8 L166.4 81.2 L168.8 82.6 L171.2 84 L173.6 85.4 L176 86.7 L178.4 88.1 L180.8 89.4 L183.2 90.7 L185.6 92 L188 93.3 L190.4 94.5 L192.8 95.8 L195.2 97 L197.6 98.3 L200 99.5 L202.4 100.7 L204.8 101.9 L207.2 103.1 L209.6 104.2 L212 105.4 L214.4 106.5 L216.8 107.6 L219.2 108.8 L221.6 109.9 L224 111 L226.4 112 L228.8 113.1 L231.2 114.2 L233.6 115.2 L236 116.3 L238.4 117.3 L240.8 118.3 L243.2 119.3 L245.6 120.3 L248 121.3 L250.4 122.3 L252.8 123.3 L255.2 124.2 L257.6 125.2 L260 126.1 L262.4 127 L264.8 127.9 L267.2 128.8 L269.6 129.7 L272 130.6 L274.4 131.5 L276.8 132.4 L279.2 133.2 L281.6 134.1 L284 134.9 L286.4 135.8 L288.8 136.6 L291.2 137.4 L293.6 138.2 L296 139 L298.4 139.8 L300.8 140.6 L303.2 141.4 L305.6 142.1 L308 142.9 L310.4 143.6 L312.8 144.4 L315.2 145.1 L317.6 145.8 L320 146.6 L322.4 147.3 L324.8 148 L327.2 148.7 L329.6 149.4 L332 150.1 L334.4 150.7 L336.8 151.4 L339.2 152.1 L341.6 152.7 L344 153.4 L346.4 154 L348.8 154.6 L351.2 155.3 L353.6 155.9 L356 156.5 L358.4 157.1 L360.8 157.7 L363.2 158.3 L365.6 158.9 L368 159.5 L370.4 160.1 L372.8 160.6 L375.2 161.2 L377.6 161.8 L380 162.3 L382.4 162.9 L384.8 163.4 L387.2 164 L389.6 164.5 L392 165 L394.4 165.5 L396.8 166.1 L399.2 166.6 L401.6 167.1 L404 167.6 L406.4 168.1 L408.8 168.5 L411.2 169 L413.6 169.5 L416 170 L418.4 170.5 L420.8 170.9 L423.2 171.4 L425.6 171.8 L428 172.3 L430.4 172.7 L432.8 173.2 L435.2 173.6 L437.6 174 L440 174.5 L442.4 174.9 L444.8 175.3 L447.2 175.7 L449.6 176.1 L452 176.5 L454.4 176.9 L456.8 177.3 L459.2 177.7 L461.6 178.1 L464 178.5 L466.4 178.9 L468.8 179.2 L471.2 179.6 L473.6 180 L476 180.4 L478.4 180.7 L480.8 181.1 L483.2 181.4 L485.6 181.8 L488 182.1 L490.4 182.5 L492.8 182.8 L495.2 183.1 L497.6 183.5 L500 183.8 L502.4 184.1 L504.8 184.4 L507.2 184.8 L509.6 185.1 L512 185.4 L514.4 185.7 L516.8 186 L519.2 186.3 L521.6 186.6 L524 186.9 L526.4 187.2 L528.8 187.5 L531.2 187.8 L533.6 188.1 L536 188.3 L538.4 188.6 L540.8 188.9 L543.2 189.2 L545.6 189.4 L548 189.7 L550.4 190 L552.8 190.2 L555.2 190.5 L557.6 190.7 L560 191" style="fill:none;stroke:var(--yellow);stroke-width:2" stroke-dasharray="5 4"/>
<text x="132.8" y="177.9" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">0.90</text>
<text x="137.6" y="146.8" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--yellow)">0.95</text>
<text x="204.8" y="78.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">0.99</text>
<text x="440" y="27.6" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">0.999</text>
<text x="500" y="137" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--yellow)">dashed: 0.95, catch 80% of mistakes</text>
<text x="560" y="112.5" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">half</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Clean-run probability p<sup>n</sup>. The dashed curve is p = 0.95 with 80% of mistakes caught and redone, which behaves like p = 0.99.</figcaption>
</figure>

At $p = 0.95$, which sounds great for any single decision, a 10-step task succeeds 60% of the time and a 50-step task 7.7% of the time. Even at $p = 0.99$ a 100-step run is clean only 37% of the time.

A neat way to summarise a per-step accuracy is its **half-life**: the number of steps after which a clean run becomes a coin flip. Solving $p^n = 1/2$,

$$n_{1/2} = \frac{\ln 2}{-\ln p} \approx \frac{0.69}{1-p} \quad\text{for } p \text{ close to } 1.$$

The approximation uses $-\ln p \approx 1 - p$ (Taylor expansion of $\ln$ around 1). So $p = 0.99$ gives a half-life of about 69 steps, and $p = 0.999$ about 693. **Every extra "nine" of per-step reliability buys you ten times longer tasks.** That's why going from 95% to 99.9% matters far more than it looks, and why agent progress feels sudden: a model that's slightly better at each step can be dramatically better at long tasks. In the last post of this year I'll show that this simple model explains a lot about how people now measure agent progress in "hours of human work".

## Errors you notice versus errors you don't

The independence model is too pessimistic in one important way: good agents notice mistakes. The test fails, the API returns an error, the number looks absurd, so they go back and try again. Let's add that.

At each step the agent gets it right with probability $p$. If it gets it wrong, it notices with probability $d$ (the **detection rate**) and redoes the step; with probability $1-d$ the mistake slips through silently and the run is ruined. How likely is the step to end up right?

The step ends well if it succeeds on the first try, or fails-noticed-then-succeeds, or fails-noticed-fails-noticed-then-succeeds, and so on:

$$p_{\text{eff}} = p + (1-p)d\,p + \big((1-p)d\big)^2 p + \cdots = \frac{p}{1 - (1-p)d}.$$

It's a geometric series with ratio $r = (1-p)d$. The expected number of attempts per step is $1/(1-r)$, by the same argument.

With $p = 0.95$ and $d = 0.8$: $p_{\text{eff}} = 0.95/0.96 \approx 0.9896$. The dashed curve in the chart above is exactly this. A 50-step clean run goes from 7.7% to 59%, and it costs only 4% more attempts. I checked this with a direct simulation in the code below: 59.2% either way.

Here's how the half-life responds to the detection rate at a fixed $p = 0.95$:

| mistakes caught $d$ | 0% | 50% | 80% | 90% | 99% |
|---|---|---|---|---|---|
| half-life (steps) | 13.5 | 26.7 | 66.2 | 132 | 1317 |

The jump at the end is not a typo. Silent errors are what kill long runs, so **raising the detection rate is often worth more than raising raw accuracy**. Write $q = 1-p$ for the per-step error rate. The silent error rate is $q(1-d)$, and for small $q$ the half-life is roughly $0.69/\big(q(1-d)\big)$. Halving the silent part doubles the half-life, whichever factor you halve.

This is, I think, the deepest practical lesson in agent engineering, and much of the series is about it in disguise:

- Tools that **fail loudly** (a type checker, unit tests, an API that validates input) raise $d$.
- Environments where **actions are reversible** (git, sandboxes, drafts instead of sent emails) turn silent catastrophes into noticed mistakes.
- Asking the model to **check its work** raises $d$, as long as checking is easier than doing.
- **Verifiers** (post 10) are just $d$ made explicit.

Coding agents got good first precisely because code has an unusually high $d$: compilers, tests and stack traces tell you when you're wrong.

## When is an agent worth it?

A simple expected-value comparison helps. Let a task be worth $V$ if done. An agent succeeds with probability $P_a$ at cost $c_a$ (tokens, time, risk), and a cheaper workflow succeeds with $P_w$ at cost $c_w$. Use the agent when

$$P_a V - c_a > P_w V - c_w \iff V > \frac{c_a - c_w}{P_a - P_w}.$$

Agents cost more because they loop: in Anthropic's numbers from last June, an agent typically uses about four times the tokens of a chat, and a multi-agent system about fifteen times. So agents make sense when the task is valuable and the success gap $P_a - P_w$ is large, which is exactly the case for tasks whose steps you can't script in advance. For "extract the invoice number from this PDF", a workflow wins every time.

There is also a cost that doesn't appear in the formula: **failures of an agent are weirder**. A workflow fails in the places you wrote. An agent can fail by doing something you never imagined, which is why safety (post 11) is a whole topic of its own.

## The plan for this series

Here's the route I have in mind for 2026, roughly one post a month:

1. This post: agents as tools in a loop, and why reliability compounds.
2. Context engineering: the context window as a budget.
3. Retrieval, from BM25 to agentic search.
4. Tool calling, constrained decoding and MCP.
5. Frameworks: LangGraph's state machines and DSPy's programs.
6. Design patterns: ReAct, CodeAct, reflection, planning.
7. Memory: what an agent should remember, and how MemGPT pages it.
8. Multi-agent systems: when more agents help and when they hurt.
9. Optimizing agents: change the prompt or change the weights?
10. Evaluation: pass@k, pass^k and why one success is not enough.
11. Security: prompt injection and the lethal trifecta.
12. Long-horizon agents: how long can a model work alone?

Each post will have code you can run on a laptop, mostly small simulations that show one mechanism clearly.

## What I take from this

**An agent is a policy over histories.** Everything it knows comes through its context. That single fact explains why context engineering, retrieval and memory are such big topics.

**Per-step reliability compounds.** $p^n$ is brutal. Each extra nine of accuracy buys roughly ten times longer tasks.

**Catching errors is as valuable as avoiding them.** The effective accuracy $p/(1-(1-p)d)$ says that loud failures and reversible actions can matter more than a smarter model.

**Use the least agency that works.** If you can draw the flowchart, draw it.

<p class="code-note"><span class="code-tag">Code</span> The numbers and the simulation in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/a01_compounding_reliability.py"><code>a01_compounding_reliability.py</code></a> in this blog's GitHub repo.</p>

**References**

1. Schluntz, E., & Zhang, B. (2024). Building effective agents. *Anthropic Engineering*, December 19.
2. Willison, S. (2025). I think "agent" may finally have a widely enough agreed upon definition to be useful jargon now. *simonwillison.net*, September 18.
3. Kaelbling, L. P., Littman, M. L., & Cassandra, A. R. (1998). Planning and acting in partially observable stochastic domains. *Artificial Intelligence*, 101(1-2), 99-134.
4. Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson. (Chapter 2 on agents.)
5. Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). Cognitive architectures for language agents. *arXiv:2309.02427*.
6. Yao, S., Zhao, J., Yu, D., et al. (2022). ReAct: Synergizing reasoning and acting in language models. *arXiv:2210.03629*.
7. Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., & Narayanan, A. (2024). AI agents that matter. *arXiv:2407.01502*.
8. Anthropic (2025). How we built our multi-agent research system. *Anthropic Engineering*, June 13.
