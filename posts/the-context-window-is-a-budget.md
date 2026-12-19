[category]: <> (Agents)
[date]: <> (2026/02/03)
[title]: <> (Context Engineering, Attention Dilution and the KV Cache (The context window is a budget))
[pandoc]: <> (--mathjax)

Last post ended with a claim: an agent is a policy over histories, and the history is whatever sits in its context window. If that's true, then the most important engineering decision in an agent isn't the model or the framework. It's *what you put in the context, and what you leave out*.

For a couple of years we called this "prompt engineering", which made it sound like the art of wording a request nicely. Last June Andrej Karpathy argued for a better name, **context engineering**: the delicate art and science of filling the context window with just the right information for the next step. Anthropic's engineering team wrote a long post on it in September. I like the new name because it shifts the focus from *wording* to *selection*. An agent on step 40 has a system prompt, twenty tool definitions, a few retrieved documents, notes it wrote to itself, and thirty-nine rounds of tool calls and results. The wording of the system prompt matters a lot less than which of those thousands of tokens should still be there.

This post is about why that selection matters, with three bits of math: how attention gets diluted, why an agent's token bill grows quadratically, and what the KV cache has to do with any of it.

## What's in the window

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 215" role="img" aria-label="A context window drawn as a bar: system prompt, tool definitions, memory and notes, retrieved documents, the growing conversation and tool results, and the current step" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="60" width="60" height="46" rx="4" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<text x="50" y="46" text-anchor="middle" font-size="11" font-weight="600">system prompt</text>
<rect x="80" y="60" width="95" height="46" rx="4" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<text x="127.5" y="126" text-anchor="middle" font-size="11" font-weight="600">tool definitions</text>
<rect x="175" y="60" width="55" height="46" rx="4" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<text x="202.5" y="46" text-anchor="middle" font-size="11" font-weight="600">memory, notes</text>
<rect x="230" y="60" width="85" height="46" rx="4" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<text x="272.5" y="126" text-anchor="middle" font-size="11" font-weight="600">retrieved docs</text>
<rect x="315" y="60" width="175" height="46" rx="4" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/>
<text x="402.5" y="46" text-anchor="middle" font-size="11" font-weight="600">conversation and tool results</text>
<rect x="490" y="60" width="50" height="46" rx="4" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<text x="515" y="126" text-anchor="middle" font-size="11" font-weight="600">now</text>
<line x1="20" y1="140" x2="580" y2="140" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="20" y="170" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--green)">stable, cacheable prefix</text>
<line x1="160" y1="166" x2="270" y2="166" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<text x="580" y="170" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--red)">grows every step</text>
<line x1="470" y1="166" x2="340" y2="166" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:1.5"/>
<text x="300" y="200" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">every token here competes for attention and is paid for on every call</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">What actually sits in an agent's context. The left part rarely changes; the right part grows with every tool call.</figcaption>
</figure>

A modern agent context has roughly this shape. The left side (instructions, tool definitions) is written once and rarely changes. The right side grows with every step: each tool call adds the call itself and its result, and results can be huge. A single web page is easily 10,000 tokens; a `git diff` or a log file can be much more.

Context windows got big: hundreds of thousands of tokens is normal now, a million is available. So why not just put everything in? Two reasons: the model gets worse, and you pay for it every step.

## Problem 1: more tokens, less attention per token

Recall how attention works (I covered it in the LLM series). For a query vector $q$ and keys $k_1, \dots, k_n$, the weights are a softmax:

$$w_i = \frac{\exp(s_i)}{\sum_{j=1}^{n} \exp(s_j)}, \qquad s_i = \frac{q \cdot k_i}{\sqrt{d}}.$$

The weights sum to 1. That's the whole problem in one line: **attention is a fixed budget shared by every token in the context.** Adding a token can only take weight away from the others.

Let's make a toy model. One token is relevant, with score $s^\ast$. The other $n-1$ tokens are distractors with scores drawn from $\mathcal{N}(0, \sigma^2)$. Call $\Delta = s^\ast$ the **margin**: how much more the relevant token "matches" the query than a typical distractor. The weight on the relevant token is

$$w^\ast = \frac{e^{\Delta}}{e^{\Delta} + \sum_{j=1}^{n-1} e^{s_j}}.$$

For large $n$, the sum of distractor exponentials is close to its mean. The mean of $e^{s}$ for $s \sim \mathcal{N}(0,\sigma^2)$ is $e^{\sigma^2/2}$ (that's the moment generating function of the normal, evaluated at 1). So

$$w^\ast \approx \frac{1}{1 + (n-1)\, e^{\sigma^2/2 - \Delta}}.$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Attention weight on one relevant token falls as the number of distractor tokens grows. With a score margin of 8 it is about 0.95 at 100 tokens, 0.15 at ten thousand and 0.002 at a million" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="176" y1="215" x2="176" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="176" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="272" y1="215" x2="272" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="272" y="234" text-anchor="middle" font-size="11" font-weight="400">1k</text>
<line x1="368" y1="215" x2="368" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="368" y="234" text-anchor="middle" font-size="11" font-weight="400">10k</text>
<line x1="464" y1="215" x2="464" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="464" y="234" text-anchor="middle" font-size="11" font-weight="400">100k</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">1M</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0.00</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">0.25</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">0.50</text>
<line x1="80" y1="68.8" x2="560" y2="68.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.8" x2="80" y2="68.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.8" text-anchor="end" font-size="11" font-weight="400">0.75</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">1.00</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">tokens in the context (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">attention on the relevant token</text>
<path d="M80 37.7 L86.1 40.5 L92.2 43.6 L98.2 47 L104.3 50.8 L110.4 55 L116.5 59.6 L122.5 64.7 L128.6 70.1 L134.7 75.8 L140.8 82 L146.8 88.4 L152.9 95.2 L159 102.1 L165.1 109.2 L171.1 116.4 L177.2 123.6 L183.3 130.7 L189.4 137.6 L195.4 144.3 L201.5 150.8 L207.6 156.9 L213.7 162.7 L219.7 168.1 L225.8 173.1 L231.9 177.7 L238 182 L244.1 185.8 L250.1 189.2 L256.2 192.3 L262.3 195.1 L268.4 197.5 L274.4 199.7 L280.5 201.7 L286.6 203.4 L292.7 204.9 L298.7 206.2 L304.8 207.3 L310.9 208.3 L317 209.2 L323 210 L329.1 210.6 L335.2 211.2 L341.3 211.7 L347.3 212.2 L353.4 212.5 L359.5 212.9 L365.6 213.2 L371.6 213.4 L377.7 213.6 L383.8 213.8 L389.9 214 L395.9 214.1 L402 214.2 L408.1 214.3 L414.2 214.4 L420.3 214.5 L426.3 214.6 L432.4 214.6 L438.5 214.7 L444.6 214.7 L450.6 214.8 L456.7 214.8 L462.8 214.8 L468.9 214.8 L474.9 214.9 L481 214.9 L487.1 214.9 L493.2 214.9 L499.2 214.9 L505.3 214.9 L511.4 214.9 L517.5 215 L523.5 215 L529.6 215 L535.7 215 L541.8 215 L547.8 215 L553.9 215 L560 215" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<text x="182.1" y="113.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">margin 5</text>
<path d="M80 21 L86.1 21.1 L92.2 21.3 L98.2 21.5 L104.3 21.8 L110.4 22.1 L116.5 22.4 L122.5 22.8 L128.6 23.3 L134.7 23.8 L140.8 24.4 L146.8 25.1 L152.9 25.9 L159 26.8 L165.1 27.9 L171.1 29 L177.2 30.4 L183.3 32 L189.4 33.7 L195.4 35.7 L201.5 38 L207.6 40.5 L213.7 43.3 L219.7 46.5 L225.8 50 L231.9 54 L238 58.2 L244.1 62.9 L250.1 68 L256.2 73.5 L262.3 79.3 L268.4 85.5 L274.4 92 L280.5 98.8 L286.6 105.7 L292.7 112.8 L298.7 119.9 L304.8 126.9 L310.9 133.9 L317 140.7 L323 147.3 L329.1 153.6 L335.2 159.6 L341.3 165.2 L347.3 170.4 L353.4 175.2 L359.5 179.6 L365.6 183.6 L371.6 187.3 L377.7 190.6 L383.8 193.5 L389.9 196.2 L395.9 198.5 L402 200.6 L408.1 202.4 L414.2 204 L420.3 205.4 L426.3 206.7 L432.4 207.8 L438.5 208.7 L444.6 209.5 L450.6 210.3 L456.7 210.9 L462.8 211.4 L468.9 211.9 L474.9 212.3 L481 212.7 L487.1 213 L493.2 213.3 L499.2 213.5 L505.3 213.7 L511.4 213.9 L517.5 214 L523.5 214.2 L529.6 214.3 L535.7 214.4 L541.8 214.5 L547.8 214.5 L553.9 214.6 L560 214.6" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<text x="306.7" y="113.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--yellow)">margin 8</text>
<path d="M80 20 L86.1 20.1 L92.2 20.1 L98.2 20.1 L104.3 20.1 L110.4 20.1 L116.5 20.1 L122.5 20.1 L128.6 20.2 L134.7 20.2 L140.8 20.2 L146.8 20.3 L152.9 20.3 L159 20.4 L165.1 20.4 L171.1 20.5 L177.2 20.5 L183.3 20.6 L189.4 20.7 L195.4 20.8 L201.5 21 L207.6 21.1 L213.7 21.3 L219.7 21.5 L225.8 21.8 L231.9 22 L238 22.3 L244.1 22.7 L250.1 23.1 L256.2 23.6 L262.3 24.2 L268.4 24.8 L274.4 25.5 L280.5 26.4 L286.6 27.3 L292.7 28.4 L298.7 29.7 L304.8 31.1 L310.9 32.7 L317 34.6 L323 36.7 L329.1 39.1 L335.2 41.7 L341.3 44.7 L347.3 48 L353.4 51.7 L359.5 55.8 L365.6 60.2 L371.6 65.1 L377.7 70.3 L383.8 75.9 L389.9 81.9 L395.9 88.2 L402 94.8 L408.1 101.7 L414.2 108.6 L420.3 115.7 L426.3 122.8 L432.4 129.9 L438.5 136.8 L444.6 143.5 L450.6 150 L456.7 156.1 L462.8 161.9 L468.9 167.4 L474.9 172.4 L481 177.1 L487.1 181.3 L493.2 185.2 L499.2 188.7 L505.3 191.8 L511.4 194.6 L517.5 197.2 L523.5 199.4 L529.6 201.4 L535.7 203.1 L541.8 204.6 L547.8 206 L553.9 207.1 L560 208.2" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="431.8" y="113.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">margin 11</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">One relevant token against n random distractors in a single softmax. The margin is how much higher its score is than a typical distractor's.</figcaption>
</figure>

With a healthy margin of 8, the relevant token gets 95% of the attention among 100 tokens, 15% among ten thousand, and 0.2% among a million. The relevant information is still *there*. It just gets drowned. To keep the same weight as $n$ grows tenfold, you need the margin to grow by $\ln 10 \approx 2.3$. Margins come from how well the query matches the key, and they don't grow on their own.

Real transformers are much cleverer than one softmax: many heads, many layers, and training that sharpens attention for retrieval. That's why needle-in-a-haystack tests look great: finding one unusual sentence is easy when it's very different from its surroundings (a huge margin). But the empirical findings line up with the toy model whenever the margin is small:

- **Lost in the middle** (Liu et al., 2023): with the relevant document placed among 20 others, accuracy was highest when it was first or last and dropped noticeably in the middle.
- **Context rot** (Chroma, July 2025): across 18 models, performance fell as input length grew even on simple tasks, and fell faster when the distractors were *similar* to the needle. Similar distractors are exactly the case of a small margin $\Delta$.

For an agent, small margins are the norm. Step 35's tool output looks a lot like step 12's. The instruction that matters ("never touch the production database") was written 80,000 tokens ago and looks like every other sentence in the system prompt.

## Problem 2: the bill is quadratic

An LLM API is stateless: every call sends the whole context. If an agent starts with a prefix of $c_0$ tokens and appends $\delta$ tokens per step, then at step $t$ it sends $c_0 + (t-1)\delta$ tokens, and over $T$ steps the total is

$$\sum_{t=1}^{T} \big(c_0 + (t-1)\delta\big) = T c_0 + \delta \frac{T(T-1)}{2}.$$

The second term is quadratic in $T$. With an 8k prefix, 2.5k tokens per step and 120 steps, that's 18.8 million input tokens for one task, almost all of it re-reading things the model has already read.

There's a matching quadratic inside the model too: self-attention over $n$ tokens costs $O(n^2)$ compute for the prefill, and it has to store a **KV cache**, the keys and values of every past token for every layer:

$$\text{KV bytes} = 2 \times L \times H_{kv} \times d_{\text{head}} \times n \times \text{bytes per number}.$$

For a 70B-class model with 80 layers, 8 key-value heads of dimension 128, in 16-bit, that's about 0.33 MB *per token*, so a 100k-token context needs 33 GB of GPU memory just for the cache. Long contexts are expensive for the provider, and they pass the cost on.

## The fix that changes the economics: prompt caching

Since consecutive calls share a long prefix, providers let you reuse the KV cache across calls. If the first 100k tokens are identical to the previous call, they don't need to be recomputed. You pay much less for "cache reads" (on Anthropic's API, a tenth of the normal input price) and slightly more to write new tokens into the cache.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Cumulative cost of 120 agent steps: about 56 dollars without caching, 6.7 with prompt caching and 4.0 with caching plus compaction at 100 thousand tokens" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="215" x2="200" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="234" text-anchor="middle" font-size="11" font-weight="400">30</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">60</text>
<line x1="440" y1="215" x2="440" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="234" text-anchor="middle" font-size="11" font-weight="400">90</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">120</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0 usd</text>
<line x1="80" y1="150" x2="560" y2="150" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="150" x2="80" y2="150" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="154" text-anchor="end" font-size="11" font-weight="400">20 usd</text>
<line x1="80" y1="85" x2="560" y2="85" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="85" x2="80" y2="85" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="89" text-anchor="end" font-size="11" font-weight="400">40 usd</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">60 usd</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">agent step</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">cumulative input cost</text>
<path d="M84 214.9 L88 214.8 L92 214.7 L96 214.5 L100 214.4 L104 214.2 L108 213.9 L112 213.7 L116 213.4 L120 213.1 L124 212.8 L128 212.5 L132 212.1 L136 211.7 L140 211.3 L144 210.8 L148 210.4 L152 209.9 L156 209.3 L160 208.8 L164 208.2 L168 207.7 L172 207 L176 206.4 L180 205.7 L184 205.1 L188 204.3 L192 203.6 L196 202.8 L200 202.1 L204 201.2 L208 200.4 L212 199.6 L216 198.7 L220 197.8 L224 196.8 L228 195.9 L232 194.9 L236 193.9 L240 192.9 L244 191.8 L248 190.7 L252 189.6 L256 188.5 L260 187.4 L264 186.2 L268 185 L272 183.8 L276 182.5 L280 181.2 L284 179.9 L288 178.6 L292 177.3 L296 175.9 L300 174.5 L304 173.1 L308 171.7 L312 170.2 L316 168.7 L320 167.2 L324 165.6 L328 164.1 L332 162.5 L336 160.9 L340 159.2 L344 157.6 L348 155.9 L352 154.2 L356 152.4 L360 150.7 L364 148.9 L368 147.1 L372 145.2 L376 143.4 L380 141.5 L384 139.6 L388 137.7 L392 135.7 L396 133.7 L400 131.7 L404 129.7 L408 127.7 L412 125.6 L416 123.5 L420 121.4 L424 119.2 L428 117 L432 114.8 L436 112.6 L440 110.4 L444 108.1 L448 105.8 L452 103.5 L456 101.1 L460 98.8 L464 96.4 L468 93.9 L472 91.5 L476 89 L480 86.5 L484 84 L488 81.5 L492 78.9 L496 76.3 L500 73.7 L504 71.1 L508 68.4 L512 65.7 L516 63 L520 60.3 L524 57.5 L528 54.7 L532 51.9 L536 49.1 L540 46.3 L544 43.4 L548 40.5 L552 37.5 L556 34.6 L560 31.6" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M84 215 L88 214.9 L92 214.9 L96 214.8 L100 214.8 L104 214.7 L108 214.7 L112 214.6 L116 214.6 L120 214.5 L124 214.5 L128 214.4 L132 214.3 L136 214.3 L140 214.2 L144 214.1 L148 214.1 L152 214 L156 213.9 L160 213.8 L164 213.7 L168 213.6 L172 213.6 L176 213.5 L180 213.4 L184 213.3 L188 213.2 L192 213.1 L196 213 L200 212.9 L204 212.8 L208 212.6 L212 212.5 L216 212.4 L220 212.3 L224 212.2 L228 212.1 L232 211.9 L236 211.8 L240 211.7 L244 211.5 L248 211.4 L252 211.3 L256 211.1 L260 211 L264 210.8 L268 210.7 L272 210.5 L276 210.4 L280 210.2 L284 210.1 L288 209.9 L292 209.7 L296 209.6 L300 209.4 L304 209.2 L308 209.1 L312 208.9 L316 208.7 L320 208.5 L324 208.4 L328 208.2 L332 208 L336 207.8 L340 207.6 L344 207.4 L348 207.2 L352 207 L356 206.8 L360 206.6 L364 206.4 L368 206.2 L372 206 L376 205.8 L380 205.5 L384 205.3 L388 205.1 L392 204.9 L396 204.7 L400 204.4 L404 204.2 L408 204 L412 203.7 L416 203.5 L420 203.3 L424 203 L428 202.8 L432 202.5 L436 202.3 L440 202 L444 201.8 L448 201.5 L452 201.2 L456 201 L460 200.7 L464 200.4 L468 200.2 L472 199.9 L476 199.6 L480 199.4 L484 199.1 L488 198.8 L492 198.5 L496 198.2 L500 197.9 L504 197.6 L508 197.3 L512 197 L516 196.7 L520 196.4 L524 196.1 L528 195.8 L532 195.5 L536 195.2 L540 194.9 L544 194.6 L548 194.3 L552 193.9 L556 193.6 L560 193.3" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M84 215 L88 214.9 L92 214.9 L96 214.8 L100 214.8 L104 214.7 L108 214.7 L112 214.6 L116 214.6 L120 214.5 L124 214.5 L128 214.4 L132 214.3 L136 214.3 L140 214.2 L144 214.1 L148 214.1 L152 214 L156 213.9 L160 213.8 L164 213.7 L168 213.6 L172 213.6 L176 213.5 L180 213.4 L184 213.3 L188 213.2 L192 213.1 L196 213 L200 212.9 L204 212.8 L208 212.6 L212 212.5 L216 212.4 L220 212.3 L224 212.2 L228 212.1 L232 210.9 L236 210.8 L240 210.8 L244 210.7 L248 210.7 L252 210.6 L256 210.6 L260 210.5 L264 210.4 L268 210.4 L272 210.3 L276 210.2 L280 210.2 L284 210.1 L288 210 L292 209.9 L296 209.9 L300 209.8 L304 209.7 L308 209.6 L312 209.5 L316 209.4 L320 209.3 L324 209.2 L328 209.1 L332 209 L336 208.9 L340 208.8 L344 208.7 L348 208.6 L352 208.5 L356 208.4 L360 208.2 L364 208.1 L368 208 L372 206.8 L376 206.7 L380 206.7 L384 206.6 L388 206.6 L392 206.5 L396 206.5 L400 206.4 L404 206.4 L408 206.3 L412 206.2 L416 206.2 L420 206.1 L424 206 L428 205.9 L432 205.9 L436 205.8 L440 205.7 L444 205.6 L448 205.5 L452 205.4 L456 205.4 L460 205.3 L464 205.2 L468 205.1 L472 205 L476 204.9 L480 204.7 L484 204.6 L488 204.5 L492 204.4 L496 204.3 L500 204.2 L504 204 L508 203.9 L512 202.7 L516 202.7 L520 202.6 L524 202.6 L528 202.5 L532 202.5 L536 202.4 L540 202.4 L544 202.3 L548 202.2 L552 202.2 L556 202.1 L560 202" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="300" y="78.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">no caching: 56 usd</text>
<text x="552" y="185.2" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">cache: 6.7</text>
<text x="552" y="216" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--green)">+ compaction: 4.0</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A toy bill: 8k-token prefix, 2.5k new tokens per step, 3 usd per million input tokens, cached reads at a tenth of that. Without caching the cost grows like the square of the number of steps.</figcaption>
</figure>

In the toy bill above, caching cuts the cost from 56 to 6.7 dollars, and the latency drops in proportion. The Manus team wrote last July that the **KV-cache hit rate** is the single most important metric for a production agent, and I think they're right. It leads to some rules that sound petty but aren't:

- **Keep the prefix byte-for-byte stable.** A timestamp at the top of the system prompt ("Current time: 14:03:27") invalidates the cache on every call.
- **Append, don't edit.** Rewriting an earlier observation breaks the cache from that point on.
- **Don't add and remove tools mid-run.** Tool definitions usually sit near the top. Manus masks unavailable tools at decoding time instead of deleting them from the prompt.
- **Serialise deterministically.** A JSON object whose keys come out in random order is a different string each time.

## Four things you can do with context

Lance Martin at LangChain grouped context engineering techniques into four buckets, and I find the grouping useful.

**Write** (save it outside the window). The agent keeps a scratchpad file, a to-do list, or notes that persist across steps. Claude Code's to-do list and the `NOTES.md` pattern are examples. Writing a plan to a file and re-reading it later puts the important information at the *end* of the context, where attention is strongest, instead of 50 steps back.

**Select** (bring in only what's needed now). Retrieval (next post), but also **just-in-time loading**: instead of pasting a whole codebase, give the agent `ls`, `grep` and `cat`, and let it pull what it needs. Anthropic's Agent Skills (October) are a nice example of **progressive disclosure**: the agent sees a one-line description of each skill and reads the full instructions only when it decides a skill is relevant.

**Compress** (keep the meaning, drop the tokens). Summarise old turns when the context gets long ("compaction"), or trim tool results (keep the first and last 50 lines of a log). In my toy bill, compacting to a 6k summary whenever the context passes 100k brings the cost from 6.7 to 4.0 dollars, and keeps the model in the regime where attention isn't diluted. The art is deciding what the summary must keep: decisions made, open questions, file paths, constraints. Losing a constraint in a summary is a classic way agents go wrong after a long run.

**Isolate** (give a sub-task its own window). A sub-agent explores a messy sub-problem in a fresh context and returns a short answer. The main agent never sees the 50k tokens of search results, only the 500-token conclusion. That's the main reason multi-agent systems work when they do (post 8).

## A way to think about it: information per token

Here's the mental model I've settled on. Each token in the context has a cost (money, latency, and attention taken from other tokens) and a value (how much it changes the model's next decision). Context engineering is choosing the subset that maximises

$$\sum_{i \in \text{context}} \text{value}_i \quad \text{subject to} \quad \sum_{i \in \text{context}} \text{cost}_i \le \text{budget},$$

which is a knapsack problem. And just like knapsack, the greedy rule "highest value per token first" gets you most of the way. A 200-token plan is worth more than a 20,000-token web page that mentions the answer once. A failing test's error message is worth more than the 3,000 lines of passing output above it.

Anthropic's post phrased the goal as finding the *smallest set of high-signal tokens* that maximise the chance of the desired outcome. Same idea, nicer words.

## What I take from this

**Attention is a budget.** Softmax weights sum to one, so every token you add competes with the ones that matter. Similar-looking distractors hurt most.

**Agent loops have quadratic bills.** Re-sending the history makes cost grow like $T^2$. Caching fixes most of it, but only if you keep the prefix stable.

**Write, select, compress, isolate.** Persist notes outside the window, load things just in time, summarise carefully, and give messy sub-tasks their own context.

Next post: the "select" bucket in depth. How do you find the right page among a million, from the BM25 formula that's older than me to agents that search on their own?

<p class="code-note"><span class="code-tag">Code</span> The attention-dilution simulation, the token bill and the KV-cache arithmetic are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a02_context_budget.py"><code>a02_context_budget.py</code></a>. The prices are illustrative round numbers, not a quote for any particular model.</p>

**References**

1. Karpathy, A. (2025). Post on "context engineering" over "prompt engineering". *X (Twitter)*, June 25.
2. Rajasekaran, P., Dixon, E., Ryan, C., & Hadfield, J. (2025). Effective context engineering for AI agents. *Anthropic Engineering*, September 29.
3. Liu, N. F., Lin, K., Hewitt, J., et al. (2023). Lost in the middle: How language models use long contexts. *arXiv:2307.03172*; *TACL* (2024).
4. Hong, K., Troynikov, A., & Huber, J. (2025). Context rot: How increasing input tokens impacts LLM performance. *Chroma Technical Report*, July 14.
5. Ji, Y. (2025). Context engineering for AI agents: Lessons from building Manus. *Manus blog*, July 18.
6. Martin, L. (2025). Context engineering for agents. *LangChain blog / rlancemartin.github.io*, June 23.
7. Anthropic (2025). Equipping agents for the real world with Agent Skills. *Anthropic Engineering*, October 16.
8. Pope, R., Douglas, S., Chowdhery, A., et al. (2022). Efficiently scaling transformer inference. *arXiv:2211.05102*. (KV-cache memory arithmetic.)
