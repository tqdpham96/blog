[category]: <> (Agents)
[date]: <> (2026/04/21)
[title]: <> (LangGraph State Machines vs DSPy Programs (Two ways to stop writing prompts by hand))
[pandoc]: <> (--mathjax)

At some point every agent project hits the same wall. You have a model, a few tools, maybe a retriever. You've written a loop. It works on your five test cases. Then you add a sixth requirement, and the prompt grows another paragraph, and something that used to work breaks, and you're not sure why.

Frameworks exist to get you past that wall, and there are dozens of them. I want to compare two that I think represent genuinely different philosophies, rather than different APIs for the same thing:

- **LangGraph** says: the problem is *control flow*. Make the steps, the state and the transitions explicit, as a graph you can inspect, pause and resume.
- **DSPy** says: the problem is *prompts*. Stop writing them by hand. Declare what each step should do, give a metric, and let an optimizer write the prompts.

They solve different problems, and you can use both at once. Each comes with a nice piece of math.

## LangGraph: an agent is a state machine

LangGraph came out of the LangChain team in early 2024 and reached version 1.0 last October. The core abstraction is a `StateGraph`:

- A **state**: a typed dictionary that every step can read, for example the message history, the current plan, the files touched, an attempt counter.
- **Nodes**: ordinary functions that take the state and return an update. A node might call the LLM, run a tool, or just do some Python.
- **Edges**: which node runs next. **Conditional edges** call a function on the state to decide, which is where the LLM's choices route the run.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="A LangGraph-style graph: start, plan, act, check. From check, 60 percent go to the end, 30 percent retry act and 10 percent go back to plan; act crashes 5 percent of the time" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="100" width="80" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="50" y="124" text-anchor="middle" font-size="11" font-weight="600">START</text>
<rect x="130" y="95" width="100" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="180" y="116" text-anchor="middle" font-size="13" font-weight="600">plan</text><text x="180" y="132" text-anchor="middle" font-size="11" font-weight="400">write a to-do list</text>
<rect x="280" y="95" width="100" height="50" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="330" y="116" text-anchor="middle" font-size="13" font-weight="600">act</text><text x="330" y="132" text-anchor="middle" font-size="11" font-weight="400">call a tool</text>
<rect x="430" y="95" width="100" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="480" y="116" text-anchor="middle" font-size="13" font-weight="600">check</text><text x="480" y="132" text-anchor="middle" font-size="11" font-weight="400">tests pass?</text>
<line x1="90" y1="120" x2="130" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="230" y1="120" x2="280" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="380" y1="120" x2="430" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="445" y="200" width="70" height="34" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="480" y="221" text-anchor="middle" font-size="11" font-weight="600">END</text>
<line x1="480" y1="145" x2="480" y2="200" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="488" y="176" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--green)">60%: done</text>
<path d="M450 95 C430 50, 350 50, 335 92" style="fill:none;stroke:var(--muted);stroke-width:1.5" marker-end="url(#ah)"/>
<text x="392" y="46" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">30%: retry</text>
<path d="M500 95 C480 0, 200 0, 185 92" style="fill:none;stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4" marker-end="url(#ah)"/>
<text x="260" y="22" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">10%: replan</text>
<rect x="280" y="200" width="100" height="34" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="330" y="221" text-anchor="middle" font-size="11" font-weight="600">error</text>
<line x1="330" y1="145" x2="330" y2="200" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="338" y="178" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">5% crash</text>
<text x="120" y="200" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">state: messages, plan,</text>
<text x="120" y="215" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">files touched, attempt count</text>
<text x="120" y="230" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">(checkpointed after each node)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A small agent graph. Nodes are functions that update a shared state; the conditional edges are where the LLM's decisions route the run.</figcaption>
</figure>

Writing it out formally helps me see what's going on. Let the state be $s$ and node $v$ compute an update $u = f_v(s)$. The new state is

$$s' = s \oplus u,$$

where $\oplus$ is a **reducer** you choose per field: "overwrite" for the current plan, "append" for the message list, "add" for a counter. Then the next node is $v' = g_v(s')$, a routing function. The run is the sequence $(v_0, s_0), (v_1, s_1), \dots$ until it hits END.

That's a lot like the POMDP from the first post, except now the programmer decides the coarse structure and the LLM only makes decisions at specific points. You get the dial between "workflow" and "agent" as something you can actually turn, node by node.

### The graph as a Markov chain

Here's a nice consequence. If the routing decisions are random (because they depend on what an LLM does), the graph is a **Markov chain**, and the terminal nodes are **absorbing states**. Then a standard result tells you everything about how runs behave.

Order the states so the transient ones (plan, act, check) come first and the absorbing ones (done, fail) last. The transition matrix has block form

$$P = \begin{pmatrix} Q & R \\ 0 & I \end{pmatrix},$$

where $Q$ holds transient-to-transient probabilities and $R$ transient-to-absorbing. The **fundamental matrix**

$$N = (I - Q)^{-1} = I + Q + Q^2 + \cdots$$

has a beautiful interpretation: $N_{ij}$ is the expected number of visits to state $j$ starting from state $i$. (The series sums the probability of being in $j$ after 0, 1, 2, ... steps.) And $B = NR$ gives the probability of ending in each absorbing state.

For the graph above (check passes 60% of the time, retries 30%, replans 10%, and act crashes 5%), starting from plan:

- expected visits: plan 1.15, act 1.61, check 1.53, so 4.3 node visits per run;
- the run ends in "done" with probability 0.919 and in "fail" with probability 0.081.

Real frameworks add a **recursion limit** so a confused agent can't loop forever. That turns some successes into failures: in a simulation, capping the run at 3 visits gives success 0.57, at 6 visits 0.79, at 10 visits 0.90, and at 25 essentially the uncapped 0.92. The fundamental matrix tells you the *expected* run length, but the tail is long, so set the limit generously above the mean.

### Why people like it

The real selling points of LangGraph are operational rather than mathematical:

- **Checkpointing.** The state is saved after every node. If the process crashes, resume from the last node. If you want a human to approve something, pause there, wait a day, and resume.
- **Time travel.** Because every intermediate state is stored, you can rewind to step 7, change something, and replay. That makes debugging a long agent run possible.
- **Explicit structure.** You can draw the graph, test nodes in isolation, and know which paths exist.

The cost is that you're writing the control flow yourself. For open-ended tasks, the graph often collapses into "one node that calls the LLM in a loop", and then the framework is mostly persistence.

## DSPy: programming, not prompting

DSPy, from Omar Khattab and colleagues at Stanford (first released in 2023), starts from a different complaint: prompts are brittle strings that mix *what* you want with *how* you're asking a particular model. Change the model and the carefully tuned wording stops working.

So DSPy separates them:

- A **signature** declares inputs and outputs, like a function type: `"question, context -> answer"`.
- A **module** decides the strategy: `dspy.Predict` asks directly, `dspy.ChainOfThought` adds a reasoning field, `dspy.ReAct` runs a tool loop. Modules compose into programs, just like layers in PyTorch.
- A **metric** says what "good" means: exact match, F1, or a judgement from another LLM.
- An **optimizer** (DSPy used to call them teleprompters) takes the program, the metric and some training examples and *writes the prompts*: the instructions and the few-shot demonstrations for each module.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 225" role="img" aria-label="DSPy compilation: a signature, modules, a metric and a training set go into an optimizer such as MIPROv2 or GEPA, which produces a compiled program with instructions and examples chosen for the model" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="15" width="190" height="44" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="105" y="33.5" text-anchor="middle" font-size="12" font-weight="600">signature</text><text x="105" y="48.5" text-anchor="middle" font-size="10" font-weight="400">question, context -&gt; answer</text>
<line x1="200" y1="37" x2="250" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="10" y="67" width="190" height="44" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="105" y="85.5" text-anchor="middle" font-size="12" font-weight="600">modules</text><text x="105" y="100.5" text-anchor="middle" font-size="10" font-weight="400">ChainOfThought, ReAct</text>
<line x1="200" y1="89" x2="250" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="10" y="119" width="190" height="44" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="105" y="137.5" text-anchor="middle" font-size="12" font-weight="600">metric</text><text x="105" y="152.5" text-anchor="middle" font-size="10" font-weight="400">exact match, LLM judge</text>
<line x1="200" y1="141" x2="250" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="10" y="171" width="190" height="44" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="105" y="189.5" text-anchor="middle" font-size="12" font-weight="600">train set</text><text x="105" y="204.5" text-anchor="middle" font-size="10" font-weight="400">50 to 500 examples</text>
<line x1="200" y1="193" x2="250" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="250" y="85" width="130" height="60" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="315" y="105" text-anchor="middle" font-size="13" font-weight="600">optimizer</text><text x="315" y="120" text-anchor="middle" font-size="10" font-weight="400">MIPROv2, GEPA,</text><text x="315" y="134" text-anchor="middle" font-size="10" font-weight="400">bootstrap few-shot</text>
<line x1="380" y1="115" x2="420" y2="115" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="420" y="70" width="170" height="90" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="505" y="98.5" text-anchor="middle" font-size="12" font-weight="600">compiled program</text><text x="505" y="113.5" text-anchor="middle" font-size="10" font-weight="400">instructions written</text><text x="505" y="127.5" text-anchor="middle" font-size="10" font-weight="400">and demos chosen</text><text x="505" y="141.5" text-anchor="middle" font-size="10" font-weight="400">for your model</text>
<text x="505" y="185" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">loop: run on the train set,</text>
<text x="505" y="200" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">score, propose, keep the best</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">DSPy separates what you want (signatures, a metric) from how it's asked (the prompt text and examples), and lets an optimizer search over the second.</figcaption>
</figure>

Formally, a program $\Phi$ has modules $1, \dots, m$, each with an instruction $\pi_i$ (a string) and a set of demonstrations $D_i$. Given training data $\mathcal{T}$ and a metric $\mu$, the optimizer tries to solve

$$\max_{\pi_1, \dots, \pi_m,\; D_1, \dots, D_m} \;\; \frac{1}{|\mathcal{T}|} \sum_{(x, y) \in \mathcal{T}} \mu\big(\Phi_{\pi, D}(x),\, y\big).$$

This is a discrete optimization over strings, with no gradients. The optimizers differ in how they search:

- **BootstrapFewShot** runs the program on training inputs, keeps the traces whose final output passes the metric, and uses them as demonstrations. The model labels its own examples, and the metric filters them.
- **MIPROv2** (Opsahl-Ong et al., 2024) proposes candidate instructions with an LLM (grounded in the data and the program's code), bootstraps candidate demo sets, and then uses **Bayesian optimization** (a tree-structured Parzen estimator) to pick which combination to try next, since evaluating each combination costs real LLM calls.
- **GEPA** (Agrawal et al., July 2025) has the LLM *read* failed traces and reflect in plain language on what went wrong, then mutates the instructions accordingly, keeping a Pareto frontier of candidates that each win on different examples. It's the subject of post 9, because it raised a big question: can prompt optimization beat reinforcement learning?

The payoff is portability. Switch from a big model to a small cheap one, recompile, and the optimizer finds the instructions and examples that work for *that* model.

## The trap: the winner's curse

DSPy-style optimization has a statistical trap that bites everyone at least once, and it's worth understanding precisely.

You try $K$ candidate programs. Each has some true accuracy $a_k$, but you only observe its score on a dev set of $n$ examples:

$$\hat a_k = a_k + \varepsilon_k, \qquad \varepsilon_k \approx \mathcal{N}\!\left(0,\; \frac{a_k(1 - a_k)}{n}\right).$$

You pick $\hat k = \arg\max_k \hat a_k$. The trouble is that the maximum of noisy estimates is biased upward: you preferentially pick candidates that got *lucky*. If all candidates were equally good, the expected maximum of $K$ independent normal noise terms is roughly $\sigma \sqrt{2 \ln K}$ for large $K$, so the optimism is about

$$\mathbb{E}[\hat a_{\hat k}] - a_{\hat k} \;\approx\; \sqrt{\frac{a(1-a)}{n}} \cdot \sqrt{2 \ln K}.$$

With $a = 0.7$, $n = 50$ and $K = 100$, that's $0.065 \times 3.03 \approx 0.20$. In other words, the winning prompt can look 20 points better than it is. In my simulation the candidates differ a little in true accuracy (around 70% give or take 3 points), which makes the curse a bit milder:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Winner&#x27;s curse in prompt optimization. With 50 dev examples and 100 candidates the winner scores 87 percent on the dev set but is truly 73 percent; with 300 dev examples it scores 80 and is truly 76" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="80" y1="195.5" x2="560" y2="195.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="195.5" x2="80" y2="195.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="199.5" text-anchor="end" font-size="11" font-weight="400">70%</text>
<line x1="80" y1="146.8" x2="560" y2="146.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="146.8" x2="80" y2="146.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="150.8" text-anchor="end" font-size="11" font-weight="400">75%</text>
<line x1="80" y1="98" x2="560" y2="98" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="98" x2="80" y2="98" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="102" text-anchor="end" font-size="11" font-weight="400">80%</text>
<line x1="80" y1="49.3" x2="560" y2="49.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="49.3" x2="80" y2="49.3" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="53.3" text-anchor="end" font-size="11" font-weight="400">85%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">candidate programs tried (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">accuracy</text>
<path d="M80 195.8 L152.2 179.2 L247.8 161.7 L320 150.7 L392.2 140.9 L487.8 130 L560 122.2" style="fill:none;stroke:var(--green);stroke-width:1.5"/>
<path d="M80 197.2 L152.2 155.7 L247.8 117.3 L320 92.7 L392.2 71.2 L487.8 48.7 L560 33.7" style="fill:none;stroke:var(--red);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 195.8 L152.2 188.7 L247.8 181.6 L320 177.2 L392.2 172.1 L487.8 168.1 L560 166.3" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M80 196 L152.2 173.6 L247.8 150.5 L320 137.3 L392.2 124.2 L487.8 110.5 L560 100.5" style="fill:none;stroke:var(--blue);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 195.8 L152.2 183.2 L247.8 170.1 L320 162.4 L392.2 153.8 L487.8 145.4 L560 139.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<text x="560" y="25.7" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">dev score, 50 dev examples</text>
<text x="560" y="182.3" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">true score, 50</text>
<text x="560" y="92.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">dev score, 300 examples</text>
<text x="107.3" y="132.1" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--green)">best candidate that existed</text>
<text x="560" y="154.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">true score, 300</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Dashed: how good the chosen program looks on the dev set. Solid: how good it really is. All candidates are around 70% and differ by a few points.</figcaption>
</figure>

With 50 dev examples and 100 candidates, the winner shows 87% on the dev set but is truly 73%. With 300 examples it shows 80% and is truly 76%, closer to the best candidate that existed (77.5%). Two lessons:

1. **Always report a held-out test score**, evaluated once, after optimization is finished.
2. **More candidates need more data.** The optimism grows like $\sqrt{\ln K}$ but shrinks like $1/\sqrt{n}$. Searching harder on a tiny dev set mostly finds noise.

This isn't specific to DSPy. It applies to anyone who tweaks a prompt twenty times while watching the same 30 test cases. That's $K = 20$, $n = 30$, and a lot of false confidence.

## Which one should you use?

They answer different questions, so the honest answer is "it depends on which problem is hurting":

| | LangGraph | DSPy |
|---|---|---|
| What it makes explicit | control flow and state | task specification and metric |
| What you still write | the prompts | the program structure |
| Best for | long-running, interruptible, human-in-the-loop agents | pipelines with a clear metric and some labelled data |
| Main risk | hand-drawn graphs that don't fit open-ended tasks | overfitting the dev set; needs a good metric |

They also combine well: a LangGraph node can call a compiled DSPy module. And many strong agents use neither. Claude Code, for example, is essentially one well-engineered loop with good tools and careful context management. A framework helps when it removes work you'd otherwise do badly; it hurts when it hides what's actually sent to the model. Whatever you use, make sure you can print the exact prompt.

## What I take from this

**A graph makes control flow inspectable.** As a Markov chain, its fundamental matrix gives expected run lengths and success odds, and recursion limits trade a little success for safety.

**A signature plus a metric turns prompting into optimization.** The prompt becomes a parameter, found by search rather than by hand.

**Search on noisy scores overfits.** The winner's optimism is about $\sqrt{a(1-a)/n}\,\sqrt{2\ln K}$. Hold out a test set and touch it once.

Next post: inside the loop itself. ReAct, CodeAct, reflection and planning: the design patterns that decide *how* an agent thinks between tool calls.

<p class="code-note"><span class="code-tag">Code</span> The absorbing-chain calculation, the recursion-limit simulation and the winner's-curse experiment are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a05_graphs_and_optimizers.py"><code>a05_graphs_and_optimizers.py</code></a>.</p>

**References**

1. LangChain (2024). LangGraph documentation: StateGraph, reducers, checkpointers. *langchain-ai.github.io/langgraph*.
2. LangChain (2025). LangChain and LangGraph 1.0. *LangChain blog*, October 22.
3. Khattab, O., Singhvi, A., Maheshwari, P., et al. (2023). DSPy: Compiling declarative language model calls into self-improving pipelines. *arXiv:2310.03714*; *ICLR 2024*.
4. Opsahl-Ong, K., Ryan, M. J., Purtell, J., et al. (2024). Optimizing instructions and demonstrations for multi-stage language model programs. *arXiv:2406.11695*; *EMNLP 2024*.
5. Agrawal, L. A., Tan, S., Soylu, D., et al. (2025). GEPA: Reflective prompt evolution can outperform reinforcement learning. *arXiv:2507.19457*.
6. Kemeny, J. G., & Snell, J. L. (1960). *Finite Markov Chains*. Van Nostrand. (The fundamental matrix of an absorbing chain.)
7. Bergstra, J., Bardenet, R., Bengio, Y., & Kégl, B. (2011). Algorithms for hyper-parameter optimization. *NeurIPS*. (Tree-structured Parzen estimators.)
8. Thaler, R. H. (1988). Anomalies: The winner's curse. *Journal of Economic Perspectives*, 2(1), 191-202.
9. Malewicz, G., Austern, M. H., Bik, A. J. C., et al. (2010). Pregel: A system for large-scale graph processing. *SIGMOD*. (The message-passing model LangGraph's runtime is based on.)
