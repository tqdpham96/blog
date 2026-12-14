[category]: <> (LLMs)
[date]: <> (2025/07/08)
[title]: <> (State Space Models, Linear Attention and Hybrid Architectures (Do you really need to remember everything?))
[pandoc]: <> (--mathjax)

Attention has a dirty secret, and it's not compute. It's memory.

When a transformer generates text, every new token has to look at every previous token. To avoid recomputing everything, models store the key and value vectors of all past tokens: the **KV cache**. It grows with every token you generate, for every layer, for every user you're serving at the same time. For a 70B-class model, a single 128K-token conversation needs about 40 GiB of cache. A million tokens needs about 300 GiB, more than the model weights themselves.

So a question that sounded academic a few years ago has become very practical: do you really need to remember *everything*? Humans don't. We read a book and keep a compressed sense of what happened, not a perfect copy of every sentence. This post is about the family of architectures that try to do the same (linear attention, state space models like Mamba, and the hybrids that now mix them with ordinary attention) and about the precise, unavoidable price they pay.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Memory per sequence against context length on log scales: the KV cache of a 70 billion parameter model grows from 2.5 gigabytes at 8 thousand tokens to 40 at 128 thousand and 305 at one million, while a recurrent state stays at 160 megabytes" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="210" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="80" y="229" text-anchor="middle" font-size="11" font-weight="400">1k</text>
<line x1="219.4" y1="210" x2="219.4" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="219.4" y="229" text-anchor="middle" font-size="11" font-weight="400">10k</text>
<line x1="358.8" y1="210" x2="358.8" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="358.8" y="229" text-anchor="middle" font-size="11" font-weight="400">100k</text>
<line x1="498.2" y1="210" x2="498.2" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="498.2" y="229" text-anchor="middle" font-size="11" font-weight="400">1M</text>
<text x="310" y="247" text-anchor="middle" font-size="12" font-weight="400">context length (tokens)</text>
<line x1="80" y1="20" x2="80" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="201" x2="80" y2="201" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="205" text-anchor="end" font-size="11" font-weight="400">0.1 GiB</text>
<line x1="75" y1="155.7" x2="80" y2="155.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="159.7" text-anchor="end" font-size="11" font-weight="400">1 GiB</text>
<line x1="75" y1="110.5" x2="80" y2="110.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="114.5" text-anchor="end" font-size="11" font-weight="400">10 GiB</text>
<line x1="75" y1="65.2" x2="80" y2="65.2" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="69.2" text-anchor="end" font-size="11" font-weight="400">100 GiB</text>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">1 TiB</text>
<text x="0" y="0" transform="translate(36 115) rotate(-90)" text-anchor="middle" font-size="12">memory per sequence</text>
<path d="M80 179L82.3 178.3L84.6 177.5L86.9 176.8L89.2 176L91.5 175.3L93.8 174.6L96.1 173.8L98.4 173.1L100.7 172.3L103 171.6L105.3 170.8L107.6 170.1L109.9 169.3L112.2 168.6L114.5 167.8L116.8 167.1L119.1 166.3L121.4 165.6L123.7 164.9L126 164.1L128.3 163.4L130.6 162.6L132.9 161.9L135.2 161.1L137.5 160.4L139.8 159.6L142.1 158.9L144.4 158.1L146.7 157.4L149 156.6L151.3 155.9L153.6 155.1L155.9 154.4L158.2 153.7L160.5 152.9L162.8 152.2L165.1 151.4L167.4 150.7L169.7 149.9L172 149.2L174.3 148.4L176.6 147.7L178.9 146.9L181.2 146.2L183.5 145.4L185.8 144.7L188.1 144L190.4 143.2L192.7 142.5L195 141.7L197.3 141L199.6 140.2L201.9 139.5L204.2 138.7L206.5 138L208.8 137.2L211.1 136.5L213.4 135.7L215.7 135L218 134.2L220.3 133.5L222.6 132.8L224.9 132L227.2 131.3L229.5 130.5L231.8 129.8L234.1 129L236.4 128.3L238.7 127.5L241 126.8L243.3 126L245.6 125.3L247.9 124.5L250.2 123.8L252.5 123.1L254.8 122.3L257.1 121.6L259.4 120.8L261.7 120.1L264 119.3L266.3 118.6L268.6 117.8L270.9 117.1L273.2 116.3L275.5 115.6L277.8 114.8L280.1 114.1L282.4 113.3L284.7 112.6L287 111.9L289.3 111.1L291.6 110.4L293.9 109.6L296.2 108.9L298.5 108.1L300.8 107.4L303.1 106.6L305.4 105.9L307.7 105.1L310 104.4L312.3 103.6L314.6 102.9L316.9 102.2L319.2 101.4L321.5 100.7L323.8 99.9L326.1 99.2L328.4 98.4L330.7 97.7L333 96.9L335.3 96.2L337.6 95.4L339.9 94.7L342.2 93.9L344.5 93.2L346.8 92.4L349.1 91.7L351.4 91L353.7 90.2L356 89.5L358.3 88.7L360.6 88L362.9 87.2L365.2 86.5L367.5 85.7L369.8 85L372.1 84.2L374.4 83.5L376.7 82.7L379 82L381.3 81.3L383.6 80.5L385.9 79.8L388.2 79L390.5 78.3L392.8 77.5L395.1 76.8L397.4 76L399.7 75.3L402 74.5L404.3 73.8L406.6 73L408.9 72.3L411.2 71.5L413.5 70.8L415.8 70.1L418.1 69.3L420.4 68.6L422.7 67.8L425 67.1L427.3 66.3L429.6 65.6L431.9 64.8L434.2 64.1L436.5 63.3L438.8 62.6L441.1 61.8L443.4 61.1L445.7 60.4L448 59.6L450.3 58.9L452.6 58.1L454.9 57.4L457.2 56.6L459.5 55.9L461.8 55.1L464.1 54.4L466.4 53.6L468.7 52.9L471 52.1L473.3 51.4L475.6 50.6L477.9 49.9L480.2 49.2L482.5 48.4L484.8 47.7L487.1 46.9L489.4 46.2L491.7 45.4L494 44.7L496.3 43.9L498.6 43.2L500.9 42.4L503.2 41.7L505.5 40.9L507.8 40.2L510.1 39.5L512.4 38.7L514.7 38L517 37.2L519.3 36.5L521.6 35.7L523.9 35L526.2 34.2L528.5 33.5L530.8 32.7L533.1 32L535.4 31.2L537.7 30.5L540 29.7" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 192.2L82.3 192.2L84.6 192.2L86.9 192.2L89.2 192.2L91.5 192.2L93.8 192.2L96.1 192.2L98.4 192.2L100.7 192.2L103 192.2L105.3 192.2L107.6 192.2L109.9 192.2L112.2 192.2L114.5 192.2L116.8 192.2L119.1 192.2L121.4 192.2L123.7 192.2L126 192.2L128.3 192.2L130.6 192.2L132.9 192.2L135.2 192.2L137.5 192.2L139.8 192.2L142.1 192.2L144.4 192.2L146.7 192.2L149 192.2L151.3 192.2L153.6 192.2L155.9 192.2L158.2 192.2L160.5 192.2L162.8 192.2L165.1 192.2L167.4 192.2L169.7 192.2L172 192.2L174.3 192.2L176.6 192.2L178.9 192.2L181.2 192.2L183.5 192.2L185.8 192.2L188.1 192.2L190.4 192.2L192.7 192.2L195 192.2L197.3 192.2L199.6 192.2L201.9 192.2L204.2 192.2L206.5 192.2L208.8 192.2L211.1 192.2L213.4 192.2L215.7 192.2L218 192.2L220.3 192.2L222.6 192.2L224.9 192.2L227.2 192.2L229.5 192.2L231.8 192.2L234.1 192.2L236.4 192.2L238.7 192.2L241 192.2L243.3 192.2L245.6 192.2L247.9 192.2L250.2 192.2L252.5 192.2L254.8 192.2L257.1 192.2L259.4 192.2L261.7 192.2L264 192.2L266.3 192.2L268.6 192.2L270.9 192.2L273.2 192.2L275.5 192.2L277.8 192.2L280.1 192.2L282.4 192.2L284.7 192.2L287 192.2L289.3 192.2L291.6 192.2L293.9 192.2L296.2 192.2L298.5 192.2L300.8 192.2L303.1 192.2L305.4 192.2L307.7 192.2L310 192.2L312.3 192.2L314.6 192.2L316.9 192.2L319.2 192.2L321.5 192.2L323.8 192.2L326.1 192.2L328.4 192.2L330.7 192.2L333 192.2L335.3 192.2L337.6 192.2L339.9 192.2L342.2 192.2L344.5 192.2L346.8 192.2L349.1 192.2L351.4 192.2L353.7 192.2L356 192.2L358.3 192.2L360.6 192.2L362.9 192.2L365.2 192.2L367.5 192.2L369.8 192.2L372.1 192.2L374.4 192.2L376.7 192.2L379 192.2L381.3 192.2L383.6 192.2L385.9 192.2L388.2 192.2L390.5 192.2L392.8 192.2L395.1 192.2L397.4 192.2L399.7 192.2L402 192.2L404.3 192.2L406.6 192.2L408.9 192.2L411.2 192.2L413.5 192.2L415.8 192.2L418.1 192.2L420.4 192.2L422.7 192.2L425 192.2L427.3 192.2L429.6 192.2L431.9 192.2L434.2 192.2L436.5 192.2L438.8 192.2L441.1 192.2L443.4 192.2L445.7 192.2L448 192.2L450.3 192.2L452.6 192.2L454.9 192.2L457.2 192.2L459.5 192.2L461.8 192.2L464.1 192.2L466.4 192.2L468.7 192.2L471 192.2L473.3 192.2L475.6 192.2L477.9 192.2L480.2 192.2L482.5 192.2L484.8 192.2L487.1 192.2L489.4 192.2L491.7 192.2L494 192.2L496.3 192.2L498.6 192.2L500.9 192.2L503.2 192.2L505.5 192.2L507.8 192.2L510.1 192.2L512.4 192.2L514.7 192.2L517 192.2L519.3 192.2L521.6 192.2L523.9 192.2L526.2 192.2L528.5 192.2L530.8 192.2L533.1 192.2L535.4 192.2L537.7 192.2L540 192.2" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<circle cx="207.3" cy="137.7" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><text x="199.3" y="129.7" text-anchor="end" font-size="12" font-weight="600">2.5 GiB</text><circle cx="375.2" cy="83.2" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><text x="367.2" y="75.2" text-anchor="end" font-size="12" font-weight="600">40 GiB</text><circle cx="498.2" cy="43.3" r="4" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><text x="490.2" y="35.3" text-anchor="end" font-size="12" font-weight="600">305 GiB</text>
<text x="540" y="184.2" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--green)">recurrent state: 160 MiB, at any length</text>
<text x="90" y="32" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">KV cache, 70B-class model (80 layers, 8 KV heads)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The KV cache grows with every token. A recurrent state is a fixed-size summary, so its cost is the same at 1,000 or 1,000,000 tokens. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l06_linear_attention_memory.py">See the code</a></figcaption>
</figure>

## Attention without the softmax is a recurrent network

Start with attention for a single query at time $t$, ignoring scaling:

$$o_t = \frac{\sum_{s \le t} \exp(q_t^\top k_s)\, v_s}{\sum_{s \le t} \exp(q_t^\top k_s)}$$

The exponential is what forces you to keep all the $k_s$ and $v_s$ around: you can't combine them until you know $q_t$. In 2020, Angelos Katharopoulos and colleagues asked: what if we replace $\exp(q^\top k)$ with a dot product of feature maps $\phi(q)^\top \phi(k)$? Then

$$o_t = \Big(\sum_{s \le t} v_s \, \phi(k_s)^\top\Big) \phi(q_t) = S_t \, \phi(q_t), \qquad S_t = S_{t-1} + v_t \, \phi(k_t)^\top$$

The sum doesn't depend on the query, so you can keep a running total. The whole history collapses into one fixed-size matrix $S_t$, updated with one outer product per token. Their paper was titled, quite fairly, "Transformers are RNNs". Memory per token is now constant, and generation cost doesn't grow with length.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Left: attention keeps every past key and value and compares the new query with all of them. Right: a recurrent model folds each new token into a fixed-size state and reads from the state" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="22" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--blue)">attention: keep everything</text>
<rect x="20" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="36" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text><rect x="58" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="74" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text><rect x="96" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="112" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text><rect x="134" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="150" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text><rect x="172" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="188" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text><rect x="210" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="226" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text><rect x="248" y="40" width="32" height="28" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="264" y="59" text-anchor="middle" font-size="10" font-weight="400">k v</text>
<rect x="100" y="140" width="100" height="36" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="150" y="155" text-anchor="middle" font-size="14" font-weight="600">query</text><text x="150" y="173" text-anchor="middle" font-size="12" font-weight="400">new token</text>
<line x1="150" y1="140" x2="36" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><line x1="150" y1="140" x2="74" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><line x1="150" y1="140" x2="112" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><line x1="150" y1="140" x2="150" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><line x1="150" y1="140" x2="188" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><line x1="150" y1="140" x2="226" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/><line x1="150" y1="140" x2="264" y2="70" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<text x="150" y="205" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">cost per token grows with n</text>
<text x="450" y="22" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--green)">recurrent: keep a summary</text>
<rect x="390" y="40" width="120" height="70" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="450" y="72" text-anchor="middle" font-size="14" font-weight="600">state S</text><text x="450" y="90" text-anchor="middle" font-size="12" font-weight="400">d x d matrix</text>
<line x1="450" y1="155" x2="450" y2="112" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<rect x="400" y="155" width="100" height="36" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="450" y="170" text-anchor="middle" font-size="14" font-weight="600">new token</text><text x="450" y="188" text-anchor="middle" font-size="12" font-weight="400">write, then read</text>
<text x="450" y="215" text-anchor="middle" font-size="12" font-weight="600">S = S + v kT   (or the delta rule)</text>
<text x="450" y="235" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">cost per token is constant</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Two ways to remember. The trade is exact recall against constant cost.</figcaption>
</figure>

## The price: a matrix can only hold so much

Here's the catch, and it's linear algebra, not engineering. The state $S$ is a $d \times d$ matrix. Think of it as an associative memory: you write pairs $(k, v)$ with $S \mathrel{+}= v k^\top$, and later read by computing $S k$. If the keys are orthonormal, reading key $k_j$ gives back exactly $v_j$. But there are only $d$ orthonormal directions in $d$ dimensions. Once you store more than about $d$ pairs, the keys must overlap and memories interfere.

I tested this directly: write $n$ random key-value pairs into a $64 \times 64$ state, then query every key and check whether the retrieved vector is closest to the right value (out of 4,096 possible values).

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Recall accuracy of a 64 by 64 recurrent state as the number of stored key value pairs grows: the additive rule stays near 100 percent up to 64 pairs and declines to 55 percent at 256, evenly for old and new pairs; the delta rule keeps recent pairs at 80 to 100 percent but forgets the oldest pairs, which drop to zero beyond about 150 pairs" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="187.5" y1="210" x2="187.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="187.5" y="229" text-anchor="middle" font-size="11" font-weight="400">64 = d</text>
<line x1="305" y1="210" x2="305" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="305" y="229" text-anchor="middle" font-size="11" font-weight="400">128</text>
<line x1="422.5" y1="210" x2="422.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="422.5" y="229" text-anchor="middle" font-size="11" font-weight="400">192</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">256</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">key-value pairs written into the state</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="65" y1="119.5" x2="70" y2="119.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="123.5" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="29" x2="70" y2="29" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="33" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">recall accuracy</text>
<line x1="70" y1="29" x2="540" y2="29" style="stroke:var(--blue);stroke-width:1.5" stroke-dasharray="6 4"/>
<text x="540" y="23" text-anchor="end" font-size="11" font-weight="600" style="fill:var(--blue)">full attention: 100% at any n</text>
<path d="M84.7 29L99.4 29L128.8 29L158.1 29L187.5 29L246.3 34.5L305 43.5L422.5 76.1L540 110.5" style="fill:none;stroke:var(--red);stroke-width:2.5"/><circle cx="84.7" cy="29" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="99.4" cy="29" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="128.8" cy="29" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="158.1" cy="29" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="187.5" cy="29" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="246.3" cy="34.5" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="305" cy="43.5" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="422.5" cy="76.1" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="540" cy="110.5" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<path d="M84.7 29L99.4 29L128.8 29L158.1 29L187.5 29L246.3 30.9L305 30.9L422.5 43.5L540 65.2" style="fill:none;stroke:var(--green);stroke-width:2.5"/><circle cx="84.7" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="99.4" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="128.8" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="158.1" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="187.5" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="246.3" cy="30.9" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="305" cy="30.9" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="422.5" cy="43.5" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="540" cy="65.2" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<path d="M84.7 29L99.4 29L128.8 30.9L158.1 61.6L187.5 114.1L246.3 179.2L305 204.6L422.5 210L540 210" style="fill:none;stroke:var(--green);stroke-width:2.5" stroke-dasharray="5 4"/><circle cx="84.7" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="99.4" cy="29" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="128.8" cy="30.9" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="158.1" cy="61.6" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="187.5" cy="114.1" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="246.3" cy="179.2" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="305" cy="204.6" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="422.5" cy="210" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="540" cy="210" r="3.2" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">additive, all pairs</text><line x1="235" y1="268" x2="257" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="263" y="272" text-anchor="start" font-size="12" font-weight="400">delta rule, newest</text><line x1="395" y1="268" x2="417" y2="268" style="stroke:var(--green);stroke-width:3" stroke-dasharray="5 4"/><text x="423" y="272" text-anchor="start" font-size="12" font-weight="400">delta rule, oldest</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A fixed-size memory has to lose something. Plain linear attention blurs everything a little; the delta rule overwrites the oldest memories to keep recent ones sharp. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l06_linear_attention_memory.py">See the code</a></figcaption>
</figure>

With the plain additive rule, recall is perfect up to 64 pairs, then degrades: 92% at 128, 55% at 256. Every memory gets equally blurred by the noise of all the others.

In 2021 Imanol Schlag, Kazuki Irie and Jürgen Schmidhuber revived an old idea, the **delta rule**: before writing, subtract what the memory currently returns for that key, so you write only the correction:

$$S_t = S_{t-1} + \beta_t \,(v_t - S_{t-1} k_t)\, k_t^\top$$

This makes the most recent memories crisp (the newest quarter of pairs stays at 80 to 99% recall even at 256 pairs), but it does so by overwriting old ones (the oldest quarter falls to 3% by 128 pairs and zero after that). It's a recency bias, which is often what you want in language, but it's still a bias. Full attention, meanwhile, gets 100% at any $n$, because it never compresses anything.

This isn't a quirk of my toy. Simran Arora and colleagues at Stanford (the "Zoology" work in 2023 and the "Based" architecture in 2024) showed that recall-heavy tasks, like looking up a value mentioned thousands of tokens earlier, are exactly where fixed-state models fall behind attention, and that the gap is governed by state size. Samy Jelassi and colleagues proved in 2024 that copying a long string requires memory that grows with its length, which no fixed state can provide. You can't cheat information theory.

## State space models and Mamba

A parallel line of work came from control theory. **State space models** describe a hidden state evolving linearly:

$$h_t = \bar{A}\, h_{t-1} + \bar{B}\, x_t, \qquad y_t = C\, h_t$$

Albert Gu and colleagues' S4 (2021) found clever parameterizations of $A$ that remember over very long ranges and can be computed as one big convolution during training. But early SSMs had a weakness: $\bar{A}$ and $\bar{B}$ were fixed, the same for every token. The model couldn't decide "this word matters, remember it; this one doesn't, skip it".

**Mamba** (Gu and Tri Dao, December 2023) made them depend on the input: $\bar{A}_t$, $\bar{B}_t$ and a step size are computed from $x_t$, so the model can *select* what to write and what to forget. That breaks the convolution trick, so they wrote a hardware-aware parallel scan to keep training fast. Mamba-2 (2024) then showed a formal duality: selective SSMs and gated linear attention are two views of the same family of structured matrices. The two lines of research had converged. Gated DeltaNet, from late last year, combines Mamba-style gating (forget quickly when needed) with the delta rule (write precisely).

## Hybrids win, for now

The current consensus, as far as I can tell, is: don't choose. Use mostly recurrent layers for cheap, long-range "gist", and a few full-attention layers for exact retrieval.

AI21's Jamba (2024) interleaves Mamba and attention layers. MiniMax-01 in January uses seven linear-attention layers for every softmax-attention layer and supports million-token contexts. NVIDIA's Nemotron-H this spring replaced most attention layers in their models with Mamba-2 layers and reported similar accuracy with much faster generation on long sequences. The attention layers are like an index you can consult precisely; the recurrent layers are like a running summary.

From a modelling point of view I find this very natural. It's the same design pattern as a good analyst: keep a running mental model of the situation, and know where to look up the exact number when you need it.

## What I take from this

**Every memory is a compression decision.** Attention compresses nothing and pays for it in memory. Recurrent models compress aggressively and pay in recall. There's no free option, only a choice of what to lose.

**Capacity is a dimension count.** A $d \times d$ state holds about $d$ clean associations. That one sentence of linear algebra explains a lot of the empirical results in this area.

**Forgetting is a feature.** The delta rule and gating are about forgetting *deliberately*. Models that can't forget fill up with noise; models that forget well stay sharp on what matters now.

Next time we change gears completely, from architecture to training. How do you take a model that predicts internet text and turn it into an assistant people actually want to talk to?

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l06_linear_attention_memory.py"><code>l06_linear_attention_memory.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Katharopoulos, A., Vyas, A., Pappas, N., and Fleuret, F. (2020). Transformers are RNNs: Fast autoregressive transformers with linear attention. *ICML 2020*.
2. Schlag, I., Irie, K., and Schmidhuber, J. (2021). Linear transformers are secretly fast weight programmers. *ICML 2021*.
3. Gu, A., Goel, K., and Ré, C. (2022). Efficiently modeling long sequences with structured state spaces. *ICLR 2022*.
4. Gu, A., and Dao, T. (2023). Mamba: Linear-time sequence modeling with selective state spaces. *arXiv:2312.00752*.
5. Dao, T., and Gu, A. (2024). Transformers are SSMs: Generalized models and efficient algorithms through structured state space duality. *ICML 2024*.
6. Yang, S., Kautz, J., and Hatamizadeh, A. (2025). Gated Delta Networks: Improving Mamba2 with delta rule. *ICLR 2025*.
7. Arora, S., Eyuboglu, S., Zhang, M., et al. (2024). Simple linear attention language models balance the recall-throughput tradeoff. *ICML 2024*.
8. Jelassi, S., Brandfonbrener, D., Kakade, S. M., and Malach, E. (2024). Repeat after me: Transformers are better than state space models at copying. *ICML 2024*.
9. Lieber, O., Lenz, B., Bata, H., et al. (2024). Jamba: A hybrid transformer-Mamba language model. *arXiv:2403.19887*.
