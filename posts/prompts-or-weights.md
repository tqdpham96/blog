[category]: <> (Agents)
[date]: <> (2026/09/15)
[title]: <> (Prompt Optimization vs Fine-Tuning vs RL for Agents (Change the words or change the brain))
[pandoc]: <> (--mathjax)

Say your agent works 70% of the time and you need 90%. You've read the failure traces, you know roughly what goes wrong. What do you change?

There are two broad answers. You can change **the words**: the instructions, the examples, the tool descriptions, everything in the context. Or you can change **the weights**: fine-tune the model on good trajectories, or train it with reinforcement learning to get the reward more often.

A year ago the default answer for anything serious was "eventually, fine-tune". Then, last July, a paper from Berkeley, Stanford and Databricks called **GEPA** reported that an automatic prompt optimizer beat reinforcement learning (GRPO, the algorithm behind reasoning models) on several tasks, using up to 35 times fewer rollouts. That result deserves an explanation, because it says something deep about *how much information* each kind of training gets from one attempt.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 255" role="img" aria-label="A ladder of ways to improve an agent, from cheapest to most expensive: write a better prompt, add examples, optimize the prompt automatically, fine-tune, and reinforcement learning" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="150" width="108" height="64" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="64" y="172" text-anchor="middle" font-size="12" font-weight="600">better prompt</text><text x="64" y="187" text-anchor="middle" font-size="10" font-weight="400">by hand,</text><text x="64" y="201" text-anchor="middle" font-size="10" font-weight="400">minutes</text>
<rect x="128" y="120" width="108" height="64" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="182" y="142" text-anchor="middle" font-size="12" font-weight="600">add examples</text><text x="182" y="157" text-anchor="middle" font-size="10" font-weight="400">by hand,</text><text x="182" y="171" text-anchor="middle" font-size="10" font-weight="400">hours</text>
<line x1="118" y1="165" x2="128" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="246" y="90" width="108" height="64" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="300" y="112" text-anchor="middle" font-size="12" font-weight="600">optimize prompt</text><text x="300" y="127" text-anchor="middle" font-size="10" font-weight="400">automatic,</text><text x="300" y="141" text-anchor="middle" font-size="10" font-weight="400">100s of rollouts</text>
<line x1="236" y1="135" x2="246" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="364" y="60" width="108" height="64" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="418" y="82" text-anchor="middle" font-size="12" font-weight="600">fine-tune</text><text x="418" y="97" text-anchor="middle" font-size="10" font-weight="400">SFT or LoRA,</text><text x="418" y="111" text-anchor="middle" font-size="10" font-weight="400">1000s of traces</text>
<line x1="354" y1="105" x2="364" y2="90" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="482" y="30" width="108" height="64" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="536" y="52" text-anchor="middle" font-size="12" font-weight="600">RL</text><text x="536" y="67" text-anchor="middle" font-size="10" font-weight="400">end-to-end,</text><text x="536" y="81" text-anchor="middle" font-size="10" font-weight="400">10,000s of rollouts</text>
<line x1="472" y1="75" x2="482" y2="60" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="10" y="245" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">changes the words</text>
<text x="590" y="245" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">changes the weights</text>
<line x1="160" y1="241" x2="440" y2="241" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="300" y="232" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">cost, data needed, and how much can change</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Climb only as far as you need. Each rung costs more and needs more data, and can change more about the model's behaviour.</figcaption>
</figure>

## Rung 1-2: the words, by hand

Everything in this series so far has been about this rung: context engineering, tool descriptions, patterns. It's cheap, it's fast, and it's interpretable: you can read the change. Its limits are human patience and the winner's curse (post 5): tweak a prompt twenty times against the same thirty examples and you'll mostly fit noise.

## Rung 3: the words, by machine

The idea of using an LLM to write prompts for an LLM appeared in 2022 with **APE** (Zhou et al.): generate many candidate instructions, score each on examples, keep the best. **OPRO** (Yang et al., 2023) framed it as optimization: show the model previous prompts with their scores and ask it to propose a better one, a kind of gradient-free search where the LLM *is* the search heuristic. **TextGrad** (Yuksekgonul et al., 2024) pushed the analogy all the way: an LLM writes a natural-language "gradient" (a critique) for each component, and another call applies it.

DSPy's optimizers (post 5) industrialised this. **GEPA** (Agrawal et al., 2025) added two ideas that matter:

1. **Reflection on traces.** After running the agent, an LLM reads the full trajectory (reasoning, tool calls, tool outputs, and the metric's feedback, such as which test failed or why the answer was graded wrong) and writes a diagnosis and a proposed change to the instructions of the specific module responsible.
2. **Pareto selection.** Instead of keeping only the candidate with the best *average* score, GEPA keeps every candidate that is the best on at least one training example (the Pareto frontier), and mutates those. That preserves diverse strategies, so it doesn't get stuck refining one prompt that happens to be good on average.

The reported results: across six tasks, GEPA beat GRPO by 6 percentage points on average and by up to about 20, with up to 35x fewer rollouts, and beat MIPROv2 by over 10 points. The paper was accepted as an oral at ICLR 2026.

## Why reading a trace beats seeing a score

Here's the information-theoretic way I think about it. In RL with verifiable rewards, each rollout returns a reward $r \in \{0, 1\}$. The information that one rollout carries about which change to make is at most the entropy of the reward,

$$H(r) = -p\log_2 p - (1-p)\log_2(1-p) \le 1 \text{ bit}.$$

At best one bit per rollout, and much less when success is rare ($p = 0.05$ gives 0.29 bits). Credit assignment then has to spread that bit across thousands of tokens and dozens of tool calls. A reflective optimizer reading a failed trace gets something like "the agent called the refund tool before checking the return window, which the policy requires": dozens of bits, pointing at the exact cause.

To see the effect, I built a toy. An agent's "skill" is a set of 20 hidden rules ("check the return window first", "convert currencies before summing"). Each task tests 3 random rules and succeeds only if the agent's instructions cover all 3. The agent starts knowing 6. Two learners:

- **Scalar reward**: propose a random change (add or remove one rule), run both versions on the same 8 tasks, keep the change only if the score improved. It only ever sees success counts.
- **Reflection**: after each failed task, read the trace. With probability $r$ the reflection correctly names one rule that was missing, and it gets added.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Learning curves on a toy task: an optimizer that only sees a success score needs about 2,300 rollouts to reach 90 percent success, while one that reads failed traces and names a missing rule half the time needs about 50" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="215" x2="200" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="234" text-anchor="middle" font-size="11" font-weight="400">1,000</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">2,000</text>
<line x1="440" y1="215" x2="440" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="234" text-anchor="middle" font-size="11" font-weight="400">3,000</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">4,000</text>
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
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">rollouts (tasks attempted while learning)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">task success</text>
<path d="M80 215 L83 211.4 L86 211.3 L89.1 211 L92.1 210.6 L95.1 210.4 L98.1 210 L101.1 209.9 L104.2 209.8 L107.2 209.5 L110.2 208.7 L113.2 208.4 L116.2 207.6 L119.2 206.9 L122.3 206.3 L125.3 205.8 L128.3 205 L131.3 204.5 L134.3 203.6 L137.4 202.8 L140.4 201.4 L143.4 200.3 L146.4 199.5 L149.4 198.2 L152.5 197.8 L155.5 196.8 L158.5 194 L161.5 192.8 L164.5 189.9 L167.5 189.5 L170.6 187.7 L173.6 185.5 L176.6 183.5 L179.6 179.7 L182.6 177.4 L185.7 176.3 L188.7 173.9 L191.7 170 L194.7 167.4 L197.7 165.1 L200.8 162.7 L203.8 161.8 L206.8 159.8 L209.8 157.4 L212.8 155.3 L215.8 152.3 L218.9 149.7 L221.9 148 L224.9 145.7 L227.9 139.2 L230.9 136.2 L234 133 L237 131.3 L240 127 L243 125.5 L246 122.2 L249.1 116.2 L252.1 112.8 L255.1 110.5 L258.1 108.4 L261.1 106 L264.2 103.6 L267.2 100.6 L270.2 97.7 L273.2 96.8 L276.2 92 L279.2 88.4 L282.3 86.7 L285.3 83.8 L288.3 78.9 L291.3 75 L294.3 75 L297.4 73 L300.4 70.8 L303.4 68.6 L306.4 65.7 L309.4 64.9 L312.5 63.6 L315.5 63.3 L318.5 61.4 L321.5 60.2 L324.5 55 L327.5 53.6 L330.6 53.5 L333.6 50.9 L336.6 48.7 L339.6 46 L342.6 44.3 L345.7 41.6 L348.7 41.6 L351.7 41.6 L354.7 40.6 L357.7 40.6 L360.8 40.3 L363.8 39.4 L366.8 38 L369.8 38 L372.8 38 L375.8 36.5 L378.9 36.5 L381.9 35 L384.9 35 L387.9 33.6 L390.9 32.6 L394 31.8 L397 29.9 L400 29.9 L403 29.9 L406 29.9 L409.1 29.9 L412.1 29.9 L415.1 29.9 L418.1 29.9 L421.1 29 L424.2 26.8 L427.2 25.7 L430.2 25.7 L433.2 24.3 L436.2 24.2 L439.2 24.2 L442.3 23.3 L445.3 22.9 L448.3 22.9 L451.3 22.9 L454.3 22.9 L457.4 22.1 L460.4 21.5 L463.4 21.5 L466.4 21.5 L469.4 21.5 L472.5 21.5 L475.5 21.5 L478.5 21.5 L481.5 21.5 L484.5 21.5 L487.5 21.5 L490.6 21.5 L493.6 21.5 L496.6 21.5 L499.6 21.5 L502.6 21.5 L505.7 21.5 L508.7 21.5 L511.7 21.5 L514.7 21.5 L517.7 21.5 L520.8 21.5 L523.8 21.5 L526.8 21.5 L529.8 20 L532.8 20 L535.8 20 L538.9 20 L541.9 20 L544.9 20 L547.9 20 L550.9 20 L554 20 L557 20 L560 20" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M80 215 L83 182.1 L86 141 L89.1 102.2 L92.1 69.7 L95.1 50.5 L98.1 28.7 L101.1 21.5 L104.2 20 L107.2 20 L110.2 20 L113.2 20 L116.2 20 L119.2 20 L122.3 20 L125.3 20 L128.3 20 L131.3 20 L134.3 20 L137.4 20 L140.4 20 L143.4 20 L146.4 20 L149.4 20 L152.5 20 L155.5 20 L158.5 20 L161.5 20 L164.5 20 L167.5 20 L170.6 20 L173.6 20 L176.6 20 L179.6 20 L182.6 20 L185.7 20 L188.7 20 L191.7 20 L194.7 20 L197.7 20 L200.8 20 L203.8 20 L206.8 20 L209.8 20 L212.8 20 L215.8 20 L218.9 20 L221.9 20 L224.9 20 L227.9 20 L230.9 20 L234 20 L237 20 L240 20 L243 20 L246 20 L249.1 20 L252.1 20 L255.1 20 L258.1 20 L261.1 20 L264.2 20 L267.2 20 L270.2 20 L273.2 20 L276.2 20 L279.2 20 L282.3 20 L285.3 20 L288.3 20 L291.3 20 L294.3 20 L297.4 20 L300.4 20 L303.4 20 L306.4 20 L309.4 20 L312.5 20 L315.5 20 L318.5 20 L321.5 20 L324.5 20 L327.5 20 L330.6 20 L333.6 20 L336.6 20 L339.6 20 L342.6 20 L345.7 20 L348.7 20 L351.7 20 L354.7 20 L357.7 20 L360.8 20 L363.8 20 L366.8 20 L369.8 20 L372.8 20 L375.8 20 L378.9 20 L381.9 20 L384.9 20 L387.9 20 L390.9 20 L394 20 L397 20 L400 20 L403 20 L406 20 L409.1 20 L412.1 20 L415.1 20 L418.1 20 L421.1 20 L424.2 20 L427.2 20 L430.2 20 L433.2 20 L436.2 20 L439.2 20 L442.3 20 L445.3 20 L448.3 20 L451.3 20 L454.3 20 L457.4 20 L460.4 20 L463.4 20 L466.4 20 L469.4 20 L472.5 20 L475.5 20 L478.5 20 L481.5 20 L484.5 20 L487.5 20 L490.6 20 L493.6 20 L496.6 20 L499.6 20 L502.6 20 L505.7 20 L508.7 20 L511.7 20 L514.7 20 L517.7 20 L520.8 20 L523.8 20 L526.8 20 L529.8 20 L532.8 20 L535.8 20 L538.9 20 L541.9 20 L544.9 20 L547.9 20 L550.9 20 L554 20 L557 20 L560 20" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 215 L83 119.2 L86 36.8 L89.1 22.2 L92.1 20 L95.1 20 L98.1 20 L101.1 20 L104.2 20 L107.2 20 L110.2 20 L113.2 20 L116.2 20 L119.2 20 L122.3 20 L125.3 20 L128.3 20 L131.3 20 L134.3 20 L137.4 20 L140.4 20 L143.4 20 L146.4 20 L149.4 20 L152.5 20 L155.5 20 L158.5 20 L161.5 20 L164.5 20 L167.5 20 L170.6 20 L173.6 20 L176.6 20 L179.6 20 L182.6 20 L185.7 20 L188.7 20 L191.7 20 L194.7 20 L197.7 20 L200.8 20 L203.8 20 L206.8 20 L209.8 20 L212.8 20 L215.8 20 L218.9 20 L221.9 20 L224.9 20 L227.9 20 L230.9 20 L234 20 L237 20 L240 20 L243 20 L246 20 L249.1 20 L252.1 20 L255.1 20 L258.1 20 L261.1 20 L264.2 20 L267.2 20 L270.2 20 L273.2 20 L276.2 20 L279.2 20 L282.3 20 L285.3 20 L288.3 20 L291.3 20 L294.3 20 L297.4 20 L300.4 20 L303.4 20 L306.4 20 L309.4 20 L312.5 20 L315.5 20 L318.5 20 L321.5 20 L324.5 20 L327.5 20 L330.6 20 L333.6 20 L336.6 20 L339.6 20 L342.6 20 L345.7 20 L348.7 20 L351.7 20 L354.7 20 L357.7 20 L360.8 20 L363.8 20 L366.8 20 L369.8 20 L372.8 20 L375.8 20 L378.9 20 L381.9 20 L384.9 20 L387.9 20 L390.9 20 L394 20 L397 20 L400 20 L403 20 L406 20 L409.1 20 L412.1 20 L415.1 20 L418.1 20 L421.1 20 L424.2 20 L427.2 20 L430.2 20 L433.2 20 L436.2 20 L439.2 20 L442.3 20 L445.3 20 L448.3 20 L451.3 20 L454.3 20 L457.4 20 L460.4 20 L463.4 20 L466.4 20 L469.4 20 L472.5 20 L475.5 20 L478.5 20 L481.5 20 L484.5 20 L487.5 20 L490.6 20 L493.6 20 L496.6 20 L499.6 20 L502.6 20 L505.7 20 L508.7 20 L511.7 20 L514.7 20 L517.7 20 L520.8 20 L523.8 20 L526.8 20 L529.8 20 L532.8 20 L535.8 20 L538.9 20 L541.9 20 L544.9 20 L547.9 20 L550.9 20 L554 20 L557 20 L560 20" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="111.2" y="43.4" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">reflection, half of failures explained</text>
<text x="111.2" y="62.9" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">reflection, one in five explained</text>
<text x="356" y="127.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">scalar reward only</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Twenty hidden rules, three tested per task, six known at the start. Text feedback carries far more information per rollout than a 0 or 1.</figcaption>
</figure>

Reaching 90% success took a median of about 2,300 rollouts with the scalar learner, about 140 with reflection that explains one failure in five, and about 50 with reflection that explains half of them. The ratios, roughly 16x and 47x, are in the same range as GEPA's reported gains. The toy is rigged in one important way, though: here every rule *can* be written down, and that's exactly when prompt optimization shines.

## Rung 4: the weights, by imitation

Some things can't be written into a prompt efficiently: a consistent output style across thousands of cases, a domain's jargon, fast reflexes on a tool's quirks, or simply a cheaper, smaller model that behaves like a big one. Then you **fine-tune**.

**Supervised fine-tuning (SFT) on trajectories** means collecting good runs (from a stronger model, from humans, or filtered from your own agent's successes) and training the model to imitate them: maximise $\sum_t \log \pi_\theta(a_t \mid h_t)$ over the actions in good trajectories. FireAct and AgentTuning (both 2023) showed that a few thousand agent trajectories make small open models much better agents. It's behaviour cloning, with the classic weakness of behaviour cloning: the model only learns from states the expert visited, so when it drifts into an unfamiliar state, it has no idea how to recover. That's the compounding-error problem from post 1 again.

**LoRA** (Hu et al., 2021) makes fine-tuning cheap. Instead of updating a weight matrix $W \in \mathbb{R}^{d \times k}$, freeze it and learn a low-rank correction:

$$W' = W + BA, \qquad B \in \mathbb{R}^{d \times r},\; A \in \mathbb{R}^{r \times k},\; r \ll \min(d, k).$$

That's $r(d + k)$ trainable numbers instead of $dk$. For a $4096 \times 4096$ matrix with rank 16: 131,072 instead of 16.8 million, under 1%. The bet is that the *change* needed for a new task lives in a low-dimensional subspace, which works surprisingly often.

When does fine-tuning pay for itself? A common reason to fine-tune is to replace a long prompt full of examples with a short one. If fine-tuning has a fixed cost $F$ and saves $\Delta$ dollars per call, it breaks even after

$$N^\ast = \frac{F}{\Delta} = \frac{F}{c_{\text{long}} - c_{\text{short, ft}}}$$

calls. With a 12k-token prompt versus a 2k-token prompt on a fine-tuned model that costs 50% more per token, and $F = 2{,}000$ dollars:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Total cost of a long few-shot prompt versus a fine-tuned model with a short prompt. Fine-tuning has a 2,000 dollar fixed cost and pays off after about 74 thousand calls" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1k</text>
<line x1="225.4" y1="215" x2="225.4" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="225.4" y="234" text-anchor="middle" font-size="11" font-weight="400">10k</text>
<line x1="370.8" y1="215" x2="370.8" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="370.8" y="234" text-anchor="middle" font-size="11" font-weight="400">100k</text>
<line x1="516.2" y1="215" x2="516.2" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="516.2" y="234" text-anchor="middle" font-size="11" font-weight="400">1M</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">10 usd</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">100</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">1k</text>
<line x1="80" y1="68.8" x2="560" y2="68.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.8" x2="80" y2="68.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.8" text-anchor="end" font-size="11" font-weight="400">10k</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100k</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">calls made (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">total cost (log scale)</text>
<path d="M80 187.9 L86.1 185.8 L92.1 183.8 L98.2 181.8 L104.3 179.7 L110.4 177.7 L116.4 175.7 L122.5 173.6 L128.6 171.6 L134.7 169.6 L140.7 167.5 L146.8 165.5 L152.9 163.4 L159 161.4 L165 159.4 L171.1 157.3 L177.2 155.3 L183.3 153.3 L189.3 151.2 L195.4 149.2 L201.5 147.2 L207.6 145.1 L213.6 143.1 L219.7 141 L225.8 139 L231.9 137 L237.9 134.9 L244 132.9 L250.1 130.9 L256.1 128.8 L262.2 126.8 L268.3 124.8 L274.4 122.7 L280.4 120.7 L286.5 118.6 L292.6 116.6 L298.7 114.6 L304.7 112.5 L310.8 110.5 L316.9 108.5 L323 106.4 L329 104.4 L335.1 102.4 L341.2 100.3 L347.3 98.3 L353.3 96.2 L359.4 94.2 L365.5 92.2 L371.6 90.1 L377.6 88.1 L383.7 86.1 L389.8 84 L395.9 82 L401.9 80 L408 77.9 L414.1 75.9 L420.1 73.8 L426.2 71.8 L432.3 69.8 L438.4 67.7 L444.4 65.7 L450.5 63.7 L456.6 61.6 L462.7 59.6 L468.7 57.6 L474.8 55.5 L480.9 53.5 L487 51.4 L493 49.4 L499.1 47.4 L505.2 45.3 L511.3 43.3 L517.3 41.3 L523.4 39.2 L529.5 37.2 L535.6 35.2 L541.6 33.1 L547.7 31.1 L553.8 29 L559.9 27" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 102.7 L86.1 102.7 L92.1 102.7 L98.2 102.7 L104.3 102.7 L110.4 102.7 L116.4 102.7 L122.5 102.6 L128.6 102.6 L134.7 102.6 L140.7 102.6 L146.8 102.6 L152.9 102.5 L159 102.5 L165 102.5 L171.1 102.4 L177.2 102.4 L183.3 102.3 L189.3 102.3 L195.4 102.2 L201.5 102.2 L207.6 102.1 L213.6 102 L219.7 102 L225.8 101.9 L231.9 101.8 L237.9 101.7 L244 101.6 L250.1 101.5 L256.1 101.3 L262.2 101.2 L268.3 101 L274.4 100.9 L280.4 100.7 L286.5 100.5 L292.6 100.2 L298.7 100 L304.7 99.7 L310.8 99.4 L316.9 99.1 L323 98.8 L329 98.4 L335.1 98 L341.2 97.6 L347.3 97.1 L353.3 96.6 L359.4 96.1 L365.5 95.5 L371.6 94.9 L377.6 94.2 L383.7 93.5 L389.8 92.8 L395.9 92 L401.9 91.1 L408 90.3 L414.1 89.3 L420.1 88.3 L426.2 87.3 L432.3 86.2 L438.4 85.1 L444.4 83.9 L450.5 82.7 L456.6 81.4 L462.7 80.1 L468.7 78.7 L474.8 77.3 L480.9 75.9 L487 74.4 L493 72.9 L499.1 71.3 L505.2 69.7 L511.3 68.1 L517.3 66.4 L523.4 64.7 L529.5 63 L535.6 61.3 L541.6 59.5 L547.7 57.7 L553.8 55.9 L559.9 54.1" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<path d="M351.9 215 L351.9 20" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<text x="357.9" y="200.3" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">break-even about 74k calls</text>
<text x="105.6" y="163.1" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">12k-token prompt with examples</text>
<text x="105.6" y="94.8" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--yellow)">fine-tuned, 2k-token prompt</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Illustrative prices: 3 usd per million tokens for the base model, 4.5 for the fine-tuned one, 2,000 usd to build the fine-tune.</figcaption>
</figure>

Break-even at about 74,000 calls. Below that, the long prompt is cheaper; at a million calls, fine-tuning costs less than a third. (Real numbers vary a lot by provider; the structure doesn't.) And remember the hidden fixed cost: every time the base model improves, you have to fine-tune again, while a prompt usually carries over.

## Rung 5: the weights, by reward

**Reinforcement learning** trains the agent on the outcome of whole trajectories, so it can learn recovery behaviour that imitation can't: what to do after a wrong turn, because it experiences wrong turns. This is how the strongest agent models of the past year were made. OpenAI said its Deep Research agent (February 2025) was trained with end-to-end reinforcement learning on hard browsing tasks; Moonshot's Kimi-Researcher (June 2025) was trained the same way; research systems like Search-R1 applied GRPO with search tools in the loop.

Agentic RL is much harder than the single-answer RL of reasoning models, for reasons that will be familiar by now:

- **Long horizons**: a reward at the end of 50 tool calls has to be credited across all of them.
- **Expensive environments**: every rollout runs real tools, browsers or sandboxes, which are slow and stateful.
- **Reward hacking**: an agent that can edit files will find that editing the test is easier than fixing the code (I wrote about this in the LLM series).

So RL is the rung with the highest ceiling, because it can change capabilities, not just instructions, and the highest cost. It makes sense for model builders and for narrow, high-volume tasks with a reliable reward. For most teams building on top of a frontier model, it's the last resort.

## Words and weights are complements

The GEPA result is sometimes summarised as "prompts beat RL". I'd put it differently. For **knowledge that can be stated** (rules, procedures, gotchas) a prompt is the cheapest place to put it, and an optimizer that reads traces can find it in very few rollouts. For **skills that can't be stated** (fluency, intuition, robustness after errors) weights are where it has to live.

A related line of work last October, **ACE** (Agentic Context Engineering, Zhang et al.), treats the context as an evolving "playbook": after each task the agent adds, refines or removes bullet points of strategy, instead of rewriting the whole prompt. They found that rewriting from scratch tends to collapse into short generic summaries that lose hard-won details, while incremental edits accumulate them. It's memory (post 7) used as a training mechanism.

My rough decision rule:

1. Fix the context first: tools, descriptions, examples. Read traces.
2. If you have a metric and a few hundred examples, run a prompt optimizer before anything else. Hold out a test set.
3. Fine-tune when cost or latency matters at high volume, or when the behaviour you need can't be described.
4. Reach for RL when you own the model, the task is narrow and valuable, and the reward can't be gamed.

## What I take from this

**A scalar reward carries at most one bit per attempt; a trace can carry many.** That's why reflective prompt optimization is so sample-efficient when the fix can be put into words.

**Fine-tuning has a break-even point** at $F / \Delta$ calls, plus a hidden cost every time the base model changes.

**RL changes what the model can do, not just what it's told.** Highest ceiling, highest cost, and the most room for reward hacking.

Next post: all year I've been saying "measure it". Time to talk about how, because the most common way agents are measured hides exactly the thing that matters in production.

<p class="code-note"><span class="code-tag">Code</span> The rule-learning toy, the break-even calculation and the LoRA arithmetic are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a09_prompts_vs_weights.py"><code>a09_prompts_vs_weights.py</code></a>.</p>

**References**

1. Agrawal, L. A., Tan, S., Soylu, D., et al. (2025). GEPA: Reflective prompt evolution can outperform reinforcement learning. *arXiv:2507.19457*; *ICLR 2026*.
2. Zhou, Y., Muresanu, A. I., Han, Z., et al. (2022). Large language models are human-level prompt engineers. *arXiv:2211.01910*.
3. Yang, C., Wang, X., Lu, Y., et al. (2023). Large language models as optimizers. *arXiv:2309.03409*.
4. Yuksekgonul, M., Bianchi, F., Boen, J., et al. (2024). TextGrad: Automatic "differentiation" via text. *arXiv:2406.07496*.
5. Zhang, Q., Hu, C., Upasani, S., et al. (2025). Agentic context engineering: Evolving contexts for self-improving language models. *arXiv:2510.04618*.
6. Hu, E. J., Shen, Y., Wallis, P., et al. (2021). LoRA: Low-rank adaptation of large language models. *arXiv:2106.09685*.
7. Chen, B., Shu, C., Shareghi, E., et al. (2023). FireAct: Toward language agent fine-tuning. *arXiv:2310.05915*.
8. Zeng, A., Liu, M., Lu, R., et al. (2023). AgentTuning: Enabling generalized agent abilities for LLMs. *arXiv:2310.12823*.
9. Jin, B., Zeng, H., Yue, Z., et al. (2025). Search-R1: Training LLMs to reason and leverage search engines with reinforcement learning. *arXiv:2503.09516*.
10. OpenAI (2025). Introducing deep research. *OpenAI blog*, February 2.
11. Ross, S., Gordon, G., & Bagnell, D. (2011). A reduction of imitation learning and structured prediction to no-regret online learning. *AISTATS*. (Why behaviour cloning compounds errors.)
