[category]: <> (Agents)
[date]: <> (2026/05/19)
[title]: <> (ReAct, CodeAct, Reflexion and Plan-and-Execute (Think, act, look, repeat))
[pandoc]: <> (--mathjax)

The first post described an agent as tools in a loop. That's true, but it hides a lot of design freedom inside the loop. Should the model think before every action, or plan everything up front? Should an action be a single tool call, or a whole program? When something fails, should it simply retry, or stop and reflect on what went wrong?

These choices have names, mostly from papers in 2022 and 2023, and the names stuck because the ideas keep working. This post goes through the main ones, with a bit of probability to explain *when* each one helps.

## Start with the simplest thing

Anthropic's *Building effective agents* post lists a handful of **workflow** patterns that cover a surprising share of real systems before you need an agent at all:

- **Prompt chaining**: step 1's output is step 2's input, with checks in between.
- **Routing**: classify the input, send it to a specialised prompt or model.
- **Parallelization**: run independent sub-tasks at once, or run the same task several times and vote.
- **Orchestrator-workers**: one LLM splits the task and delegates the pieces.
- **Evaluator-optimizer**: one LLM produces, another critiques, repeat.

Keep these in mind, because the agent patterns below are mostly these ideas with the LLM deciding when to apply them.

## ReAct: think, then act, then look

**ReAct** (Yao et al., 2022) is the pattern behind almost every agent you've used. The model alternates three kinds of text: a *Thought* (free-form reasoning), an *Action* (a tool call), and an *Observation* (the tool's result, appended by the system).

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="A ReAct trace: thought, search action, observation, thought, second search, observation, answer, for a question about the population of Australia&#x27;s capital" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="10" width="110" height="30" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="65" y="29.3" text-anchor="middle" font-size="12" font-weight="600">Thought</text>
<text x="135" y="30" text-anchor="start" font-size="12" font-weight="400">The question needs the population of the capital. First find the capital.</text>
<rect x="10" y="48" width="110" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="65" y="67.3" text-anchor="middle" font-size="12" font-weight="600">Action</text>
<text x="135" y="68" text-anchor="start" font-size="12" font-weight="400">search(capital of Australia)</text>
<rect x="10" y="86" width="110" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="65" y="105.3" text-anchor="middle" font-size="12" font-weight="600">Observation</text>
<text x="135" y="106" text-anchor="start" font-size="12" font-weight="400">Canberra is the capital city of Australia...</text>
<rect x="10" y="124" width="110" height="30" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="65" y="143.3" text-anchor="middle" font-size="12" font-weight="600">Thought</text>
<text x="135" y="144" text-anchor="start" font-size="12" font-weight="400">Now find Canberra's population.</text>
<rect x="10" y="162" width="110" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="65" y="181.3" text-anchor="middle" font-size="12" font-weight="600">Action</text>
<text x="135" y="182" text-anchor="start" font-size="12" font-weight="400">search(Canberra population 2025)</text>
<rect x="10" y="200" width="110" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="65" y="219.3" text-anchor="middle" font-size="12" font-weight="600">Observation</text>
<text x="135" y="220" text-anchor="start" font-size="12" font-weight="400">...an estimated population of about 470,000...</text>
<rect x="10" y="238" width="110" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="65" y="257.3" text-anchor="middle" font-size="12" font-weight="600">Answer</text>
<text x="135" y="258" text-anchor="start" font-size="12" font-weight="400">About 470,000 people.</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">ReAct interleaves reasoning with actions. Each Thought is written before the next Action and can use everything observed so far.</figcaption>
</figure>

Why does writing the thought help? Two reasons, both visible in the trace.

1. **Reasoning conditions the action.** The action is sampled from $\pi(a \mid h, \text{thought})$ rather than $\pi(a \mid h)$. If the thought correctly decomposes the problem ("first find the capital"), the action distribution concentrates on the right tool call. It's chain-of-thought, applied to choosing actions.
2. **Acting grounds the reasoning.** Pure chain-of-thought can only use what's in the model's weights, so it confidently invents facts. ReAct replaces "I recall that..." with "I searched and found...". In the original paper this combination beat both reasoning-only and acting-only baselines, by large margins on interactive tasks like ALFWorld, a text-based household simulator.

Today the "Thought" is often hidden: reasoning models think internally before each tool call, and the API just shows you the calls. But structurally it's still ReAct.

## CodeAct: let the action be a program

In ReAct, each action is one tool call, usually as JSON. **CodeAct** (Wang et al., 2024) asked: why not let the model write *code* as its action, which calls the tools as functions?

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Left: five separate JSON tool calls, each needing its own LLM call. Right: one code action that lists files, reads two of them, computes a margin, checks for losses and writes a report" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="20" text-anchor="middle" font-size="13" font-weight="600">JSON tool calls: one per turn</text>
<rect x="30" y="35" width="240" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="54" text-anchor="middle" font-size="11" font-weight="600">list files in data folder</text>
<text x="285" y="54" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--muted)">LLM call</text>
<rect x="30" y="75" width="240" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="94" text-anchor="middle" font-size="11" font-weight="600">read sales.csv</text>
<text x="285" y="94" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--muted)">LLM call</text>
<rect x="30" y="115" width="240" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="134" text-anchor="middle" font-size="11" font-weight="600">read costs.csv</text>
<text x="285" y="134" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--muted)">LLM call</text>
<rect x="30" y="155" width="240" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="174" text-anchor="middle" font-size="11" font-weight="600">compute margin</text>
<text x="285" y="174" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--muted)">LLM call</text>
<rect x="30" y="195" width="240" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="214" text-anchor="middle" font-size="11" font-weight="600">write report</text>
<text x="285" y="214" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--muted)">LLM call</text>
<text x="450" y="20" text-anchor="middle" font-size="13" font-weight="600">CodeAct: one program</text>
<rect x="345" y="35" width="230" height="190" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<text x="360" y="62" text-anchor="start" font-size="12" font-weight="400">files = listdir(data)</text>
<text x="360" y="84" text-anchor="start" font-size="12" font-weight="400">sales = read(files[0])</text>
<text x="360" y="106" text-anchor="start" font-size="12" font-weight="400">costs = read(files[1])</text>
<text x="360" y="128" text-anchor="start" font-size="12" font-weight="400">m = (sales - costs) / sales</text>
<text x="360" y="150" text-anchor="start" font-size="12" font-weight="400">if m.min() &lt; 0:</text>
<text x="380" y="172" text-anchor="start" font-size="12" font-weight="400">flag losses</text>
<text x="360" y="194" text-anchor="start" font-size="12" font-weight="400">write(report, m)</text>
<text x="460" y="245" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">one LLM call, loops and ifs for free</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Acting in code lets the agent compose tools with variables, loops and conditionals, and keeps intermediate data out of the context.</figcaption>
</figure>

Code gives you things JSON doesn't: variables (store a result, use it later without pasting it back into the context), loops (process 50 files), conditionals (only email the people whose invoices are overdue), and the entire standard library. The paper found CodeAct improved success rates by up to 20% and needed up to 30% fewer actions across many models. LLMs have read a lot of code; they're fluent in it.

The bigger effect, I think, is on cost. Remember from post 2 that every LLM call re-reads the whole context. If a task needs $k$ tool calls and each adds $\delta$ tokens of call plus result, ReAct makes $k$ LLM calls with total input

$$\sum_{t=0}^{k-1} (c_0 + t\delta) = k c_0 + \delta\,\frac{k(k-1)}{2}.$$

If code bundles $b$ calls per action, you make $\lceil k/b \rceil$ LLM calls, and intermediate results that the code processes never need to enter the context at all. With a 6k prefix, 600 tokens per tool call and $b = 5$:

| tool calls | ReAct turns | ReAct tokens | CodeAct turns | CodeAct tokens |
|---|---|---|---|---|
| 3 | 3 | 20k | 1 | 6k |
| 10 | 10 | 87k | 2 | 15k |
| 30 | 30 | 441k | 6 | 81k |

This is the same argument as last month's "code execution with MCP". The catch is safety: running model-written code needs a sandbox, because a bug or an injected instruction (post 11) now has a whole programming language to work with. Hugging Face's smolagents library made CodeAct its default in late 2024, and coding agents have always worked this way: their main tool is a shell.

## Plan-and-execute: decide the steps first

ReAct decides one step at a time. The alternative is to write the whole plan first, then execute it, re-planning only when something breaks. ReWOO (Xu et al., 2023) and Plan-and-Solve (Wang et al., 2023) are early examples.

The trade-off is classical:

- **Planning up front** is cheaper (the plan is written once; execution steps can even use a smaller model), easier to inspect ("here's what I'm about to do"), and good at not forgetting sub-goals.
- **Step-by-step** adapts better when the environment surprises you, which in a real codebase or on the real web is most of the time.

Modern agents mostly do both: write a to-do list into a file or a dedicated tool (the "write" bucket from post 2), work through it step by step, and update it when reality disagrees. The plan sits at the end of the context each time it's re-read, which also helps attention.

## Retrying and reflecting: the math of second chances

The simplest improvement to any agent is to try again when it fails. How much should that help?

If a task has success probability $p$ per attempt and attempts are independent, success within $r$ attempts is

$$P_r = 1 - (1 - p)^r.$$

With $p = 0.5$, ten attempts give 99.9%. That's the dashed line below, and it's wildly optimistic, because **tasks aren't all equally hard**. Some tasks this agent solves 95% of the time; others, 2% of the time. Let the per-task success rate itself be random, $p \sim \text{Beta}(a, b)$. Then

$$P_r = 1 - \mathbb{E}\big[(1-p)^r\big] = 1 - \frac{B(a,\, b + r)}{B(a,\, b)},$$

using the Beta function identity $\mathbb{E}[(1-p)^r] = B(a, b+r)/B(a, b)$. For large $r$ this decays only like a power of $r$, $r^{-a}$, not exponentially. The hard tasks keep failing.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Success within r attempts. If every task were a coin flip, 10 attempts would give 99.9 percent; because tasks differ, blind retries reach only 85 percent; reflection with useful feedback reaches about 94 percent, the ceiling set by tasks the agent cannot do" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="133.3" y1="215" x2="133.3" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="133.3" y="234" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="186.7" y1="215" x2="186.7" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="186.7" y="234" text-anchor="middle" font-size="11" font-weight="400">3</text>
<line x1="240" y1="215" x2="240" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="240" y="234" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="293.3" y1="215" x2="293.3" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="293.3" y="234" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="346.7" y1="215" x2="346.7" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="346.7" y="234" text-anchor="middle" font-size="11" font-weight="400">6</text>
<line x1="400" y1="215" x2="400" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="400" y="234" text-anchor="middle" font-size="11" font-weight="400">7</text>
<line x1="453.3" y1="215" x2="453.3" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="453.3" y="234" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="506.7" y1="215" x2="506.7" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="506.7" y="234" text-anchor="middle" font-size="11" font-weight="400">9</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">40%</text>
<line x1="80" y1="150" x2="560" y2="150" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="150" x2="80" y2="150" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="154" text-anchor="end" font-size="11" font-weight="400">60%</text>
<line x1="80" y1="85" x2="560" y2="85" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="85" x2="80" y2="85" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="89" text-anchor="end" font-size="11" font-weight="400">80%</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">attempts</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">task solved</text>
<path d="M80 182.5 L133.3 101.2 L186.7 60.6 L240 40.3 L293.3 30.2 L346.7 25.1 L400 22.5 L453.3 21.3 L506.7 20.6 L560 20.3" style="fill:none;stroke:var(--muted);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 182.5 L133.3 138.2 L186.7 116 L240 102.3 L293.3 92.8 L346.7 85.8 L400 80.3 L453.3 75.9 L506.7 72.2 L560 69.1" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M80 182.5 L133.3 118.8 L186.7 79.3 L240 56.9 L293.3 46.2 L346.7 42 L400 40.6 L453.3 40.2 L506.7 40 L560 39.8" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<path d="M80 182.5 L133.3 89.6 L186.7 50.3 L240 41.7 L293.3 40.6 L346.7 40.4 L400 40.2 L453.3 40.1 L506.7 40 L560 39.8" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="560" y="14" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">if every task were a coin flip</text>
<text x="560" y="87.1" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">blind retries</text>
<text x="560" y="59.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--yellow)">reflection, weak feedback</text>
<text x="88" y="24.9" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">reflection, strong feedback</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">All four curves start at 50%. Tasks differ in difficulty (a Beta(0.6, 0.6) distribution), so blind retries saturate. Reflection helps only as much as the feedback is informative.</figcaption>
</figure>

With $a = b = 0.6$ (mean 0.5, but many tasks near 0 or near 1), blind retries reach only 85% after ten attempts. Retries mostly re-solve the easy tasks.

**Reflexion** (Shinn et al., 2023) proposed something smarter: after a failure, have the model write a short verbal reflection ("I assumed the list was sorted; it wasn't, so check first"), store it, and include it in the next attempt. The authors called this "verbal reinforcement learning": no weights change, but the context carries the lesson. On HumanEval coding problems it pushed pass@1 from 80% to 91%.

In my toy version, each failure raises that task's success rate by $p \leftarrow p + \eta(1-p)$, where $\eta$ measures how informative the feedback is. With strong feedback ($\eta = 0.5$) three attempts give 91%; with weak feedback ($\eta = 0.2$) about 82%. Both level off around 94%, the share of tasks where the agent has essentially no chance, which reflection can't fix.

But notice what drives $\eta$: **the feedback**. Huang et al. (2023) showed that when models were asked to self-correct reasoning *without* external feedback, performance often got *worse*: the model talked itself out of right answers as often as into them. Reflection works when there's a real signal: a failing test, an error message, a checker. This is the detection rate $d$ from the first post again. An agent can only learn from a failure it can see.

## Search: many paths instead of one

If retrying is good, why not explore several options at each step and keep the best? That's **tree search**: Tree of Thoughts (Yao et al., 2023) for reasoning, and LATS (Zhou et al., 2023), which ran Monte Carlo tree search over agent actions with an LLM as the value function. Search can solve problems that a single trajectory can't, but costs scale with the branching factor and depth, and it needs two things that are often missing in the real world: a good value estimate, and actions you can undo (you can't un-send an email to try another branch). In practice, tree search shows up mainly where the environment can be reset cheaply, like code in a sandbox or games.

## Choosing a pattern

My rough guide:

| Situation | Pattern |
|---|---|
| Steps known in advance | a workflow (chain, route, parallelize) |
| Steps depend on what you find | ReAct-style loop |
| Many tool calls, data processing, a sandbox available | CodeAct |
| Long task with clear sub-goals | write a plan, execute step by step, re-plan on surprise |
| Failures produce informative feedback (tests, errors) | retry with reflection |
| Cheap resets and a good scorer | search over branches |

These combine freely. A typical coding agent today is ReAct (think, act, look) with code as the main action (a shell), a written to-do list as a plan, and test failures as the reflection signal.

## What I take from this

**ReAct: reasoning chooses actions, actions ground reasoning.** That interleaving is still the backbone of most agents.

**CodeAct: one program can replace many tool calls.** Fewer LLM turns, far fewer tokens, and composition for free, if you have a sandbox.

**Retries saturate because tasks differ.** With heterogeneous difficulty, success after $r$ tries decays like a power law, not an exponential.

**Reflection is only as good as the feedback.** Self-critique without an external signal can hurt; with a failing test it's one of the best tools available.

Next post: what happens when a task outlives the context window? Memory: what to keep, where to put it, and how MemGPT borrowed an idea from operating systems.

<p class="code-note"><span class="code-tag">Code</span> The retry and reflection simulations and the ReAct-versus-CodeAct token counts are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a06_patterns.py"><code>a06_patterns.py</code></a>.</p>

**References**

1. Yao, S., Zhao, J., Yu, D., et al. (2022). ReAct: Synergizing reasoning and acting in language models. *arXiv:2210.03629*; *ICLR 2023*.
2. Wang, X., Chen, Y., Yuan, L., et al. (2024). Executable code actions elicit better LLM agents. *arXiv:2402.01030*; *ICML 2024*.
3. Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). Reflexion: Language agents with verbal reinforcement learning. *arXiv:2303.11366*; *NeurIPS 2023*.
4. Huang, J., Chen, X., Mishra, S., et al. (2023). Large language models cannot self-correct reasoning yet. *arXiv:2310.01798*; *ICLR 2024*.
5. Xu, B., Peng, Z., Lei, B., et al. (2023). ReWOO: Decoupling reasoning from observations for efficient augmented language models. *arXiv:2305.18323*.
6. Wang, L., Xu, W., Lan, Y., et al. (2023). Plan-and-Solve prompting. *arXiv:2305.04091*; *ACL 2023*.
7. Yao, S., Yu, D., Zhao, J., et al. (2023). Tree of Thoughts: Deliberate problem solving with large language models. *arXiv:2305.10601*.
8. Zhou, A., Yan, K., Shlapentokh-Rothman, M., Wang, H., & Wang, Y.-X. (2023). Language agent tree search unifies reasoning, acting, and planning in language models. *arXiv:2310.04406*.
9. Madaan, A., Tandon, N., Gupta, P., et al. (2023). Self-Refine: Iterative refinement with self-feedback. *arXiv:2303.17651*.
10. Schluntz, E., & Zhang, B. (2024). Building effective agents. *Anthropic Engineering*, December 19.
11. Hugging Face (2024). Introducing smolagents. *Hugging Face blog*, December 31.
