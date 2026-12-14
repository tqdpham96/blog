[category]: <> (LLMs)
[date]: <> (2026/04/22)
[title]: <> (Latent Reasoning, Continuous Chain-of-Thought and the Bottleneck of Words (Thinking without words))
[pandoc]: <> (--mathjax)

When a reasoning model "thinks", it writes. Thousands of tokens of "let me try this... no wait... so if $x = 3$ then..." before the final answer. Everything I wrote about in the RL and search posts depends on this: the chain of thought is where the model does its extra computation, and the place where we can watch it.

But there's something odd about it. Inside the model, each layer passes along a vector of thousands of numbers. Then, at every single step, all of that gets squeezed into one discrete choice, a single token out of a vocabulary of maybe 128,000, which is fed back in as input. If you think about it as a communication channel, the model's reasoning is forced through an absurdly narrow pipe.

So a natural question, and one of the most interesting research threads of the last year and a bit: what if the model didn't have to write its thoughts down? What if it could reason in its own continuous representation, "thinking without words"? This post is about why that might be more powerful, the evidence so far, and why a lot of people in AI safety really hope it doesn't take over.

## Why chain of thought helps at all

First, why does writing help a transformer think? There's a clean theoretical answer. A transformer without chain of thought does a fixed number of layers of computation per token, no matter how hard the problem is. Results from computational complexity (William Merrill and Ashish Sabharwal's work, among others) show that fixed-depth transformers are limited to a fairly weak class of parallel computations; they provably can't solve some sequential problems, like tracking the state of a long sequence of operations, in a single forward pass. Each token of chain of thought gives the model another full pass through its layers, with its earlier conclusions available as input. With enough intermediate steps, a transformer can simulate any computation. Writing is how a fixed-depth network gets *variable* depth.

So the tokens are acting as a scratchpad and a memory. The question is whether that scratchpad has to be made of words.

## The bandwidth argument

Each step of written reasoning carries at most

$$\log_2 |V| \approx \log_2 128{,}000 \approx 17 \text{ bits}$$

of information forward, where $|V|$ is the vocabulary size. In practice far less, since most tokens are predictable. Meanwhile the hidden state right before that token is a vector of, say, 4,096 numbers. Even at 16-bit precision, that's 65,536 bits of room. Sampling a token throws almost all of it away.

What gets thrown away matters. Suppose the model is unsure whether to try approach A or approach B. Its hidden state can represent that uncertainty, something like "60% A, 40% B, and here's what each would need". But the moment it writes a token, it has to commit: it writes about A, and B is gone unless it explicitly comes back to it later. A written chain of thought is like a depth-first search that has to pick one branch at every junction.

## Coconut: feeding the thought back in

In December 2024, Shibo Hao and colleagues at Meta proposed **Coconut** (Chain of Continuous Thought). The idea is simple: for some reasoning steps, don't sample a token at all. Take the last hidden state and feed it directly back as the next input embedding.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Left: chain of thought, where each step the model samples one token and feeds it back. Right: continuous thought, where the last hidden state is fed back directly as the next input without being turned into a token" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="20" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--red)">written chain of thought</text>
<rect x="30" y="40" width="70" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="65" y="65" text-anchor="middle" font-size="14" font-weight="600">model</text><line x1="65" y1="80" x2="65" y2="110" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/><rect x="30" y="110" width="70" height="30" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="65" y="130" text-anchor="middle" font-size="14" font-weight="600">token</text><line x1="100" y1="125" x2="115" y2="60" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/><rect x="115" y="40" width="70" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="150" y="65" text-anchor="middle" font-size="14" font-weight="600">model</text><line x1="150" y1="80" x2="150" y2="110" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/><rect x="115" y="110" width="70" height="30" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="150" y="130" text-anchor="middle" font-size="14" font-weight="600">token</text><line x1="185" y1="125" x2="200" y2="60" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/><rect x="200" y="40" width="70" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="235" y="65" text-anchor="middle" font-size="14" font-weight="600">model</text><line x1="235" y1="80" x2="235" y2="110" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/><rect x="200" y="110" width="70" height="30" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="235" y="130" text-anchor="middle" font-size="14" font-weight="600">token</text>
<text x="150" y="170" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--red)">each step: about 17 bits survive</text>
<text x="150" y="188" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">(one token out of about 128k)</text>
<text x="450" y="20" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--blue)">continuous thought</text>
<rect x="330" y="40" width="70" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="365" y="65" text-anchor="middle" font-size="14" font-weight="600">model</text><line x1="400" y1="60" x2="415" y2="60" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><rect x="415" y="40" width="70" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="450" y="65" text-anchor="middle" font-size="14" font-weight="600">model</text><line x1="485" y1="60" x2="500" y2="60" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><rect x="500" y="40" width="70" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="535" y="65" text-anchor="middle" font-size="14" font-weight="600">model</text>
<text x="450" y="105" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--blue)">the hidden state itself is passed on</text>
<text x="450" y="170" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--blue)">each step: thousands of numbers survive</text>
<text x="450" y="188" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">(e.g. 4096 x 16 bits)</text>
<text x="300" y="232" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--muted)">more bandwidth, more parallel hypotheses, and nothing a human can read</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Coconut-style latent reasoning skips the sampling step. It keeps a superposition of possibilities alive, at the price of transparency.</figcaption>
</figure>

They trained it with a curriculum, gradually replacing written reasoning steps with continuous ones. On logical reasoning tasks that need search, such as finding a path through a graph of facts, Coconut beat ordinary chain of thought while using fewer steps. And when they probed the continuous thoughts, they found something lovely: the hidden state encoded *several* possible next nodes at once, with weights reflecting how promising each looked. The model was doing something like a **breadth-first search** in superposition, keeping multiple paths alive and pruning them as evidence came in, instead of committing to one.

I tried to capture that difference in a toy. Random seven-layer graphs with dead ends, a start node and a goal. At each step the "reasoner" has a noisy sense of which nodes can still reach the goal. A written chain of thought samples one next node and commits. A continuous thought can keep up to $k$ candidate nodes alive.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Share of solvable graphs solved: committing to one written path solves 39 percent, keeping 2 candidate paths 69 percent, 3 paths 82 percent, 4 paths 88 percent, and keeping all of them in superposition 100 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="20" x2="80" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="200" x2="80" y2="200" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="204" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="75" y1="114.3" x2="80" y2="114.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="118.3" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="75" y1="28.6" x2="80" y2="28.6" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="32.6" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(36 110) rotate(-90)" text-anchor="middle" font-size="12">graphs solved</text>
<line x1="80" y1="200" x2="540" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="94" y="132.5" width="64" height="67.5" rx="2" style="fill:var(--red)"/><text x="126" y="126.5" text-anchor="middle" font-size="12" font-weight="600">39.4%</text><text x="126" y="218" text-anchor="middle" font-size="12" font-weight="400">1 (written path)</text><rect x="186" y="82.2" width="64" height="117.8" rx="2" style="fill:var(--yellow)"/><text x="218" y="76.2" text-anchor="middle" font-size="12" font-weight="600">68.7%</text><text x="218" y="218" text-anchor="middle" font-size="12" font-weight="400">2</text><rect x="278" y="60.1" width="64" height="139.9" rx="2" style="fill:var(--yellow)"/><text x="310" y="54.1" text-anchor="middle" font-size="12" font-weight="600">81.6%</text><text x="310" y="218" text-anchor="middle" font-size="12" font-weight="400">3</text><rect x="370" y="48.5" width="64" height="151.5" rx="2" style="fill:var(--green)"/><text x="402" y="42.5" text-anchor="middle" font-size="12" font-weight="600">88.4%</text><text x="402" y="218" text-anchor="middle" font-size="12" font-weight="400">4</text><rect x="462" y="28.6" width="64" height="171.4" rx="2" style="fill:var(--blue)"/><text x="494" y="22.6" text-anchor="middle" font-size="12" font-weight="600">100.0%</text><text x="494" y="218" text-anchor="middle" font-size="12" font-weight="400">all (BFS)</text>
<text x="310" y="240" text-anchor="middle" font-size="12" font-weight="400">candidate paths kept alive per step</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Seven-layer graphs with dead ends and a noisy sense of which way is promising. Committing to one step at a time is what writing a chain of thought forces; a continuous state can hedge. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l12_latent_reasoning.py">See the code</a></figcaption>
</figure>

Committing to one path solves 39% of the solvable graphs. Keeping two candidates in play nearly doubles that to 69%; four gets 88%; keeping everything (true breadth-first search) solves all of them. The gain from hedging is enormous when early choices are hard to judge. Of course, a written chain of thought can also backtrack ("wait, that's a dead end, let me go back"), but that costs tokens and requires noticing the dead end. Superposition gets the hedge for free.

## Other ways to think silently

Coconut isn't the only approach.

**Recurrent depth.** In February last year, Jonas Geiping and colleagues released a 3.5B-parameter model that can loop a block of its layers as many times as it wants before emitting each token. Harder problems get more iterations. It's test-time compute without any extra tokens: the model "thinks longer" by running its middle layers repeatedly, entirely in latent space. Their results showed accuracy on reasoning benchmarks improving with the number of iterations, much like longer chains of thought.

**Filler tokens.** A stranger finding (Jacob Pfau and colleagues, 2024): on some tasks, models trained to output meaningless filler like "......" before answering do better than models that answer immediately. The dots carry no information, but each one buys another forward pass of computation in the hidden states. The words are irrelevant; the extra depth is what helps. That's a strong hint that the visible chain of thought is not always where the real work happens.

## The case for keeping the words

Now the catch, and it's a big one. Right now, the chain of thought is one of the best tools we have for understanding what a model is doing. The reward-hacking examples from last October were caught precisely because the models *wrote down* things like "let's hack the test". A model reasoning in an opaque vector would give us no such window.

Last July, a long list of researchers from OpenAI, Google DeepMind, Anthropic, Meta and academia co-authored a position paper titled "Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety". Their argument: the fact that today's most capable models think in human-readable language is a lucky accident of how they're built, it's very useful for oversight, and developers should think hard before making architectural or training choices that destroy it. Latent reasoning is exactly such a choice.

There's an important nuance though: the written chain of thought isn't fully faithful even now. Miles Turpin and colleagues showed in 2023 that models' stated reasons can omit what really drove their answers (for example, a biased hint in the prompt). An Anthropic study last April found that reasoning models mentioned a hint they'd actually used only a minority of the time. So the window is real but cloudy. Still, a cloudy window is much better than a wall.

So there's a genuine tension. Latent reasoning is probably more efficient, and might be more powerful. Written reasoning is more inspectable. My guess is we'll see hybrids: models that reason in latent space for short, local steps (arithmetic, pattern matching) and write down the higher-level plan. That's roughly how I work through a hard derivation: I don't narrate every algebraic step to myself, but I do write down the key moves.

## What I take from this

**Tokens are a narrow pipe.** Every written reasoning step forces a commitment and discards most of what the model "knew" at that moment. Seeing chain of thought as a bandwidth bottleneck explains a lot about why it's slow, and why hedging helps.

**Search is about keeping options alive.** The difference between 39% and 100% in my toy is entirely about how many hypotheses you can carry forward at once. Same lesson as beam search last post, and the same lesson as keeping a proper probability distribution instead of a single best guess.

**Legibility is worth paying for.** In banking, we routinely accept slightly less accurate models because they're explainable to a regulator. For AI systems that may become much more capable than us, I think the same trade will matter far more, and readable reasoning is the cheapest form of explainability we're ever likely to get.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l12_latent_reasoning.py"><code>l12_latent_reasoning.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Hao, S., Sukhbaatar, S., Su, D., et al. (2024). Training large language models to reason in a continuous latent space. *arXiv:2412.06769*.
2. Geiping, J., McLeish, S., Jain, N., et al. (2025). Scaling up test-time compute with latent reasoning: A recurrent depth approach. *arXiv:2502.05171*.
3. Merrill, W., and Sabharwal, A. (2024). The expressive power of transformers with chain of thought. *ICLR 2024*.
4. Pfau, J., Merrill, W., and Bowman, S. R. (2024). Let's think dot by dot: Hidden computation in transformer language models. *COLM 2024*.
5. Korbak, T., Balesni, M., Barnes, E., et al. (2025). Chain of thought monitorability: A new and fragile opportunity for AI safety. *arXiv:2507.11473*.
6. Turpin, M., Michael, J., Perez, E., and Bowman, S. R. (2023). Language models don't always say what they think: Unfaithful explanations in chain-of-thought prompting. *NeurIPS 2023*.
7. Chen, Y., Benton, J., Radhakrishnan, A., et al. (2025). Reasoning models don't always say what they think. *Anthropic*, April.
8. Wei, J., Wang, X., Schuurmans, D., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *NeurIPS 2022*.
