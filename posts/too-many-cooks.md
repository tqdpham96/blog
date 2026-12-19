[category]: <> (Agents)
[date]: <> (2026/08/04)
[title]: <> (Multi-Agent Systems, Voting and Error Propagation (Too many cooks))
[pandoc]: <> (--mathjax)

In June last year, two well-known AI companies published blog posts within a day of each other that seemed to say opposite things.

Anthropic described how they built Claude's Research feature: a lead agent plans the research and spins up several sub-agents that search in parallel, each in its own context window, then reports back. On their internal research evaluation, this multi-agent setup beat a single agent by 90.2%.

Cognition, the company behind the Devin coding agent, published a post titled *Don't Build Multi-Agents*. Their argument: sub-agents don't share the full context, every action carries implicit decisions, and when two agents make conflicting implicit decisions, the pieces don't fit together. Their example was asking two sub-agents to build a Flappy Bird clone, one doing the background and one the bird, and getting a Mario-style background with a bird that matched neither.

Both were right, about different tasks. This post is about the math that says which tasks are which.

## The shapes

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="Four architectures: a single agent in one loop; independent agents whose outputs are merged without communication; a centralized lead that delegates to workers and verifies; and a decentralized group where every agent talks to every other" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="75" y="20" text-anchor="middle" font-size="13" font-weight="600">single agent</text>
<text x="225" y="20" text-anchor="middle" font-size="13" font-weight="600">independent</text>
<text x="375" y="20" text-anchor="middle" font-size="13" font-weight="600">centralized</text>
<text x="525" y="20" text-anchor="middle" font-size="13" font-weight="600">decentralized</text>
<rect x="40" y="70" width="70" height="40" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="75" y="94" text-anchor="middle" font-size="11" font-weight="600">agent</text>
<path d="M110 80 C150 60, 150 120, 110 100" style="fill:none;stroke:var(--muted);stroke-width:1.5" marker-end="url(#ah)"/>
<text x="75" y="140" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">one context,</text>
<text x="75" y="154" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">one loop</text>
<rect x="170" y="45" width="32" height="28" rx="6" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<line x1="186" y1="73" x2="225" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="208" y="45" width="32" height="28" rx="6" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<line x1="224" y1="73" x2="225" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="246" y="45" width="32" height="28" rx="6" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<line x1="262" y1="73" x2="225" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="195" y="120" width="60" height="28" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="137.6" text-anchor="middle" font-size="10" font-weight="600">merge</text>
<text x="225" y="170" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">no talking,</text>
<text x="225" y="184" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">errors pass through</text>
<rect x="340" y="40" width="70" height="32" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="375" y="60" text-anchor="middle" font-size="11" font-weight="600">lead</text>
<rect x="330" y="110" width="26" height="26" rx="6" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<line x1="375" y1="72" x2="343" y2="110" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="343" y1="136" x2="375" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="362" y="110" width="26" height="26" rx="6" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<line x1="375" y1="72" x2="375" y2="110" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="375" y1="136" x2="375" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="394" y="110" width="26" height="26" rx="6" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<line x1="375" y1="72" x2="407" y2="110" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="407" y1="136" x2="375" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="340" y="150" width="70" height="26" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="375" y="166.6" text-anchor="middle" font-size="10" font-weight="600">check</text>
<text x="375" y="196" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">lead delegates</text>
<text x="375" y="210" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">and verifies</text>
<line x1="525" y1="50" x2="480" y2="95" style="stroke:var(--muted);stroke-width:1"/>
<line x1="525" y1="50" x2="570" y2="95" style="stroke:var(--muted);stroke-width:1"/>
<line x1="525" y1="50" x2="500" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<line x1="525" y1="50" x2="550" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<line x1="480" y1="95" x2="570" y2="95" style="stroke:var(--muted);stroke-width:1"/>
<line x1="480" y1="95" x2="500" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<line x1="480" y1="95" x2="550" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<line x1="570" y1="95" x2="500" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<line x1="570" y1="95" x2="550" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<line x1="500" y1="145" x2="550" y2="145" style="stroke:var(--muted);stroke-width:1"/>
<circle cx="525" cy="50" r="12" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<circle cx="480" cy="95" r="12" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<circle cx="570" cy="95" r="12" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<circle cx="500" cy="145" r="12" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<circle cx="550" cy="145" r="12" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<text x="525" y="188" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">everyone talks</text>
<text x="525" y="202" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">to everyone: n(n-1)/2 links</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Common multi-agent shapes. The names follow Kim et al. (2025), who compared them in a controlled study.</figcaption>
</figure>

The vocabulary I'll use comes from a controlled study by Kim et al. (December 2025), which compared these architectures across 180 configurations:

- **Single agent**: one context, one loop. Everything in previous posts.
- **Independent**: several agents work in parallel without talking, and their outputs are merged at the end. Voting and "best of n" are examples.
- **Centralized** (orchestrator-workers): a lead agent splits the task, delegates, and checks what comes back. Anthropic's Research system has this shape.
- **Decentralized**: agents talk to each other directly, as in debate setups.

## Why more agents can help: the jury theorem

Start with the simplest multi-agent system: ask $n$ agents the same question and take the majority answer. In 1785 the Marquis de Condorcet proved that if each voter is right with probability $p > 1/2$, *independently*, the majority is right with probability

$$P_n = \sum_{j > n/2} \binom{n}{j} p^j (1-p)^{n-j},$$

which goes to 1 as $n \to \infty$. More agents, better answers. "More Agents Is All You Need" (Li et al., 2024) found exactly this kind of scaling when sampling an LLM many times and voting.

The catch is the word *independently*. Agents built on the same model, with similar prompts, fail on the same questions. A question that fools one copy tends to fool the others.

Here's a clean way to model that. Let each question $q$ have its own difficulty: an agent gets it right with probability $p_q$, where $p_q$ varies across questions,

$$p_q \sim \text{Beta}\big(\mu\kappa,\; (1-\mu)\kappa\big),$$

with mean $\mu$. Given the question, agents are independent; across questions they're correlated. The correlation between two agents' correctness turns out to be exactly

$$\rho = \frac{1}{\kappa + 1}.$$

(Write the covariance of two indicators as the variance of $p_q$, which for a Beta is $\mu(1-\mu)/(\kappa+1)$, and divide by the variance of one indicator, $\mu(1-\mu)$.) Large $\kappa$ means independent agents; small $\kappa$ means agents that fail together.

Now as $n \to \infty$, the majority on question $q$ is right exactly when $p_q > 1/2$. So the accuracy of an infinitely large committee is

$$P_\infty = P(p_q > 1/2),$$

which can be far below 1. No amount of voting fixes questions where the typical agent is more likely wrong than right.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Majority-vote accuracy as agents are added, each right 65 percent of the time on average. Independent agents approach 100 percent; with correlation 0.33 between agents, 51 agents reach only about 70 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="176" y1="215" x2="176" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="176" y="234" text-anchor="middle" font-size="11" font-weight="400">11</text>
<line x1="272" y1="215" x2="272" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="272" y="234" text-anchor="middle" font-size="11" font-weight="400">21</text>
<line x1="368" y1="215" x2="368" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="368" y="234" text-anchor="middle" font-size="11" font-weight="400">31</text>
<line x1="464" y1="215" x2="464" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="464" y="234" text-anchor="middle" font-size="11" font-weight="400">41</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">51</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">60%</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">70%</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">80%</text>
<line x1="80" y1="68.7" x2="560" y2="68.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.7" x2="80" y2="68.7" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.7" text-anchor="end" font-size="11" font-weight="400">90%</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">agents voting (odd numbers)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">majority is right</text>
<path d="M80 190.6 L99.2 157.4 L118.4 134.6 L137.6 117.4 L156.8 103.7 L176 92.5 L195.2 83.1 L214.4 75.2 L233.6 68.4 L252.8 62.6 L272 57.6 L291.2 53.3 L310.4 49.5 L329.6 46.1 L348.8 43.2 L368 40.7 L387.2 38.4 L406.4 36.4 L425.6 34.6 L444.8 33.1 L464 31.7 L483.2 30.4 L502.4 29.3 L521.6 28.4 L540.8 27.5 L560 26.7" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="560" y="20.7" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--green)">independent (Condorcet)</text>
<path d="M80 190.6 L99.2 161.8 L118.4 144.3 L137.6 132.1 L156.8 123.2 L176 116.2 L195.2 110.6 L214.4 106.1 L233.6 102.3 L252.8 99.1 L272 96.4 L291.2 94 L310.4 91.9 L329.6 90.1 L348.8 88.4 L368 87 L387.2 85.6 L406.4 84.4 L425.6 83.4 L444.8 82.4 L464 81.5 L483.2 80.6 L502.4 79.9 L521.6 79.1 L540.8 78.5 L560 77.9" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<text x="560" y="71.9" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">correlation 0.05</text>
<path d="M80 190.6 L99.2 170.8 L118.4 161.2 L137.6 155.4 L156.8 151.6 L176 148.9 L195.2 146.8 L214.4 145.2 L233.6 143.9 L252.8 142.9 L272 142 L291.2 141.2 L310.4 140.6 L329.6 140.1 L348.8 139.6 L368 139.1 L387.2 138.8 L406.4 138.4 L425.6 138.1 L444.8 137.8 L464 137.6 L483.2 137.4 L502.4 137.2 L521.6 137 L540.8 136.8 L560 136.6" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<text x="560" y="130.6" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--yellow)">correlation 0.17</text>
<path d="M80 190.7 L99.2 179.6 L118.4 175.3 L137.6 173 L156.8 171.6 L176 170.6 L195.2 169.9 L214.4 169.4 L233.6 168.9 L252.8 168.6 L272 168.3 L291.2 168.1 L310.4 167.9 L329.6 167.7 L348.8 167.6 L368 167.5 L387.2 167.4 L406.4 167.3 L425.6 167.2 L444.8 167.1 L464 167 L483.2 167 L502.4 166.9 L521.6 166.8 L540.8 166.8 L560 166.7" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<text x="560" y="182.7" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">correlation 0.33</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Condorcet's jury theorem, with and without correlated errors. Agents built on the same model tend to be wrong on the same questions.</figcaption>
</figure>

With each agent right 65% of the time: independent agents reach 94% with 25 voters. With correlation 0.17 the ceiling is 77%, and 25 agents get 75%. With correlation 0.33, the whole curve is nearly flat: 51 agents give 70%. This is why ensembles of *different* models, different prompts or different tools help more than many copies of the same thing. Diversity is what makes $\kappa$ large.

## Why more agents can hurt (1): errors pile up

Voting is the one case where agents check each other. In most multi-agent designs, agents do *different* parts of a task, and then the reliability math from post 1 comes back. If the final answer needs $n$ sub-results all to be right, each right with probability $p$:

$$P(\text{all right}) = p^n.$$

Eight sub-agents at 95% each give 66%. Now add a lead agent that checks each result and catches a wrong one with probability $v$, getting it redone. The per-part success becomes about $p + (1-p) v p$, and eight parts give 81% at $v = 0.5$ and 91% at $v = 0.8$.

This matches what Kim et al. measured. On their error-amplification measure, **independent** systems amplified errors 17.2 times, because nothing caught them, while **centralized** systems kept it to 4.4 times, because the orchestrator acted as a checker. Same agents, very different error propagation, depending on whether anyone verifies.

## Why more agents can hurt (2): coordination costs

Splitting work across agents has the same limit as splitting a program across processors: **Amdahl's law**. If a fraction $f$ of the work can be parallelised, $n$ agents give a speed-up of

$$S(n) = \frac{1}{(1-f) + f/n}.$$

Even with $f = 0.9$, the limit is 10x. But agents also need to coordinate: the lead writes instructions, reads reports, resolves conflicts. Add a cost $c$ per extra agent:

$$S(n) = \frac{1}{(1-f) + f/n + c(n-1)}.$$

Now there's an optimum. Setting the derivative of the denominator to zero gives $f/n^2 = c$, so

$$n^\ast \approx \sqrt{f/c}.$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Speed-up from parallel agents when 90 percent of the work can be split. With free coordination it approaches 10x; with a coordination cost of 0.01 per extra agent it peaks near 3.6x at 9 agents and then falls" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="190.8" y1="215" x2="190.8" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="190.8" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="313.8" y1="215" x2="313.8" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="313.8" y="234" text-anchor="middle" font-size="11" font-weight="400">20</text>
<line x1="436.9" y1="215" x2="436.9" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="436.9" y="234" text-anchor="middle" font-size="11" font-weight="400">30</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">40</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0x</text>
<line x1="80" y1="176" x2="560" y2="176" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="176" x2="80" y2="176" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="180" text-anchor="end" font-size="11" font-weight="400">2x</text>
<line x1="80" y1="137" x2="560" y2="137" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="137" x2="80" y2="137" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="141" text-anchor="end" font-size="11" font-weight="400">4x</text>
<line x1="80" y1="98" x2="560" y2="98" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="98" x2="80" y2="98" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="102" text-anchor="end" font-size="11" font-weight="400">6x</text>
<line x1="80" y1="59" x2="560" y2="59" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="59" x2="80" y2="59" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="63" text-anchor="end" font-size="11" font-weight="400">8x</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">10x</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">agents working in parallel</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">speed-up</text>
<path d="M80 195.5 L92.3 179.5 L104.6 166.2 L116.9 155 L129.2 145.4 L141.5 137 L153.8 129.7 L166.2 123.2 L178.5 117.5 L190.8 112.4 L203.1 107.7 L215.4 103.6 L227.7 99.8 L240 96.3 L252.3 93.1 L264.6 90.2 L276.9 87.5 L289.2 85 L301.5 82.7 L313.8 80.5 L326.2 78.5 L338.5 76.6 L350.8 74.8 L363.1 73.2 L375.4 71.6 L387.7 70.1 L400 68.7 L412.3 67.4 L424.6 66.2 L436.9 65 L449.2 63.9 L461.5 62.8 L473.8 61.8 L486.2 60.8 L498.5 59.9 L510.8 59 L523.1 58.2 L535.4 57.3 L547.7 56.6 L560 55.8" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="560" y="49.8" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--green)">free coordination</text>
<path d="M80 195.5 L92.3 179.7 L104.6 166.7 L116.9 156.1 L129.2 147.3 L141.5 140 L153.8 133.9 L166.2 128.9 L178.5 124.7 L190.8 121.2 L203.1 118.4 L215.4 116 L227.7 114.1 L240 112.5 L252.3 111.3 L264.6 110.3 L276.9 109.6 L289.2 109 L301.5 108.7 L313.8 108.4 L326.2 108.4 L338.5 108.4 L350.8 108.5 L363.1 108.7 L375.4 109 L387.7 109.4 L400 109.8 L412.3 110.2 L424.6 110.7 L436.9 111.3 L449.2 111.8 L461.5 112.4 L473.8 113.1 L486.2 113.7 L498.5 114.3 L510.8 115 L523.1 115.7 L535.4 116.4 L547.7 117 L560 117.7" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<text x="560" y="111.7" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">c = 0.002</text>
<path d="M80 195.5 L92.3 180.2 L104.6 168.6 L116.9 160.1 L129.2 154.1 L141.5 150 L153.8 147.4 L166.2 146 L178.5 145.4 L190.8 145.4 L203.1 145.8 L215.4 146.6 L227.7 147.6 L240 148.7 L252.3 150 L264.6 151.3 L276.9 152.7 L289.2 154.1 L301.5 155.4 L313.8 156.8 L326.2 158.1 L338.5 159.4 L350.8 160.7 L363.1 161.9 L375.4 163.1 L387.7 164.3 L400 165.4 L412.3 166.5 L424.6 167.6 L436.9 168.6 L449.2 169.5 L461.5 170.5 L473.8 171.4 L486.2 172.3 L498.5 173.1 L510.8 173.9 L523.1 174.7 L535.4 175.5 L547.7 176.2 L560 177" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<text x="560" y="171" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--yellow)">c = 0.01</text>
<path d="M80 195.5 L92.3 181.4 L104.6 172.6 L116.9 168 L129.2 166.2 L141.5 166.2 L153.8 167.3 L166.2 168.8 L178.5 170.7 L190.8 172.6 L203.1 174.5 L215.4 176.4 L227.7 178.2 L240 179.8 L252.3 181.4 L264.6 182.8 L276.9 184.2 L289.2 185.5 L301.5 186.6 L313.8 187.7 L326.2 188.8 L338.5 189.7 L350.8 190.6 L363.1 191.4 L375.4 192.2 L387.7 193 L400 193.6 L412.3 194.3 L424.6 194.9 L436.9 195.5 L449.2 196.1 L461.5 196.6 L473.8 197.1 L486.2 197.5 L498.5 198 L510.8 198.4 L523.1 198.8 L535.4 199.2 L547.7 199.6 L560 199.9" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<text x="560" y="193.9" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">c = 0.03</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Amdahl's law plus a coordination cost c per extra agent. The best team size is about the square root of f/c.</figcaption>
</figure>

With $c = 0.01$, the best team has about 9 agents and gives 3.6x. Beyond that, adding agents makes things *slower*. With a fully connected decentralized group, the number of communication channels is $n(n-1)/2$, so $c$ effectively grows with $n$ and it's even worse.

Kim et al. saw this too: once the single-agent baseline was already decent (above roughly 45% success in their setting), adding agents gave diminishing or negative returns, and on **sequential** reasoning tasks every multi-agent variant they tested was worse than a single agent, by 39% to 70%. Sequential tasks have small $f$: each step needs the previous one.

## Why more agents can hurt (3): lost context

The Cognition argument is about something the formulas above don't capture: **context is the hidden coordination cost.** When the lead tells a sub-agent "build the background", it compresses its whole understanding of the task into one sentence. Everything it didn't say, the sub-agent has to guess. Two sub-agents guessing independently can guess incompatibly.

Cemri et al. (2025) catalogued failures in multi-agent systems and found three broad groups: problems with the system design and task specification, misalignment between agents (ignoring each other's input, withholding information, going off-task), and weak verification and termination (stopping too early, not checking). Most of these are failures of communication, not of the individual agents.

The practical rules Cognition proposed: share full traces rather than summaries where possible, and remember that actions carry implicit decisions, so don't let two agents make conflicting ones in parallel.

## So when do multiple agents win?

Put together, the math says multi-agent systems help when:

1. **The work is parallel** ($f$ close to 1): broad research ("find all board members of these 100 companies"), checking many independent leads, processing many files.
2. **Sub-tasks need lots of context but return little**: a sub-agent reads 100k tokens of search results and returns 1k tokens of findings. This is the "isolate" strategy from post 2, and in Anthropic's write-up it's a big part of why their system worked: in their analysis, token usage alone explained most of the variance in performance, and sub-agents are a way to spend more tokens without overflowing any single context.
3. **Someone verifies**: a lead that checks results turns error amplification into error correction.
4. **The task is valuable enough**: their multi-agent runs used about 15 times the tokens of a chat.

They hurt when the task is sequential, tightly coupled (one coherent piece of code, one consistent design), or when the agents are near-copies voting on things they all get wrong for the same reason.

That explains the two blog posts. Research is broad and parallel; a coding change is usually deep and coupled. Interestingly, by late 2025 coding agents had converged on a middle ground: one main agent that holds the full context and makes all the decisions, with sub-agents used for read-only, parallel side quests ("search the codebase for every use of this function") that return short answers.

## What I take from this

**Voting helps only as much as agents are independent.** With correlation $\rho = 1/(\kappa+1)$, the best possible committee is right only on questions most agents get right.

**Unverified pipelines multiply errors; verified ones contain them.** Centralized checking is what separates 17x error amplification from 4x.

**Coordination has a cost, so team size has an optimum**, around $\sqrt{f/c}$. Sequential tasks have small $f$ and don't benefit.

**Use sub-agents to isolate context, not to split decisions.** Let them read a lot and return a little, and keep coupled decisions in one place.

Next post: we've designed agents by hand all year. Can we optimize them automatically? The surprising contest between prompt optimization and reinforcement learning.

<p class="code-note"><span class="code-tag">Code</span> The correlated jury theorem, the speed-up curves and the verification arithmetic are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a08_multi_agent.py"><code>a08_multi_agent.py</code></a>.</p>

**References**

1. Anthropic (2025). How we built our multi-agent research system. *Anthropic Engineering*, June 13.
2. Yan, W. (2025). Don't build multi-agents. *Cognition blog*, June 12.
3. Kim, Y., Gu, K., Park, C., et al. (2025). Towards a science of scaling agent systems. *arXiv:2512.08296*.
4. Cemri, M., Pan, M. Z., Yang, S., et al. (2025). Why do multi-agent LLM systems fail? *arXiv:2503.13657*.
5. Li, J., Zhang, Q., Yu, Y., Fu, Q., & Ye, D. (2024). More agents is all you need. *arXiv:2402.05120*.
6. Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2023). Improving factuality and reasoning in language models through multiagent debate. *arXiv:2305.14325*.
7. Condorcet, M. de (1785). *Essai sur l'application de l'analyse à la probabilité des décisions rendues à la pluralité des voix*. Paris.
8. Ladha, K. K. (1992). The Condorcet jury theorem, free speech, and correlated votes. *American Journal of Political Science*, 36(3), 617-634.
9. Amdahl, G. M. (1967). Validity of the single processor approach to achieving large scale computing capabilities. *AFIPS Conference Proceedings*, 30, 483-485.
10. Hong, S., Zhuge, M., Chen, J., et al. (2023). MetaGPT: Meta programming for a multi-agent collaborative framework. *arXiv:2308.00352*.
