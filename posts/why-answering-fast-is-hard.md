[category]: <> (LLMs)
[date]: <> (2026/12/09)
[title]: <> (Speculative Decoding, Quantization and the Economics of Inference (Why answering fast is hard))
[pandoc]: <> (--mathjax)

Last post of the series, and the most down-to-earth one. Everything so far (scaling, architectures, RL, search, longer thinking) eventually runs into the same wall: somebody has to pay for every token the model generates. And with reasoning models writing thousands of tokens of chain of thought per question, the cost of *inference*, not training, has become the dominant economics of the whole field.

Here's something that surprised me when I first looked closely: generating text one token at a time is one of the most inefficient things you can ask a GPU to do. The chip sits mostly idle. Understanding why, and the clever tricks people use to get around it, is the most practical thing I've learned about LLMs this year.

## The speed limit is memory, not maths

To generate one token, the model runs a forward pass that uses every weight once. For a 70B-parameter model in 16-bit precision, that's 140 GB of weights that must be streamed from the GPU's memory into its compute units. A single H100 moves data at about 3.35 TB/s. So even if the arithmetic were instantaneous,

$$t_{\text{token}} \;\ge\; \frac{\text{bytes of weights}}{\text{memory bandwidth}} = \frac{140 \times 10^{9}}{3.35 \times 10^{12}} \approx 42 \text{ ms}$$

which caps you at about 24 tokens per second for one user, on one GPU's worth of bandwidth.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 240" role="img" aria-label="Lower bound on milliseconds per token at batch size one from reading all weights at 3.35 terabytes per second: 8B at 16 bit 4.8 ms, 70B at 16 bit 42 ms, at 8 bit 21 ms, at 4 bit 10 ms, 405B at 8 bit 121 ms" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="120" y="33" text-anchor="end" font-size="12" font-weight="600">8B, 16-bit</text><rect x="130" y="19" width="11" height="22" rx="2" style="fill:var(--blue)"/><text x="147" y="35" text-anchor="start" font-size="12" font-weight="600">4.8 ms  (208 tok/s)</text><text x="120" y="69" text-anchor="end" font-size="12" font-weight="600">70B, 16-bit</text><rect x="130" y="55" width="95.5" height="22" rx="2" style="fill:var(--blue)"/><text x="231.5" y="71" text-anchor="start" font-size="12" font-weight="600">41.8 ms  (24 tok/s)</text><text x="120" y="105" text-anchor="end" font-size="12" font-weight="600">70B, 8-bit</text><rect x="130" y="91" width="47.8" height="22" rx="2" style="fill:var(--blue)"/><text x="183.8" y="107" text-anchor="start" font-size="12" font-weight="600">20.9 ms  (48 tok/s)</text><text x="120" y="141" text-anchor="end" font-size="12" font-weight="600">70B, 4-bit</text><rect x="130" y="127" width="23.8" height="22" rx="2" style="fill:var(--green)"/><text x="159.8" y="143" text-anchor="start" font-size="12" font-weight="600">10.4 ms  (96 tok/s)</text><text x="120" y="177" text-anchor="end" font-size="12" font-weight="600">405B, 8-bit</text><rect x="130" y="163" width="276.3" height="22" rx="2" style="fill:var(--blue)"/><text x="412.3" y="179" text-anchor="start" font-size="12" font-weight="600">120.9 ms  (8 tok/s)</text>
<text x="130" y="210" text-anchor="start" font-size="12" font-weight="400" style="fill:var(--muted)">time to stream every weight once from memory (about 3.35 TB/s, one H100)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Generating one token for one user means reading the whole model. Bytes, not FLOPs, set the speed limit, which is why fewer bits per weight translate directly into speed. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l15_speculative_decoding.py">See the code</a></figcaption>
</figure>

Meanwhile, the arithmetic is tiny. A forward pass costs about $2N$ FLOPs, roughly 140 GFLOPs here, and an H100 can do several thousand times that every second in 16-bit. The ratio of arithmetic to memory traffic, called **arithmetic intensity**, is about 1 FLOP per byte, while the chip needs hundreds of FLOPs per byte to be busy. Decoding one sequence leaves most of the hardware waiting on memory.

That one fact explains nearly every inference optimization:

- **Batching**: serve many users at once. Each weight read from memory is reused for every sequence in the batch, so intensity rises with batch size. This is why API providers are much cheaper per token than running a model yourself.
- **Quantization**: fewer bits per weight means fewer bytes to move.
- **Speculative decoding**: get more than one token out of each pass over the weights.
- **KV-cache management**: as we saw in the post on linear attention, the cache can be larger than the weights, and it also has to be read every step. Systems like vLLM's PagedAttention manage it like virtual memory so it doesn't fragment.

## Speculative decoding: guess cheaply, verify in bulk

The idea, published almost simultaneously in 2023 by Yaniv Leviathan and colleagues at Google and by Charlie Chen and colleagues at DeepMind, is lovely. Since one big-model pass costs about the same whether it processes one token or several (it's memory-bound), let a small, fast **draft** model guess the next $\gamma$ tokens, then run the big model once over all of them in parallel to check.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="Speculative decoding step: a small draft model proposes four tokens, the big model checks all four in one parallel pass, accepts the first three, rejects the fourth and replaces it with a token sampled from the residual distribution" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="15" y="20" width="120" height="40" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="75" y="37" text-anchor="middle" font-size="14" font-weight="600">draft model</text><text x="75" y="55" text-anchor="middle" font-size="12" font-weight="400">fast, small</text>
<line x1="135" y1="40" x2="165" y2="40" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="165" y="20" width="62" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="196" y="45" text-anchor="middle" font-size="13" font-weight="600">the</text><rect x="235" y="20" width="62" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="266" y="45" text-anchor="middle" font-size="13" font-weight="600">cat</text><rect x="305" y="20" width="62" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="336" y="45" text-anchor="middle" font-size="13" font-weight="600">sat</text><rect x="375" y="20" width="62" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="406" y="45" text-anchor="middle" font-size="13" font-weight="600">in</text>
<line x1="330" y1="60" x2="330" y2="95" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="180" y="95" width="300" height="40" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="330" y="120" text-anchor="middle" font-size="14" font-weight="600">big model checks all 4 in one pass</text>
<rect x="165" y="160" width="62" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="196" y="185" text-anchor="middle" font-size="12" font-weight="600">the ok</text><rect x="235" y="160" width="62" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="266" y="185" text-anchor="middle" font-size="12" font-weight="600">cat ok</text><rect x="305" y="160" width="62" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="336" y="185" text-anchor="middle" font-size="12" font-weight="600">sat ok</text>
<rect x="375" y="160" width="62" height="40" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="406" y="185" text-anchor="middle" font-size="12" font-weight="600">in: no</text>
<line x1="437" y1="180" x2="470" y2="180" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/>
<rect x="470" y="160" width="110" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="525" y="177" text-anchor="middle" font-size="14" font-weight="600">on</text><text x="525" y="195" text-anchor="middle" font-size="12" font-weight="400">resampled</text>
<line x1="330" y1="135" x2="330" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Accept with probability min(1, p/q); on rejection, sample from what the draft model under-weighted. Four tokens for roughly the price of one big-model pass.</figcaption>
</figure>

The checking rule is what makes it beautiful. Let $q$ be the draft model's distribution for a position and $p$ the big model's. For a drafted token $x$:

- accept it with probability $\min\!\big(1, \frac{p(x)}{q(x)}\big)$;
- if rejected, sample a replacement from the normalized residual $\frac{\max(0,\, p - q)}{\sum \max(0,\, p - q)}$ and stop.

This is a form of rejection sampling, and the theorem is that the output is distributed **exactly** according to $p$. Not approximately: exactly. You get the big model's outputs, token for token in distribution, just faster. My code checks it with 200,000 draws: the speculative sampler's frequencies match $p$ to three decimals.

The acceptance probability per token works out to

$$\alpha = \sum_x \min\big(p(x), q(x)\big) = 1 - \mathrm{TV}(p, q)$$

one minus the total variation distance between the two models. In my example, the draft and target distributions overlap by 0.83, and the measured acceptance rate was 0.831. If acceptances are roughly independent, the expected number of tokens produced per big-model pass with draft length $\gamma$ is

$$\mathbb{E}[\text{tokens}] = \frac{1 - \alpha^{\gamma+1}}{1 - \alpha}$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Speedup from speculative decoding against draft length, with a draft model costing 5 percent of the big model: at acceptance 0.6 the best is about 1.9 times at 4 draft tokens, at 0.8 about 3.1 times at 8, and at 0.9 about 4.7 times at 13" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="101.3" y1="210" x2="101.3" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="101.3" y="229" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="195.3" y1="210" x2="195.3" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="195.3" y="229" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="320.7" y1="210" x2="320.7" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="320.7" y="229" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="446" y1="210" x2="446" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="446" y="229" text-anchor="middle" font-size="11" font-weight="400">12</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">15</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">draft length (tokens proposed per big-model pass)</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="189.8" x2="70" y2="189.8" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="193.8" text-anchor="end" font-size="11" font-weight="400">1x</text>
<line x1="65" y1="149.4" x2="70" y2="149.4" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="153.4" text-anchor="end" font-size="11" font-weight="400">2x</text>
<line x1="65" y1="108.9" x2="70" y2="108.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="112.9" text-anchor="end" font-size="11" font-weight="400">3x</text>
<line x1="65" y1="68.5" x2="70" y2="68.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="72.5" text-anchor="end" font-size="11" font-weight="400">4x</text>
<line x1="65" y1="28.1" x2="70" y2="28.1" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="32.1" text-anchor="end" font-size="11" font-weight="400">5x</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">speedup</text>
<path d="M101.3 168.6L132.7 158.2L164 153.7L195.3 152.5L226.7 153.1L258 154.6L289.3 156.6L320.7 158.8L352 160.9L383.3 163.1L414.7 165.2L446 167.1L477.3 169L508.7 170.8L540 172.5" style="fill:none;stroke:var(--red);stroke-width:2.5"/><circle cx="195.3" cy="152.6" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="195.3" y="142.6" text-anchor="middle" font-size="12" font-weight="600">1.92x</text><path d="M101.3 160.9L132.7 140.5L164 126.4L195.3 117L226.7 110.9L258 107.3L289.3 105.6L320.7 105.2L352 105.8L383.3 107L414.7 108.8L446 110.8L477.3 113.1L508.7 115.5L540 118" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/><circle cx="320.7" cy="105.3" r="5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><text x="320.7" y="95.3" text-anchor="middle" font-size="12" font-weight="600">3.09x</text><path d="M101.3 157.1L132.7 130.6L164 109.3L195.3 92.3L226.7 78.7L258 68L289.3 59.7L320.7 53.3L352 48.6L383.3 45.3L414.7 43.1L446 41.8L477.3 41.3L508.7 41.4L540 42" style="fill:none;stroke:var(--green);stroke-width:2.5"/><circle cx="477.3" cy="41.4" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><text x="477.3" y="31.4" text-anchor="middle" font-size="12" font-weight="600">4.67x</text>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">acceptance 0.6</text><line x1="235" y1="268" x2="257" y2="268" style="stroke:var(--yellow);stroke-width:3"/><text x="263" y="272" text-anchor="start" font-size="12" font-weight="400">acceptance 0.8</text><line x1="395" y1="268" x2="417" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="423" y="272" text-anchor="start" font-size="12" font-weight="400">acceptance 0.9</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The better the draft model agrees with the big one, the longer it pays to draft. Same output distribution in every case. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l15_speculative_decoding.py">See the code</a></figcaption>
</figure>

With a draft model costing 5% of the big one, acceptance 0.8 gives a best speedup of about 3.1x at 8 drafted tokens; acceptance 0.9 gives 4.7x at 13. The whole game is making the draft agree with the target as often as possible while staying cheap. Modern variants mostly don't use a separate small model: Medusa adds extra prediction heads to the big model, EAGLE (whose third version came out early last year) trains a light head on the big model's own hidden features, and DeepSeek-V3 trained with a multi-token prediction objective that doubles as a built-in drafter.

I find it wonderful that a purely statistical trick, rejection sampling from the 1950s, gives a free 2-4x speedup with *zero* change in output quality.

## Quantization: fewer bits, same model (mostly)

If memory traffic is the bottleneck, store weights in fewer bits. Going from 16 to 8 bits halves the bytes and roughly halves the time per token; 4 bits halves it again (see the chart above). The question is how much accuracy you lose.

Uniform quantization with step size $\Delta$ adds rounding noise with variance about $\Delta^2 / 12$, and $\Delta$ is set by the largest weight in each group, divided by the number of levels. So everything depends on **outliers**. Tim Dettmers and colleagues found in 2022 that large models develop a few feature dimensions with huge magnitudes, and naive 8-bit quantization breaks on them. My toy makes the point: a weight matrix with 0.1% of weights 25 times larger than the rest.

- 8-bit with one scale for the whole matrix: 13.5% relative error, because the outliers set the scale and squash everyone else.
- 8-bit with one scale per 128 weights: 1.7%.
- 4-bit, one scale per matrix: 78%, useless.
- 4-bit, one scale per 128 weights: 21%, and the residual error comes almost entirely from the groups that contain an outlier.

Real methods are smarter about this. GPTQ (2023) quantizes weights one at a time and adjusts the rest to compensate, using second-order information. AWQ protects the weights attached to large activations. Hardware followed: newer GPUs support 8-bit and 4-bit floating-point formats with small-group scales (MXFP4, NVFP4). OpenAI's gpt-oss release last August shipped its mixture-of-experts weights in MXFP4, which is how a 120B-parameter model fits on a single 80 GB GPU. DeepSeek trained V3 with FP8 arithmetic from the start.

The upshot: 8-bit is essentially free for large models, 4-bit is usually fine with good methods, and below that you start paying in quality.

## Why this matters more every year

Put the series together and the direction is clear. Reasoning models think for thousands of tokens. Agents call models in loops. Test-time search samples many candidates. Every one of these multiplies inference cost. Training a frontier model is a one-off expense; inference is paid every second of every day. The tricks in this post (batching, quantization, speculative decoding, smarter caches, mixture-of-experts sparsity, diffusion-style parallel decoding) are what decide whether all that capability is affordable.

## Wrapping up the series

Fifteen posts ago I started with a power law. Here's what I'd keep from the whole run, if I had to compress it (appropriately) to a few lines:

- **Prediction is compression is understanding**: the training objective is a bit count, and every skill a model has is a way of saving bits.
- **Architecture is about what to remember and what to compute**: positions as rotations, experts for capacity, recurrent states for memory, each one a trade-off with a precise price.
- **Training is optimization against proxies**: preferences, reward models, verifiers. The closed forms are elegant, and Goodhart is always waiting.
- **Reasoning is search, and search needs a judge**: more thinking helps only as much as you can tell good thinking from bad.
- **Honesty is an incentive problem**: calibration, abstention and interpretability all depend on what we reward and what we measure.

Thanks for reading along. Next year I'll probably go back to probability for a while, though as you've seen, the two were never really apart.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l15_speculative_decoding.py"><code>l15_speculative_decoding.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Leviathan, Y., Kalman, M., and Matias, Y. (2023). Fast inference from transformers via speculative decoding. *ICML 2023*.
2. Chen, C., Borgeaud, S., Irving, G., et al. (2023). Accelerating large language model decoding with speculative sampling. *arXiv:2302.01318*.
3. Li, Y., Wei, F., Zhang, C., and Zhang, H. (2025). EAGLE-3: Scaling up inference acceleration of large language models via training-time test. *arXiv:2503.01840*.
4. Cai, T., Li, Y., Geng, Z., et al. (2024). Medusa: Simple LLM inference acceleration framework with multiple decoding heads. *ICML 2024*.
5. Dettmers, T., Lewis, M., Belkada, Y., and Zettlemoyer, L. (2022). LLM.int8(): 8-bit matrix multiplication for transformers at scale. *NeurIPS 2022*.
6. Frantar, E., Ashkboos, S., Hoefler, T., and Alistarh, D. (2023). GPTQ: Accurate post-training quantization for generative pre-trained transformers. *ICLR 2023*.
7. Kwon, W., Li, Z., Zhuang, S., et al. (2023). Efficient memory management for large language model serving with PagedAttention. *SOSP 2023*.
8. Pope, R., Douglas, S., Chowdhery, A., et al. (2023). Efficiently scaling transformer inference. *MLSys 2023*.
9. OpenAI (2025). gpt-oss-120b and gpt-oss-20b model card. August.
