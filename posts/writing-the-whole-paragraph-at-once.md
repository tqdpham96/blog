[category]: <> (LLMs)
[date]: <> (2026/02/25)
[title]: <> (Masked Diffusion Language Models and Parallel Decoding (Writing the whole paragraph at once))
[pandoc]: <> (--mathjax)

Every language model I've written about so far is **autoregressive**: it writes one token, then the next, then the next, each conditioned on everything before. It's a natural fit for text, and it's also a bottleneck. A 1,000-token answer needs 1,000 sequential forward passes, and as we'll see in the last post of this series, each pass is limited by memory bandwidth, not compute. The GPU spends most of its time waiting.

Image generators don't work like that. Diffusion models start from noise and refine the *whole* image over a few dozen steps. For years, people tried to bring that idea to text with limited success, because text is discrete: you can't add a little Gaussian noise to the word "cat". That changed last year. In February, a lab called Inception launched Mercury, a commercial diffusion language model for code claiming over 1,000 tokens per second on standard GPUs. The same month, a team from Renmin University and Ant Group released LLaDA, an 8B-parameter diffusion model competitive with similarly sized autoregressive models. In May, Google showed Gemini Diffusion. Suddenly "diffusion LLM" was a real thing.

This post is about how discrete diffusion works for text, the elegant math that makes its training objective almost identical to a masked language model, and the one problem that makes parallel generation genuinely hard.

## Noise, for words: masking

The trick that works best is simple: the "noise" is **masking**. The forward process takes a clean sentence $x_0$ and, at noise level $t \in [0, 1]$, independently replaces each token with a special [MASK] token with probability $t$. At $t = 0$ the text is clean; at $t = 1$ it's entirely masks.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Masked diffusion: the forward process masks more tokens as t goes from 0 to 1 until everything is masked; the reverse process starts from all masks and fills in several tokens per step" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="40" y="35" text-anchor="end" font-size="12" font-weight="600">t = 0</text><rect x="55" y="15" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="95" y="35" text-anchor="middle" font-size="12" font-weight="600">The</text><rect x="143" y="15" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="183" y="35" text-anchor="middle" font-size="12" font-weight="600">cat</text><rect x="231" y="15" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="271" y="35" text-anchor="middle" font-size="12" font-weight="600">sat</text><rect x="319" y="15" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="359" y="35" text-anchor="middle" font-size="12" font-weight="600">on</text><rect x="407" y="15" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="447" y="35" text-anchor="middle" font-size="12" font-weight="600">the</text><rect x="495" y="15" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="535" y="35" text-anchor="middle" font-size="12" font-weight="600">mat</text>
<text x="40" y="80" text-anchor="end" font-size="12" font-weight="600">t = 0.5</text><rect x="55" y="60" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="95" y="80" text-anchor="middle" font-size="12" font-weight="600">The</text><rect x="143" y="60" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="183" y="80" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="231" y="60" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="271" y="80" text-anchor="middle" font-size="12" font-weight="600">sat</text><rect x="319" y="60" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="359" y="80" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="407" y="60" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="447" y="80" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="495" y="60" width="80" height="30" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="535" y="80" text-anchor="middle" font-size="12" font-weight="600">mat</text>
<text x="40" y="125" text-anchor="end" font-size="12" font-weight="600">t = 1</text><rect x="55" y="105" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="95" y="125" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="143" y="105" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="183" y="125" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="231" y="105" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="271" y="125" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="319" y="105" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="359" y="125" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="407" y="105" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="447" y="125" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text><rect x="495" y="105" width="80" height="30" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="535" y="125" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">[MASK]</text>
<line x1="585" y1="30" x2="585" y2="115" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/>
<text x="592" y="75" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">add noise</text>
<text x="300" y="170" text-anchor="middle" font-size="12" font-weight="600">reverse: start from all [MASK], predict every masked token at once,</text>
<text x="300" y="190" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">commit some of them, repeat. The same network fills any position, in any order.</text>
<text x="300" y="225" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--green)">one forward pass can write many tokens, instead of exactly one</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Instead of writing left to right, the model refines a whole draft. Training is just: mask a random fraction, predict the missing tokens.</figcaption>
</figure>

The reverse process, which the model learns, goes the other way. Given a partially masked sequence $x_t$, a transformer (with no causal mask, so it sees the whole sequence) predicts a distribution over the original token at every masked position. To generate, start from all masks, predict, commit some of the predictions, and repeat with fewer masks until none are left.

Jacob Austin and colleagues laid out discrete diffusion in general in 2021 (D3PM). Then a burst of work in 2024 (Subham Sahoo and colleagues' MDLM, Jiaxin Shi and colleagues' MD4, Jingyang Ou and colleagues' RADD) showed that for the masking process the training objective simplifies beautifully. The negative log-likelihood is bounded by

$$-\log p_\theta(x_0) \le \int_0^1 \frac{1}{t}\, \mathbb{E}_{x_t}\Big[\sum_{i \,:\, x_t^i = \text{[MASK]}} -\log p_\theta\big(x_0^i \mid x_t\big)\Big]\, dt$$

Read it slowly, because it's surprisingly familiar. Pick a random masking rate $t$, mask that fraction of tokens, and train the model with cross-entropy to fill them in, weighting by $1/t$. That's BERT's masked language modelling, with a random mask rate and a principled weight. The weight $1/t$ makes it a proper likelihood bound, so diffusion models can be compared with autoregressive models on perplexity. Ou and colleagues even showed the optimal denoiser doesn't need to know $t$ at all: it just predicts each masked token's conditional distribution given the visible ones.

There's another lovely connection. An autoregressive model factorizes $p(x)$ in one fixed order, left to right. A masked diffusion model is effectively trained on *all* orders at once: every possible pattern of which tokens are known and which aren't. That's why LLaDA's authors could show it handles the "reversal curse" (completing the previous line of a poem given the next one) much better than a left-to-right model. It's never been told that text only flows one way.

## The problem: parallel sampling forgets dependencies

Here's where it gets tricky. The model predicts a separate distribution $p_\theta(x^i \mid x_t)$ for each masked position. If you commit several masked tokens in the same step, you sample each from its own distribution **independently**. That's an approximation, and sometimes a terrible one.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 240" role="img" aria-label="The independence problem: given The best city is, two masked slots each have marginals New 50 percent San 50 percent and York 50 percent Francisco 50 percent; sampling them independently produces New Francisco or San York half the time" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="300" y="24" text-anchor="middle" font-size="14" font-weight="600">"The best city is [MASK] [MASK]"</text>
<rect x="60" y="45" width="200" height="70" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<text x="160" y="70" text-anchor="middle" font-size="13" font-weight="400">slot 1: New 50%</text>
<text x="160" y="92" text-anchor="middle" font-size="13" font-weight="400">San 50%</text>
<rect x="340" y="45" width="200" height="70" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<text x="440" y="70" text-anchor="middle" font-size="13" font-weight="400">slot 2: York 50%</text>
<text x="440" y="92" text-anchor="middle" font-size="13" font-weight="400">Francisco 50%</text>
<line x1="160" y1="115" x2="200" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="440" y1="115" x2="400" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="70" y="150" width="220" height="60" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="180" y="177" text-anchor="middle" font-size="14" font-weight="600">New York or</text><text x="180" y="195" text-anchor="middle" font-size="12" font-weight="400">San Francisco: 50%</text>
<rect x="310" y="150" width="220" height="60" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="420" y="177" text-anchor="middle" font-size="14" font-weight="600">New Francisco or</text><text x="420" y="195" text-anchor="middle" font-size="12" font-weight="400">San York: 50%</text>
<text x="300" y="232" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">each marginal is right; sampling them together is wrong</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Parallel sampling from per-token marginals ignores the dependence between tokens. The fix is to commit one of them first, or to unmask tokens that do not depend on each other.</figcaption>
</figure>

Each slot's marginal distribution is correct: "New" and "San" really are 50/50 for the first slot, "York" and "Francisco" for the second. But the two slots are tightly dependent, and sampling them independently gives "New Francisco" or "San York" half the time. In information-theory terms, the error you make per step is the **total correlation** among the tokens you commit together:

$$D_{\mathrm{KL}}\Big(p(x^{i}, x^{j}, \dots \mid x_t)\;\Big\|\; \prod_k p(x^k \mid x_t)\Big)$$

which is zero only if those tokens are conditionally independent given what's already visible. One token per step is exact (it's just any-order autoregression). More tokens per step is faster and less accurate.

I measured this on a toy "language" where I can compute everything exactly: a Markov chain over four tokens with some forbidden transitions, 12 tokens long, and a *perfect* denoiser (exact conditionals via forward-backward). Any invalid output is purely the fault of parallel sampling.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Share of invalid sequences against the number of denoising steps for 12 tokens: unmasking random positions in parallel gives 10 percent invalid at 6 steps, 36 percent at 3 and 96 percent in one step; confidence ordering alone is worse; confidence ordering that never unmasks two neighbours together stays below 8 percent even at about 3 steps" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="107.6" y1="210" x2="107.6" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="107.6" y="229" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="145.2" y1="210" x2="145.2" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="145.2" y="229" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="182.8" y1="210" x2="182.8" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="182.8" y="229" text-anchor="middle" font-size="11" font-weight="400">3</text>
<line x1="220.4" y1="210" x2="220.4" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="220.4" y="229" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="295.6" y1="210" x2="295.6" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="295.6" y="229" text-anchor="middle" font-size="11" font-weight="400">6</text>
<line x1="521.2" y1="210" x2="521.2" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="521.2" y="229" text-anchor="middle" font-size="11" font-weight="400">12 (one token per step)</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">denoising steps used to write 12 tokens</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="65" y1="115" x2="70" y2="115" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="119" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="20" x2="70" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">invalid sequences</text>
<path d="M521.2 209.8L295.6 191.6L220.4 165.9L182.8 142.6L145.2 96.4L107.6 27.6" style="fill:none;stroke:var(--red);stroke-width:2.5"/><circle cx="521.2" cy="209.8" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="295.6" cy="191.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="220.4" cy="165.9" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="182.8" cy="142.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="145.2" cy="96.4" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="107.6" cy="27.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<path d="M521.2 209.4L295.6 177.9L220.4 150.3L182.8 130.8L145.2 94.7L107.6 28.2" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><circle cx="521.2" cy="209.4" r="3.4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="295.6" cy="177.9" r="3.4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="220.4" cy="150.3" r="3.4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="182.8" cy="130.8" r="3.4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="145.2" cy="94.7" r="3.4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="107.6" cy="28.2" r="3.4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<path d="M521.2 209.6L314.4 207L246.7 203.5L209.1 201.5L175.3 196.1L175.3 195.8" style="fill:none;stroke:var(--green);stroke-width:2.5"/><circle cx="521.2" cy="209.6" r="3.4" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="314.4" cy="207" r="3.4" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="246.7" cy="203.5" r="3.4" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="209.1" cy="201.5" r="3.4" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="175.3" cy="196.1" r="3.4" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="175.3" cy="195.8" r="3.4" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<line x1="60" y1="268" x2="82" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="88" y="272" text-anchor="start" font-size="12" font-weight="400">random positions</text><line x1="235" y1="268" x2="257" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="263" y="272" text-anchor="start" font-size="12" font-weight="400">most confident first</text><line x1="410" y1="268" x2="432" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="438" y="272" text-anchor="start" font-size="12" font-weight="400">confident, never two neighbours</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A perfect denoiser, so every error comes from sampling several tokens independently in one step. Choosing which tokens to commit together matters as much as how many. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l11_masked_diffusion.py">See the code</a></figcaption>
</figure>

Committing one token per step: essentially zero invalid sequences. Two random tokens per step (6 steps): 10% invalid. Four per step: 36%. All twelve at once: 96%. A perfect model, ruined purely by the sampling schedule.

## Which tokens to commit together?

Most practical samplers commit the tokens the model is **most confident** about (LLaDA's "low-confidence remasking" is a version of this). Intuitively, confident tokens are nearly deterministic, and nearly deterministic tokens can't conflict much.

In my toy, plain confidence ordering was actually *worse* than random (17% invalid at 6 steps versus 10%). The reason is instructive: the most confident masked positions are the ones next to already-revealed tokens, and those tend to be adjacent to each other, which is exactly where the dependencies are strongest. Confidence tells you about each token alone, not about pairs.

A simple fix: be confident but **spread out**, never committing two neighbouring masked tokens in the same step. That drops the invalid rate to 1.6% at about six steps and 7.5% at under three steps, compared with roughly 36% for random at three. The general principle, which the 2025 papers on faster samplers keep rediscovering in more sophisticated forms, is that you should commit tokens that are *conditionally independent* of each other given the current draft. Confidence is a rough proxy for that; structure matters more.

## Diffusion and reasoning

What about reasoning, the theme of the last few posts? Two directions are interesting.

First, RL works here too. In April, a group at UCLA released d1, adapting GRPO-style reinforcement learning to masked diffusion models (the awkward part is that a diffusion model doesn't give you an easy log-probability for a whole sequence, so they approximate it). It improved math and planning benchmarks in the same way RL helped autoregressive models.

Second, and more speculatively, diffusion's ability to revise a whole draft fits some reasoning tasks naturally. Sudoku-like constraint problems, planning, and code where a later line constrains an earlier one are awkward for left-to-right generation, which can never go back. A model that refines a complete draft can, in principle, fix the beginning after seeing the end. Whether that turns into a real advantage on hard reasoning at scale is, as far as I can tell, still open. The speed advantage, on the other hand, is real today, especially for code.

## What I take from this

**Masking is all the noise you need.** The diffusion objective for text reduces to "mask some tokens, predict them, weight by $1/t$". The elegance of that reduction is what made discrete diffusion work.

**Parallelism has an exact price.** The cost of committing several tokens at once is their dependence, measurable as a KL divergence. No model quality can remove it; only a smarter choice of what to commit together.

**Order is a modelling choice.** Left-to-right is a convenience, not a law of language. Models that learn all orders behave differently, sometimes better, on tasks where information flows backwards.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l11_masked_diffusion.py"><code>l11_masked_diffusion.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Austin, J., Johnson, D. D., Ho, J., Tarlow, D., and van den Berg, R. (2021). Structured denoising diffusion models in discrete state-spaces. *NeurIPS 2021*.
2. Sahoo, S. S., Arriola, M., Schiff, Y., et al. (2024). Simple and effective masked diffusion language models. *NeurIPS 2024*.
3. Shi, J., Han, K., Wang, Z., Doucet, A., and Titsias, M. K. (2024). Simplified and generalized masked diffusion for discrete data. *NeurIPS 2024*.
4. Ou, J., Nie, S., Xue, K., et al. (2025). Your absorbing discrete diffusion secretly models the conditional distributions of clean data. *ICLR 2025*.
5. Lou, A., Meng, C., and Ermon, S. (2024). Discrete diffusion modeling by estimating the ratios of the data distribution. *ICML 2024*.
6. Nie, S., Zhu, F., You, Z., et al. (2025). Large language diffusion models. *arXiv:2502.09992*.
7. Zhao, S., Gupta, D., Zheng, Q., and Grover, A. (2025). d1: Scaling reasoning in diffusion large language models via reinforcement learning. *arXiv:2504.12216*.
8. Inception Labs (2025). Mercury: Ultra-fast language models based on diffusion. *arXiv:2506.17298*.
