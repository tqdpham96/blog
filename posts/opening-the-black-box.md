[category]: <> (LLMs)
[date]: <> (2026/06/17)
[title]: <> (Superposition, Sparse Autoencoders and Mechanistic Interpretability (Opening the black box))
[pandoc]: <> (--mathjax)

For most of my career, "the model is a black box" was simply true, and in banking we built entire governance processes around that fact: challenger models, sensitivity tests, monotonicity constraints, explanations bolted on from outside. Nobody expected to open a neural network and read what it was thinking.

That's changed more than most people realise. In the last three years, a field called **mechanistic interpretability** has gone from toy models to finding millions of meaningful "features" inside production LLMs, and from there to tracing step-by-step how a model gets from a question to an answer. It's still far from solved, and this past year included some sobering negative results. But the core ideas are beautiful, and the central one is geometric.

## The puzzle: neurons don't mean anything

The naive hope was that each neuron would represent one concept: a "cat neuron", a "Python code neuron". Sometimes that happens. Mostly it doesn't. Typical neurons in language models are **polysemantic**: one neuron fires for academic citations, Korean text, and HTTP headers. Looking at neurons one at a time is like trying to understand a choir by listening to one microphone that picks up five singers.

The explanation, worked out in Anthropic's "Toy Models of Superposition" paper (Nelson Elhage and colleagues, 2022), is that models represent **more features than they have dimensions**, by assigning each feature a *direction* in activation space, with directions that overlap a little. This is called **superposition**.

## Why there's room: high-dimensional geometry

How can you fit more than $d$ directions into $d$ dimensions without them interfering? You can't make them exactly orthogonal; there are only $d$ orthogonal directions. But you can make them *nearly* orthogonal, and in high dimensions "nearly orthogonal" is extremely cheap.

The Johnson-Lindenstrauss lemma and its relatives say you can fit roughly

$$n \sim \exp\!\big(c\, \varepsilon^2 d\big)$$

unit vectors in $d$ dimensions with every pair having $|\cos| < \varepsilon$. Exponentially many in $d$. I checked numerically with random directions in just 64 dimensions:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Cosine similarity among random directions in 64 dimensions: the typical overlap stays at 0.085 whether there are 64 or 4096 directions, and even the worst pair only rises from 0.48 to 0.60" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">64</text>
<line x1="226.7" y1="210" x2="226.7" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="226.7" y="229" text-anchor="middle" font-size="11" font-weight="400">256</text>
<line x1="383.3" y1="210" x2="383.3" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="383.3" y="229" text-anchor="middle" font-size="11" font-weight="400">1024</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">4096</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">number of random directions in 64 dimensions</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="150.6" x2="70" y2="150.6" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="154.6" text-anchor="end" font-size="11" font-weight="400">0.25</text>
<line x1="65" y1="91.3" x2="70" y2="91.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="95.3" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="65" y1="31.9" x2="70" y2="31.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="35.9" text-anchor="end" font-size="11" font-weight="400">0.75</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">|cos| between pairs</text>
<path d="M70 97.2L226.7 82.7L383.3 77L540 68.2" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M70 189.3L226.7 189.8L383.3 189.8L540 189.8" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="70" cy="97.2" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="70" cy="189.3" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="226.7" cy="82.7" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="226.7" cy="189.8" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="383.3" cy="77" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="383.3" cy="189.8" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="540" cy="68.2" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="540" cy="189.8" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">worst pair</text><line x1="245" y1="268" x2="267" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="273" y="272" text-anchor="start" font-size="12" font-weight="400">typical pair (median)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">In high dimensions, almost every pair of random directions is nearly orthogonal. That is the room superposition lives in: far more almost-independent directions than dimensions. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l13_superposition_sae.py">See the code</a></figcaption>
</figure>

With 4,096 random directions in 64 dimensions, 64 times more directions than dimensions, the typical pair still has $|\cos| \approx 0.085$. Even the single worst pair out of eight million pairs only reaches 0.6. Real models have residual streams of thousands of dimensions, so the room is astronomically larger.

The price of superposition is **interference**: when feature A is active, it leaks a little onto feature B's direction. That's tolerable only if features are **sparse**, meaning most are inactive most of the time. "Golden Gate Bridge" and "HTTP header" rarely appear in the same sentence, so they can share space. Elhage's toy models showed this as a phase transition: with dense features, a model keeps only as many as it has dimensions; as features get sparser, it suddenly starts packing in many more.

## Sparse autoencoders: un-mixing the choir

If features are sparse directions in superposition, then finding them is a classic signal-processing problem: **sparse dictionary learning**. Find a set of directions (a dictionary) such that every activation vector can be written as a combination of only a few of them.

The tool of choice is the **sparse autoencoder** (SAE). Take activations $x$ from some layer of the model, and learn

$$f = \mathrm{ReLU}(W_e x + b_e), \qquad \hat{x} = W_d f + b_d$$

$$\mathcal{L} = \|x - \hat{x}\|_2^2 + \lambda \|f\|_1$$

where $f$ is much wider than $x$ (thousands to millions of latents) and the $L_1$ penalty pushes most entries of $f$ to zero. Each column of $W_d$ is a candidate feature direction.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="Sparse autoencoder: a model activation of dimension d is encoded into a much wider vector of latents of which only a few are non-zero, then decoded back to reconstruct the activation; each active latent is a candidate interpretable feature" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="75" width="100" height="70" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="70" y="107" text-anchor="middle" font-size="14" font-weight="600">activation</text><text x="70" y="125" text-anchor="middle" font-size="12" font-weight="400">d numbers</text>
<line x1="120" y1="110" x2="160" y2="110" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="170" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="190" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="210" y="60" width="14" height="100" rx="2" style="fill:var(--green)"/><rect x="230" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="250" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="270" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="290" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="310" y="60" width="14" height="100" rx="2" style="fill:var(--green)"/><rect x="330" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="350" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="370" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="390" y="60" width="14" height="100" rx="2" style="fill:var(--green)"/><rect x="410" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/><rect x="430" y="60" width="14" height="100" rx="2" style="fill:var(--muted)" opacity="0.35"/>
<text x="310" y="50" text-anchor="middle" font-size="12" font-weight="600">wide, sparse code f = ReLU(We x + b)</text>
<text x="310" y="180" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">thousands to millions of latents, a handful active</text>
<line x1="460" y1="110" x2="500" y2="110" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="500" y="75" width="90" height="70" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="545" y="107" text-anchor="middle" font-size="14" font-weight="600">x-hat</text><text x="545" y="125" text-anchor="middle" font-size="12" font-weight="400">Wd f</text>
<text x="300" y="210" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">loss = reconstruction error + lambda x (sum of |f|)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Dictionary learning on a model's activations. The hope is that each latent lines up with one human-meaningful feature.</figcaption>
</figure>

To see whether this actually recovers the right features, I made data where I know the ground truth: 128 feature directions squeezed into 32 dimensions, each feature active 3% of the time. Then I trained a 256-latent SAE with different penalties and counted how many true features it found (a decoder column with cosine above 0.9 to a true feature).

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Sparse autoencoder results as the sparsity penalty grows from 0.01 to 1: the share of true features recovered goes from 0 to 3 percent to 86 percent to 100 percent, reconstruction R squared falls from 1.0 to 0.61, and the number of active latents per input falls from about 85 to 6" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0.01</text>
<line x1="182.1" y1="210" x2="182.1" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="182.1" y="229" text-anchor="middle" font-size="11" font-weight="400">0.03</text>
<line x1="305" y1="210" x2="305" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="305" y="229" text-anchor="middle" font-size="11" font-weight="400">0.1</text>
<line x1="417.1" y1="210" x2="417.1" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="417.1" y="229" text-anchor="middle" font-size="11" font-weight="400">0.3</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">1</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">L1 sparsity penalty (log scale)</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="119.5" x2="70" y2="119.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="123.5" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="65" y1="29" x2="70" y2="29" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="33" text-anchor="end" font-size="11" font-weight="400">1</text>
<path d="M70 210L182.1 210L305 204.6L417.1 54.4L540 29" style="fill:none;stroke:var(--green);stroke-width:2.5"/><circle cx="70" cy="210" r="3.6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="182.1" cy="210" r="3.6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="305" cy="204.6" r="3.6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="417.1" cy="54.4" r="3.6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="540" cy="29" r="3.6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<path d="M70 29L182.1 29.8L305 34.5L417.1 52.6L540 100.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><circle cx="70" cy="29" r="3.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="182.1" cy="29.8" r="3.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="305" cy="34.5" r="3.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="417.1" cy="52.6" r="3.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="540" cy="100.5" r="3.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<path d="M70 80.5L182.1 38.3L305 73.1L417.1 157.5L540 198.1" style="fill:none;stroke:var(--red);stroke-width:2.5" stroke-dasharray="5 4"/><circle cx="70" cy="80.5" r="3.6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="182.1" cy="38.3" r="3.6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="305" cy="73.1" r="3.6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="417.1" cy="157.5" r="3.6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="540" cy="198.1" r="3.6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<text x="76" y="72.5" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">64</text><text x="188.1" y="30.3" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">85</text><text x="311" y="65.1" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">68</text><text x="423.1" y="149.5" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">26</text><text x="534" y="190.1" text-anchor="end" font-size="11" font-weight="600" style="fill:var(--red)">6</text>
<line x1="60" y1="268" x2="82" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="88" y="272" text-anchor="start" font-size="12" font-weight="400">true features recovered</text><line x1="235" y1="268" x2="257" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="263" y="272" text-anchor="start" font-size="12" font-weight="400">reconstruction R2</text><line x1="410" y1="268" x2="432" y2="268" style="stroke:var(--red);stroke-width:3" stroke-dasharray="5 4"/><text x="438" y="272" text-anchor="start" font-size="12" font-weight="400">active latents / 90</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">128 known features hidden in 32 dimensions, a 256-latent autoencoder. Too little sparsity and it reconstructs perfectly with uninterpretable latents. Enough sparsity and it finds every real feature, but reconstruction suffers. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l13_superposition_sae.py">See the code</a></figcaption>
</figure>

The sparsity penalty is everything. At $\lambda = 0.01$ the autoencoder reconstructs perfectly ($R^2 = 1.0$) using about 64 active latents per input, and recovers *zero* true features. It has just learned some arbitrary basis. At $\lambda = 0.3$ it finds 86% of the features; at $\lambda = 1$, all 128 of them, with about 6 latents active per input (the true average is 3.8). But reconstruction quality falls to $R^2 = 0.61$, because the $L_1$ penalty shrinks the magnitudes of the features it does use. **Interpretability and fidelity pull in opposite directions**, and that tension is the practical story of SAEs.

## What they found in real models

The results at scale were striking. Anthropic's "Towards Monosemanticity" (2023) found clean features in a small model. In May 2024, "Scaling Monosemanticity" trained SAEs with up to 34 million latents on Claude 3 Sonnet and found features for remarkably abstract things: code with security vulnerabilities, sycophantic praise, inner conflict, and famously the Golden Gate Bridge. Clamping that feature high produced "Golden Gate Claude", a model that steered every conversation towards the bridge and, asked about itself, said it *was* the bridge. That's a causal demonstration: the direction doesn't just correlate with the concept, it controls behaviour.

OpenAI trained SAEs with 16 million latents on GPT-4 the same year and introduced TopK SAEs, which keep exactly the $k$ largest latents instead of using an $L_1$ penalty, sidestepping the shrinkage problem I saw in my toy. Google DeepMind released Gemma Scope, hundreds of open SAEs for their Gemma 2 models, so anyone could explore.

Then, in March last year, Anthropic went from features to **circuits**. Their "circuit tracing" work replaced the model's MLPs with interpretable "transcoders" and built **attribution graphs** showing how features connect from input to output. Their companion paper, "On the Biology of a Large Language Model", traced things like two-hop reasoning (to answer "the capital of the state containing Dallas", an internal "Texas" feature lights up before "Austin") and, my favourite, *planning*: when writing a rhyming couplet, the model picks the rhyme word for the end of the second line *before* it starts writing that line. They later open-sourced the tools.

## The sobering part

It isn't all progress. Also last March, Google DeepMind's interpretability team published a candid post reporting that SAE features underperformed simple baselines (like linear probes) on a practical downstream task, detecting harmful intent, and said they were deprioritizing fundamental SAE research. Other known problems: **feature splitting** (a bigger SAE splits "dog" into "dog in a news story", "dog as a pet", and so on, so there's no unique set of features), dead latents that never fire, and the reconstruction gap. When you splice an SAE's reconstruction back into the model, performance drops noticeably, meaning the SAE is missing something the model uses.

So a fair summary as of mid-2026: SAEs and attribution graphs are genuinely good microscopes, they have produced real scientific discoveries about how models work, and they are not yet reliable enough to be the safety tool people hoped for, for example to certify that a model has no hidden harmful goal. The field is moving towards combining them with simpler tools and with targeted experiments rather than treating any single method as the answer.

## What I take from this

**High dimensions are roomier than intuition says.** Exponentially many nearly orthogonal directions is the single fact that makes superposition possible, and it's also why simple linear methods work surprisingly well on neural representations.

**Sparsity is the key assumption.** Superposition works because features are rarely active together, and SAEs work only if you enforce sparsity. The knob that makes the dictionary interpretable also makes it lossy.

**Interpretability is becoming a science, not a slogan.** In banking we explain models with tools that probe from the outside. These methods look inside, and when they work, the explanations are causal rather than correlational. I'd love to see this kind of thinking in model risk management one day.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l13_superposition_sae.py"><code>l13_superposition_sae.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Elhage, N., Hume, T., Olsson, C., et al. (2022). Toy models of superposition. *Transformer Circuits Thread*.
2. Bricken, T., Templeton, A., Batson, J., et al. (2023). Towards monosemanticity: Decomposing language models with dictionary learning. *Transformer Circuits Thread*.
3. Templeton, A., Conerly, T., Marcus, J., et al. (2024). Scaling monosemanticity: Extracting interpretable features from Claude 3 Sonnet. *Transformer Circuits Thread*.
4. Gao, L., Dupré la Tour, T., Tillman, H., et al. (2024). Scaling and evaluating sparse autoencoders. *arXiv:2406.04093*.
5. Lieberum, T., Rajamanoharan, S., Conmy, A., et al. (2024). Gemma Scope: Open sparse autoencoders everywhere all at once on Gemma 2. *arXiv:2408.05147*.
6. Lindsey, J., Gurnee, W., Ameisen, E., et al. (2025). On the biology of a large language model. *Transformer Circuits Thread*, March.
7. Smith, L., Rajamanoharan, S., Conmy, A., et al. (2025). Negative results for SAEs on downstream tasks and deprioritising SAE research. *Google DeepMind Mechanistic Interpretability Team*, March.
8. Dasgupta, S., and Gupta, A. (2003). An elementary proof of a theorem of Johnson and Lindenstrauss. *Random Structures and Algorithms*, 22(1), 60-65.
