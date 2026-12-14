[category]: <> (LLMs)
[date]: <> (2026/01/14)
[title]: <> (Process Reward Models, Best-of-N and Test-Time Search (Grading the steps, not just the answer))
[pandoc]: <> (--mathjax)

Last July, both OpenAI and Google DeepMind announced that experimental models had reached gold-medal level at the International Mathematical Olympiad, writing proofs in natural language within the time limit. A year earlier, DeepMind's systems had needed formal proof languages and days of compute to reach silver. What changed wasn't just bigger models. It was how much thinking they were allowed to do at test time, and how that thinking was organized.

The previous post was about training a model to reason with reinforcement learning. This one is about what you do with a reasoning model once you have it, and a fixed budget of compute per question. Do you sample once? Sample many times and vote? Sample many times and let a judge pick? Or search, step by step, pruning bad branches as you go? These turn out to behave very differently, and the reasons are some simple probability.

## Pass@N is the ceiling you can't reach

Suppose a model solves a problem with probability $p$ per attempt. With $N$ independent attempts, the chance that *at least one* is right is

$$\text{pass@}N = 1 - (1 - p)^N$$

That grows fast. Even $p = 0.05$ gives about 64% at $N = 20$. But pass@N assumes an oracle that knows which attempt is the right one. In reality you have to *pick*, and picking is where all the difficulty lives. The gap between pass@N and what you can actually achieve is the price of not having a perfect judge.

## Strategy 1: majority vote

The simplest picker needs no judge at all. Sample $N$ answers and return the most common one. Xuezhi Wang and colleagues called this **self-consistency** in 2022, and it works well when correct reasoning paths tend to converge on the same answer while mistakes scatter.

But mistakes don't always scatter. On a hard problem there's often one *popular* wrong answer, a natural trap. If the trap is more likely than the right answer, majority voting will confidently pick the trap, and more samples only make it more confident. In my toy, majority voting stalls around 34% no matter how many samples, because on hard problems the common mistake out-votes the truth. (It also *drops* at $N = 2$, since a tie between one right and one wrong answer counts as a failure.)

## Strategy 2: best-of-N with an outcome verifier

Better: train a model to judge complete solutions. Karl Cobbe and colleagues at OpenAI did this for grade-school math in 2021: an **outcome reward model** (ORM) that predicts whether a solution's final answer is correct, used to pick the best of $N$ samples. It beat fine-tuning alone by a wide margin.

The weakness is the one from two posts ago: the verifier is a noisy proxy. With more samples you're more likely to have a correct one, but also more likely to have a wrong one that the verifier happens to love. In my toy (verifier noise of 0.8, in units where right minus wrong is 1), best-of-N climbs from 28% to 76% at $N = 128$, well short of the 95% an oracle would get.

## Strategy 3: grade the steps

Here's the key insight from Hunter Lightman and colleagues at OpenAI in their 2023 paper "Let's Verify Step by Step". Instead of only judging finished solutions, train a **process reward model** (PRM) that scores each intermediate step: is this step correct, given the ones before? They had humans label 800,000 individual steps of math solutions (the PRM800K dataset) and found process supervision beat outcome supervision clearly on hard math problems.

Why should grading steps help so much? Look at the arithmetic of long chains. If each step is right with probability $q$ and a solution has $L$ steps, a single attempt is fully right with probability $q^L$. That decays exponentially. But if you can check each step and retry it up to $m$ times, the per-step success becomes $1 - (1-q)^m$, and

$$P(\text{whole solution correct}) = \big(1 - (1 - q)^m\big)^L$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Probability that a solution with L steps is fully correct when each step is 80 percent reliable: one attempt decays as 0.8 to the L and is about 1 percent at 20 steps; checking each step and retrying up to 4 times keeps it near 97 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="187.5" y1="210" x2="187.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="187.5" y="229" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="305" y1="210" x2="305" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="305" y="229" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="422.5" y1="210" x2="422.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="422.5" y="229" text-anchor="middle" font-size="11" font-weight="400">15</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">20</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">number of reasoning steps L</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="116.9" x2="70" y2="116.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="120.9" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="23.7" x2="70" y2="23.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="27.7" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">whole solution correct</text>
<path d="M70 23.7L93.5 61L117 90.8L140.5 114.6L164 133.7L187.5 149L211 161.2L234.5 170.9L258 178.7L281.5 185L305 190L328.5 194L352 197.2L375.5 199.8L399 201.8L422.5 203.4L446 204.8L469.5 205.8L493 206.6L516.5 207.3L540 207.9" style="fill:none;stroke:var(--red);stroke-width:2.5"/><path d="M70 23.7L93.5 31.2L117 38.3L140.5 45.2L164 51.8L187.5 58.1L211 64.2L234.5 70L258 75.6L281.5 81L305 86.2L328.5 91.1L352 95.9L375.5 100.4L399 104.8L422.5 109L446 113.1L469.5 116.9L493 120.7L516.5 124.2L540 127.7" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/><path d="M70 23.7L93.5 24L117 24.3L140.5 24.6L164 24.9L187.5 25.2L211 25.5L234.5 25.8L258 26.1L281.5 26.4L305 26.7L328.5 27L352 27.3L375.5 27.6L399 27.9L422.5 28.1L446 28.4L469.5 28.7L493 29L516.5 29.3L540 29.6" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<line x1="60" y1="268" x2="82" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="88" y="272" text-anchor="start" font-size="12" font-weight="400">one try, outcome only</text><line x1="230" y1="268" x2="252" y2="268" style="stroke:var(--yellow);stroke-width:3"/><text x="258" y="272" text-anchor="start" font-size="12" font-weight="400">step checks, 2 tries</text><line x1="400" y1="268" x2="422" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="428" y="272" text-anchor="start" font-size="12" font-weight="400">step checks, 4 tries</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The arithmetic of long reasoning: errors compound multiplicatively, so catching them at each step is worth exponentially more as chains get longer. (Assuming a perfect step checker.)</figcaption>
</figure>

With $q = 0.8$, a 20-step solution succeeds about 1% of the time in one shot. With step-level checks and up to four tries per step, it's about 97%. Errors compound multiplicatively; catching them early is worth exponentially more as reasoning gets longer.

A PRM makes this usable inside a search. The classic structure is **beam search** over steps: keep the $B$ most promising partial solutions, extend each with several candidate next steps, score them all with the PRM, keep the best $B$, repeat.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Beam search over reasoning steps: from the problem, several first steps are proposed, a process reward model scores them, the best are kept and extended, and branches containing a wrong step are pruned early" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="250" y="10" width="100" height="34" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="300" y="32" text-anchor="middle" font-size="14" font-weight="600">problem</text>
<line x1="300" y1="44" x2="90" y2="78" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/><rect x="45" y="78" width="90" height="32" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="90" y="99" text-anchor="middle" font-size="14" font-weight="600">step 1</text><text x="90" y="124" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--green)">PRM 0.82</text>
<line x1="300" y1="44" x2="230" y2="78" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="185" y="78" width="90" height="32" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="230" y="99" text-anchor="middle" font-size="14" font-weight="600">step 1</text><text x="230" y="124" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--red)">PRM 0.31</text>
<line x1="300" y1="44" x2="370" y2="78" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/><rect x="325" y="78" width="90" height="32" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="370" y="99" text-anchor="middle" font-size="14" font-weight="600">step 1</text><text x="370" y="124" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--green)">PRM 0.77</text>
<line x1="300" y1="44" x2="510" y2="78" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="465" y="78" width="90" height="32" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="510" y="99" text-anchor="middle" font-size="14" font-weight="600">step 1</text><text x="510" y="124" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--red)">PRM 0.12</text>
<line x1="90" y1="110" x2="40" y2="150" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/><rect x="0" y="150" width="80" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="40" y="170" text-anchor="middle" font-size="14" font-weight="600">step 2</text><text x="40" y="195" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--green)">PRM 0.9</text>
<line x1="90" y1="110" x2="140" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="100" y="150" width="80" height="30" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="140" y="170" text-anchor="middle" font-size="14" font-weight="600">step 2</text><text x="140" y="195" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--red)">PRM 0.2</text>
<line x1="370" y1="110" x2="320" y2="150" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/><rect x="280" y="150" width="80" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="320" y="170" text-anchor="middle" font-size="14" font-weight="600">step 2</text><text x="320" y="195" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--green)">PRM 0.85</text>
<line x1="370" y1="110" x2="420" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="380" y="150" width="80" height="30" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="420" y="170" text-anchor="middle" font-size="14" font-weight="600">step 2</text><text x="420" y="195" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--red)">PRM 0.4</text>
<line x1="40" y1="180" x2="40" y2="220" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<line x1="320" y1="180" x2="320" y2="220" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<rect x="0" y="220" width="80" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="40" y="240" text-anchor="middle" font-size="14" font-weight="600">answer</text>
<rect x="280" y="220" width="80" height="30" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="320" y="240" text-anchor="middle" font-size="14" font-weight="600">answer</text>
<text x="500" y="180" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--red)">pruned early:</text>
<text x="500" y="198" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">no need to finish</text>
<text x="500" y="214" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">a doomed solution</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A process reward model scores partial solutions, so the search can spend its budget on promising branches instead of finishing hopeless ones.</figcaption>
</figure>

In my toy (six-step problems, the same verifier noise as the outcome model, the same total number of step generations), PRM-guided beam search rises fastest of all: 69% at $N = 4$, 93% at $N = 16$, and 99% at $N = 128$.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 310" role="img" aria-label="Accuracy against budget N from 1 to 128: oracle pass at N rises to 95 percent, beam search with a process verifier rises fastest to 99 percent, best of N with an outcome verifier reaches 76 percent, and majority voting stalls around 34 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="137.1" y1="210" x2="137.1" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="137.1" y="229" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="204.3" y1="210" x2="204.3" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="204.3" y="229" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="271.4" y1="210" x2="271.4" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="271.4" y="229" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="338.6" y1="210" x2="338.6" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="338.6" y="229" text-anchor="middle" font-size="11" font-weight="400">16</text>
<line x1="405.7" y1="210" x2="405.7" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="405.7" y="229" text-anchor="middle" font-size="11" font-weight="400">32</text>
<line x1="472.9" y1="210" x2="472.9" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="472.9" y="229" text-anchor="middle" font-size="11" font-weight="400">64</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">128</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">budget N (full solutions, or the same number of step expansions)</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="116.9" x2="70" y2="116.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="120.9" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="23.7" x2="70" y2="23.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="27.7" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">accuracy</text>
<path d="M70 157.3L137.1 182.2L204.3 156.5L271.4 153L338.6 146.9L405.7 145.9L472.9 146.7L540 145.5" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/><circle cx="70" cy="157.3" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="137.1" cy="182.2" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="204.3" cy="156.5" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="271.4" cy="153" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="338.6" cy="146.9" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="405.7" cy="145.9" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="472.9" cy="146.7" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="540" cy="145.5" r="3.2" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/>
<path d="M70 157.3L137.1 138.5L204.3 121.7L271.4 108.9L338.6 97.3L405.7 83.5L472.9 77L540 68.2" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><circle cx="70" cy="157.3" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="137.1" cy="138.5" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="204.3" cy="121.7" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="271.4" cy="108.9" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="338.6" cy="97.3" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="405.7" cy="83.5" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="472.9" cy="77" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="540" cy="68.2" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<path d="M70 157.3L137.1 127.1L204.3 100.5L271.4 78.7L338.6 57.8L405.7 45.3L472.9 38.1L540 32.5" style="fill:none;stroke:var(--muted);stroke-width:2.5" stroke-dasharray="5 4"/><circle cx="70" cy="157.3" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="137.1" cy="127.1" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="204.3" cy="100.5" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="271.4" cy="78.7" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="338.6" cy="57.8" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="405.7" cy="45.3" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="472.9" cy="38.1" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="540" cy="32.5" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/>
<path d="M70 158.4L137.1 123.2L204.3 80.7L271.4 64.7L338.6 36.4L405.7 28L472.9 26L540 25" style="fill:none;stroke:var(--green);stroke-width:2.5"/><circle cx="70" cy="158.4" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="137.1" cy="123.2" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="204.3" cy="80.7" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="271.4" cy="64.7" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="338.6" cy="36.4" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="405.7" cy="28" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="472.9" cy="26" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="540" cy="25" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<line x1="60" y1="268" x2="82" y2="268" style="stroke:var(--muted);stroke-width:3" stroke-dasharray="5 4"/><text x="88" y="272" text-anchor="start" font-size="12" font-weight="400">pass@N (an oracle picks)</text><line x1="230" y1="268" x2="252" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="258" y="272" text-anchor="start" font-size="12" font-weight="400">beam search + process verifier</text><line x1="400" y1="268" x2="422" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="428" y="272" text-anchor="start" font-size="12" font-weight="400">best-of-N + outcome verifier</text>
<line x1="60" y1="288" x2="82" y2="288" style="stroke:var(--yellow);stroke-width:3"/><text x="88" y="292" text-anchor="start" font-size="12" font-weight="400">majority vote</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Six-step problems, a common wrong answer, verifiers with the same noise. Checking steps lets the search repair mistakes as they happen, so it can even beat an oracle that only sees complete attempts. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l10_test_time_search.py">See the code</a></figcaption>
</figure>

It even beats the oracle's pass@N curve. That's not a mistake, and it's the most important thing in this post. Pass@N picks from $N$ *complete, independent* attempts. Beam search doesn't make complete independent attempts. It repairs errors as they happen, building solutions that no single independent attempt would have produced. On a hard problem where every full attempt has some fatal error somewhere, search can still assemble a correct one step by step.

## The catch: who grades the grader?

This is too good to be the whole story, and it isn't. My toy assumes the PRM is as accurate on partial solutions as the ORM is on complete ones. In reality, judging whether step 3 of 12 is "on the right track" is hard. Labelling steps with humans is expensive, so later work (Math-Shepherd, among others) estimated step quality automatically: roll out many completions from a partial solution and see how often they reach the right answer. That's a Monte Carlo value estimate, noisy and costly.

And PRMs can be exploited like any reward model. If the search optimizes hard against a PRM, it finds steps that *look* good to the PRM. The DeepSeek-R1 paper included a section on "unsuccessful attempts" where they tried PRMs and Monte Carlo tree search and found both hard to scale: fine-grained step definitions are ambiguous, learned PRMs get reward-hacked, and the search space of language is enormous compared with Go. They got further with plain RL and long chains of thought, where the model learns to check itself.

So the field has partly converged on a hybrid: train the model with RL so that verification and backtracking happen *inside* its own chain of thought, then add external selection (voting, verifiers, sometimes search) on top for the hardest problems.

## Spending compute wisely

Charlie Snell and colleagues (2024) asked the economic question directly: given a fixed amount of test-time compute, what's the best way to spend it? Their answer was "it depends on difficulty". For easy problems, sampling a few full answers and picking with a verifier is enough. For hard ones, search with a PRM or sequential revision pays off. Allocating compute adaptively per question was about four times more efficient than uniform best-of-N, and on problems where a small model had some chance of success, a small model plus clever test-time compute could beat a model 14 times larger.

That's the same lesson as in banking risk models: one-size-fits-all review is wasteful. Spend the scrutiny where the uncertainty is.

## What I take from this

**Selection is the bottleneck, not generation.** Models can often produce a right answer somewhere in their samples. The hard part is recognising it.

**Errors compound, so check early.** In any long chain (a proof, a code change, a multi-step financial calculation) the probability of being fully right decays exponentially with length. Checkpoints that catch mistakes mid-way are worth far more than a final inspection.

**Verifiers are reward models with all the same problems.** Every judge can be gamed. Search amplifies whatever the judge gets wrong, so the quality of the judge matters more than the cleverness of the search.

Next time: a completely different way to generate text, one that writes the whole answer at once and refines it, the way image models do.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l10_test_time_search.py"><code>l10_test_time_search.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Cobbe, K., Kosaraju, V., Bavarian, M., et al. (2021). Training verifiers to solve math word problems. *arXiv:2110.14168*.
2. Wang, X., Wei, J., Schuurmans, D., et al. (2023). Self-consistency improves chain of thought reasoning in language models. *ICLR 2023*.
3. Lightman, H., Kosaraju, V., Burda, Y., et al. (2024). Let's verify step by step. *ICLR 2024*.
4. Wang, P., Li, L., Shao, Z., et al. (2024). Math-Shepherd: Verify and reinforce LLMs step-by-step without human annotations. *ACL 2024*.
5. Snell, C., Lee, J., Xu, K., and Kumar, A. (2025). Scaling LLM test-time compute optimally can be more effective than scaling model parameters. *ICLR 2025*.
6. DeepSeek-AI (2025). DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning. *arXiv:2501.12948*. (Section on unsuccessful attempts.)
7. Google DeepMind (2025). Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad. Blog post, July.
