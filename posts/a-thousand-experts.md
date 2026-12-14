[category]: <> (LLMs)
[date]: <> (2025/05/27)
[title]: <> (Mixture of Experts, Top-k Routing and Load Balancing (A thousand experts, a few at a time))
[pandoc]: <> (--mathjax)

Look at the open-weight models released in the last six months and you'll notice a pattern. DeepSeek-V3 in December: 671 billion parameters, of which 37 billion are used for each token. Llama 4 Maverick last month: 400 billion, 17 billion active. Qwen3's flagship a few weeks ago: 235 billion, 22 billion active. The headline number and the number that actually does work per token differ by a factor of ten or twenty.

That's the **mixture of experts** (MoE) trick, and it has quietly become the default architecture at the frontier. The idea is old and simple: instead of one giant feed-forward block that every token passes through, have many smaller "experts" and a router that sends each token to just a few of them. You get the knowledge capacity of a huge model with the compute cost of a small one.

The math is easy. Making it work is not. And the main reason it's hard is a feedback loop I find genuinely interesting, so that's what most of this post is about.

## The layer

In a transformer, each block has an attention part and a feed-forward part (an MLP), and the MLPs hold most of the parameters. An MoE layer replaces the single MLP with $E$ expert MLPs $E_1, \dots, E_E$ and a router, which is just a linear map followed by a softmax:

$$g(x) = \mathrm{softmax}(W_r x), \qquad y = \sum_{i \in \mathrm{TopK}(g(x))} \frac{g_i(x)}{\sum_{j \in \mathrm{TopK}} g_j(x)} \, E_i(x)$$

Each token picks its top $k$ experts (usually 1, 2 or 8), runs only those, and mixes their outputs with the router's weights.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Diagram of a mixture-of-experts layer: a token goes to a router, which picks the top two of eight experts, and their outputs are combined with weights from the router, while a shared expert processes every token" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="95" width="100" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="70" y="125" text-anchor="middle" font-size="14" font-weight="600">token x</text>
<line x1="120" y1="120" x2="160" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="160" y="95" width="100" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="210" y="117" text-anchor="middle" font-size="14" font-weight="600">router</text><text x="210" y="135" text-anchor="middle" font-size="12" font-weight="400">softmax(Wx)</text>
<rect x="330" y="12" width="90" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="375" y="27" text-anchor="middle" font-size="11" font-weight="400">expert 1</text><rect x="330" y="40" width="90" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="375" y="55" text-anchor="middle" font-size="11" font-weight="400">expert 2</text><rect x="330" y="68" width="90" height="22" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="375" y="83" text-anchor="middle" font-size="11" font-weight="600">expert 3</text><line x1="260" y1="120" x2="330" y2="79" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/><rect x="330" y="96" width="90" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="375" y="111" text-anchor="middle" font-size="11" font-weight="400">expert 4</text><rect x="330" y="124" width="90" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="375" y="139" text-anchor="middle" font-size="11" font-weight="400">expert 5</text><rect x="330" y="152" width="90" height="22" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="375" y="167" text-anchor="middle" font-size="11" font-weight="600">expert 6</text><line x1="260" y1="120" x2="330" y2="163" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/><rect x="330" y="180" width="90" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="375" y="195" text-anchor="middle" font-size="11" font-weight="400">expert 7</text><rect x="330" y="208" width="90" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="375" y="223" text-anchor="middle" font-size="11" font-weight="400">expert 8</text>
<line x1="420" y1="79" x2="470" y2="115" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<line x1="420" y1="163" x2="470" y2="125" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<rect x="470" y="95" width="110" height="50" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="525" y="125" text-anchor="middle" font-size="14" font-weight="600">g3 E3 + g6 E6</text>
<rect x="160" y="190" width="100" height="40" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="210" y="215" text-anchor="middle" font-size="14" font-weight="600">shared expert</text>
<line x1="210" y1="145" x2="210" y2="190" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="300" y="245" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">only 2 of 8 experts run for this token</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Top-k routing. The router is a tiny linear layer; the experts are ordinary feed-forward blocks. DeepSeek-style models add a shared expert that every token uses.</figcaption>
</figure>

The idea goes back to Robert Jacobs, Michael Jordan, Steven Nowlan and Geoffrey Hinton in 1991. Noam Shazeer and colleagues made it work at scale for language in 2017 with their "outrageously large" sparsely gated layer, and Google's GShard and Switch Transformer pushed it to over a trillion parameters by 2021. What changed recently is that it became the mainstream choice for the best open models.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Total versus active parameters: Mixtral 8x7B 46.7 billion total and 12.9 active, DeepSeek-V3 671 total and 37 active, Llama 4 Maverick 400 total and 17 active, Qwen3 235 total and 22 active" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="160" y="35" text-anchor="end" font-size="13" font-weight="600">Mixtral 8x7B</text><text x="160" y="50" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">Dec 2023</text><rect x="170" y="24" width="25.4" height="26" rx="2" style="fill:var(--blue)" opacity="0.25"/><rect x="170" y="24" width="7" height="26" rx="2" style="fill:var(--blue)"/><text x="201.4" y="42" text-anchor="start" font-size="12" font-weight="600">12.9B of 46.7B active (28%)</text><text x="160" y="80" text-anchor="end" font-size="13" font-weight="600">DeepSeek-V3</text><text x="160" y="95" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">Dec 2024</text><rect x="170" y="69" width="364.3" height="26" rx="2" style="fill:var(--blue)" opacity="0.25"/><rect x="170" y="69" width="20.1" height="26" rx="2" style="fill:var(--blue)"/><text x="540.3" y="87" text-anchor="start" font-size="12" font-weight="600">37B of 671B active (6%)</text><text x="160" y="125" text-anchor="end" font-size="13" font-weight="600">Llama 4 Maverick</text><text x="160" y="140" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">Apr 2025</text><rect x="170" y="114" width="217.1" height="26" rx="2" style="fill:var(--blue)" opacity="0.25"/><rect x="170" y="114" width="9.2" height="26" rx="2" style="fill:var(--blue)"/><text x="393.1" y="132" text-anchor="start" font-size="12" font-weight="600">17B of 400B active (4%)</text><text x="160" y="170" text-anchor="end" font-size="13" font-weight="600">Qwen3-235B-A22B</text><text x="160" y="185" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">Apr 2025</text><rect x="170" y="159" width="127.6" height="26" rx="2" style="fill:var(--blue)" opacity="0.25"/><rect x="170" y="159" width="11.9" height="26" rx="2" style="fill:var(--blue)"/><text x="303.6" y="177" text-anchor="start" font-size="12" font-weight="600">22B of 235B active (9%)</text>
<text x="170" y="215" text-anchor="start" font-size="12" font-weight="400" style="fill:var(--muted)">dark: parameters used for each token; light: parameters stored</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">You pay memory for all the experts but compute only for the few each token visits. Numbers from each model's paper or model card.</figcaption>
</figure>

The trade-off is clear in that picture. Compute per token depends on the dark bars. Memory, and the cost of moving weights around, depends on the light bars. MoE is a bet that **knowledge** scales with total parameters while **cost** scales with active parameters, and for language that bet seems to pay off: an MoE model usually matches a dense model with several times its active compute.

## The rich-get-richer problem

Here's the catch. The router is trained by gradient descent along with everything else. Early in training, by chance, some expert gets slightly more tokens. It therefore gets more gradient updates, so it gets better. Because it's better, the router learns to send it more tokens. Which makes it better still.

This is a positive feedback loop, and left alone it ends in **routing collapse**: a handful of experts do all the work while the rest sit idle, untrained. You've paid for 64 experts' worth of memory and you're getting maybe four experts' worth of model.

I built a deliberately crude simulation of this loop: 16 experts, top-2 routing, tokens from 16 topics, experts that improve on whatever they process, and a router that chases quality.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Left: final share of tokens for each of 16 experts, sorted. Without balancing one expert takes 50 percent, the maximum possible with top-2 routing; with an auxiliary loss the busiest has 15 percent and with bias balancing 16 percent. Right: the busiest expert share over training rises to 50 percent without balancing and stays near 15 percent with either fix" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="55" y1="200" x2="275" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="55" y1="200" x2="55" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="55" y="219" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="275" y1="200" x2="275" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="275" y="219" text-anchor="middle" font-size="11" font-weight="400">16</text>
<text x="165" y="237" text-anchor="middle" font-size="12" font-weight="400">experts, busiest first</text>
<line x1="55" y1="20" x2="55" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="50" y1="200" x2="55" y2="200" style="stroke:var(--muted);stroke-width:1.5"/><text x="47" y="204" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="50" y1="118.2" x2="55" y2="118.2" style="stroke:var(--muted);stroke-width:1.5"/><text x="47" y="122.2" text-anchor="end" font-size="11" font-weight="400">25%</text>
<line x1="50" y1="36.4" x2="55" y2="36.4" style="stroke:var(--muted);stroke-width:1.5"/><text x="47" y="40.4" text-anchor="end" font-size="11" font-weight="400">50%</text>
<text x="0" y="0" transform="translate(11 110) rotate(-90)" text-anchor="middle" font-size="12">share of tokens</text>
<rect x="55" y="36.4" width="4.1" height="163.6" rx="2" style="fill:var(--red)"/><rect x="68.8" y="158.4" width="4.1" height="41.6" rx="2" style="fill:var(--red)"/><rect x="82.5" y="185.6" width="4.1" height="14.4" rx="2" style="fill:var(--red)"/><rect x="96.3" y="188.2" width="4.1" height="11.8" rx="2" style="fill:var(--red)"/><rect x="110" y="188.9" width="4.1" height="11.1" rx="2" style="fill:var(--red)"/><rect x="123.8" y="190.2" width="4.1" height="9.8" rx="2" style="fill:var(--red)"/><rect x="137.5" y="192.1" width="4.1" height="7.9" rx="2" style="fill:var(--red)"/><rect x="151.3" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="165" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="178.8" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="192.5" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="206.3" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="220" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="233.8" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="247.5" y="192.5" width="4.1" height="7.5" rx="2" style="fill:var(--red)"/><rect x="261.3" y="192.8" width="4.1" height="7.2" rx="2" style="fill:var(--red)"/><rect x="59.6" y="151.2" width="4.1" height="48.8" rx="2" style="fill:var(--blue)"/><rect x="73.3" y="167.3" width="4.1" height="32.7" rx="2" style="fill:var(--blue)"/><rect x="87.1" y="167.9" width="4.1" height="32.1" rx="2" style="fill:var(--blue)"/><rect x="100.8" y="168.6" width="4.1" height="31.4" rx="2" style="fill:var(--blue)"/><rect x="114.6" y="168.6" width="4.1" height="31.4" rx="2" style="fill:var(--blue)"/><rect x="128.3" y="168.9" width="4.1" height="31.1" rx="2" style="fill:var(--blue)"/><rect x="142.1" y="168.9" width="4.1" height="31.1" rx="2" style="fill:var(--blue)"/><rect x="155.8" y="179.7" width="4.1" height="20.3" rx="2" style="fill:var(--blue)"/><rect x="169.6" y="191.2" width="4.1" height="8.8" rx="2" style="fill:var(--blue)"/><rect x="183.3" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="197.1" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="210.8" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="224.6" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="238.3" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="252.1" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="265.8" y="191.5" width="4.1" height="8.5" rx="2" style="fill:var(--blue)"/><rect x="64.2" y="147.3" width="4.1" height="52.7" rx="2" style="fill:var(--green)"/><rect x="77.9" y="174.5" width="4.1" height="25.5" rx="2" style="fill:var(--green)"/><rect x="91.7" y="175.1" width="4.1" height="24.9" rx="2" style="fill:var(--green)"/><rect x="105.4" y="175.1" width="4.1" height="24.9" rx="2" style="fill:var(--green)"/><rect x="119.2" y="175.5" width="4.1" height="24.5" rx="2" style="fill:var(--green)"/><rect x="132.9" y="175.5" width="4.1" height="24.5" rx="2" style="fill:var(--green)"/><rect x="146.7" y="180" width="4.1" height="20" rx="2" style="fill:var(--green)"/><rect x="160.4" y="180" width="4.1" height="20" rx="2" style="fill:var(--green)"/><rect x="174.2" y="185.6" width="4.1" height="14.4" rx="2" style="fill:var(--green)"/><rect x="187.9" y="185.9" width="4.1" height="14.1" rx="2" style="fill:var(--green)"/><rect x="201.7" y="186.3" width="4.1" height="13.7" rx="2" style="fill:var(--green)"/><rect x="215.4" y="186.3" width="4.1" height="13.7" rx="2" style="fill:var(--green)"/><rect x="229.2" y="186.3" width="4.1" height="13.7" rx="2" style="fill:var(--green)"/><rect x="242.9" y="186.3" width="4.1" height="13.7" rx="2" style="fill:var(--green)"/><rect x="256.7" y="186.6" width="4.1" height="13.4" rx="2" style="fill:var(--green)"/><rect x="270.4" y="186.6" width="4.1" height="13.4" rx="2" style="fill:var(--green)"/>
<line x1="55" y1="179.5" x2="275" y2="179.5" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<text x="275" y="174.5" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">fair share</text>
<line x1="340" y1="200" x2="570" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="340" y1="200" x2="340" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="340" y="219" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="455" y1="200" x2="455" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="455" y="219" text-anchor="middle" font-size="11" font-weight="400">300</text>
<line x1="570" y1="200" x2="570" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="570" y="219" text-anchor="middle" font-size="11" font-weight="400">600</text>
<text x="455" y="237" text-anchor="middle" font-size="12" font-weight="400">training step</text>
<line x1="340" y1="20" x2="340" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="335" y1="200" x2="340" y2="200" style="stroke:var(--muted);stroke-width:1.5"/><text x="332" y="204" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="335" y1="118.2" x2="340" y2="118.2" style="stroke:var(--muted);stroke-width:1.5"/><text x="332" y="122.2" text-anchor="end" font-size="11" font-weight="400">25%</text>
<line x1="335" y1="36.4" x2="340" y2="36.4" style="stroke:var(--muted);stroke-width:1.5"/><text x="332" y="40.4" text-anchor="end" font-size="11" font-weight="400">50%</text>
<path d="M340 176.4L347.7 147L355.3 128L363 115.2L370.7 102.5L378.3 72.4L386 56L393.7 56.7L401.3 59.3L409 58L416.7 55.3L424.3 51.7L432 56.7L439.7 53.4L447.3 57.6L455 56L462.7 59.6L470.3 58L478 53.7L485.7 46.2L493.3 41.3L501 36.4L508.7 36.4L516.3 36.4L524 36.4L531.7 36.4L539.3 36.4L547 36.4L554.7 36.4L562.3 36.4" style="fill:none;stroke:var(--red);stroke-width:2.5"/><path d="M340 176.4L347.7 159.4L355.3 155.2L363 155.2L370.7 158.1L378.3 159.7L386 152.2L393.7 153.9L401.3 154.8L409 148.6L416.7 151.6L424.3 163L432 152.2L439.7 152.2L447.3 149.9L455 148.6L462.7 148L470.3 157.8L478 155.5L485.7 148.3L493.3 152.9L501 141.7L508.7 151.2L516.3 150.3L524 150.6L531.7 152.2L539.3 152.2L547 149.9L554.7 153.2L562.3 144" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><path d="M340 176.4L347.7 162.7L355.3 159.7L363 159.4L370.7 166L378.3 163L386 156.1L393.7 161.7L401.3 159.7L409 152.9L416.7 158.8L424.3 167.6L432 157.1L439.7 158.4L447.3 155.8L455 157.5L462.7 152.9L470.3 161.7L478 162.4L485.7 156.5L493.3 155.2L501 149.6L508.7 153.9L516.3 153.9L524 155.5L531.7 152.5L539.3 152.9L547 149.3L554.7 151.2L562.3 144.4" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<line x1="85" y1="258" x2="107" y2="258" style="stroke:var(--red);stroke-width:3"/><text x="113" y="262" text-anchor="start" font-size="12" font-weight="400">no balancing</text><line x1="235" y1="258" x2="257" y2="258" style="stroke:var(--blue);stroke-width:3"/><text x="263" y="262" text-anchor="start" font-size="12" font-weight="400">auxiliary loss</text><line x1="385" y1="258" x2="407" y2="258" style="stroke:var(--green);stroke-width:3"/><text x="413" y="262" text-anchor="start" font-size="12" font-weight="400">bias balancing (no extra loss)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Rich get richer: experts that get more tokens get better, so the router sends them even more. In my toy, the busiest expert ends up in every token's top 2. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l05_mixture_of_experts.py">See the code</a></figcaption>
</figure>

Without any balancing, the busiest expert ends up with 50% of all routed tokens, which with top-2 routing means it's in *every single token's* top two. The fair share is 6.25%. It's not a bug in the simulation; it's exactly the dynamic that real MoE training has to fight.

## Fix 1: an auxiliary loss

The classic fix, from the Switch Transformer paper by William Fedus, Barret Zoph and Noam Shazeer, is to add a term to the loss that penalizes imbalance:

$$\mathcal{L}_{\text{aux}} = \alpha \, E \sum_{i=1}^{E} f_i \, P_i$$

where $f_i$ is the fraction of tokens actually routed to expert $i$ in the batch and $P_i$ is the average router probability for expert $i$. The product is smallest when both are uniform. Because $f_i$ isn't differentiable (it comes from a hard top-k choice), the gradient flows through $P_i$, nudging the router's probabilities away from overloaded experts.

In my toy, with a strong enough coefficient, the busiest expert drops to about 15%. But there's a real tension here. The auxiliary loss pulls in a different direction from the language-modelling loss. Too weak and you collapse; too strong and you force tokens to experts that are worse for them, hurting quality. Getting $\alpha$ right is fiddly, and every percent of loss spent on balance is a percent not spent on prediction.

## Fix 2: a bias that only affects selection

DeepSeek-V3 introduced a neat alternative they call auxiliary-loss-free balancing. Give each expert a bias $b_i$ that's added to its router score *only for choosing the top-k*, not for weighting the outputs:

$$\text{select } \mathrm{TopK}\big(s_i(x) + b_i\big), \qquad \text{weight by } s_i(x)$$

After each batch, lower $b_i$ a little for overloaded experts and raise it for underloaded ones. That's it. No extra loss, so no gradient fighting the main objective. It's basically a feedback controller, like a central bank nudging interest rates to hit an inflation target, sitting outside the learning problem.

In my toy it gets the busiest expert to about 16% with the highest load entropy of the three (3.87 bits out of a possible 4). DeepSeek reported it worked better than auxiliary losses at their scale, though they kept a tiny sequence-level balance loss as a safety net.

## Other design choices that matter

**Fine-grained experts.** DeepSeekMoE (January 2024) argued for many small experts rather than a few big ones: 256 routed experts with 8 active, rather than 8 experts with 2 active. More combinations means more specialized experts. Mixtral used 8; DeepSeek-V3 uses 256 plus one.

**Shared experts.** That "plus one" is an expert every token goes through, which handles common knowledge (grammar, frequent words) so the routed experts don't all have to duplicate it.

**Capacity and dropping.** On real hardware, each expert lives on a particular chip, and tokens must be shipped to it in an all-to-all communication step. If too many tokens want the same expert, you either drop the extras (they skip the layer) or wait. Load balance isn't just about using parameters well; it's about not leaving expensive GPUs idle while one is overloaded.

**What do experts specialize in?** Less than you'd hope, in human terms. Analyses of Mixtral found experts specialize more by syntax and token type (punctuation, code indentation, certain word pieces) than by topic like "biology" or "law". The "experts" are an engineering device, not a committee of specialists.

## Why I find this interesting beyond LLMs

The rich-get-richer dynamic shows up everywhere. In banking, a fraud model that only gets feedback on the cases it flags will get better at flagging those cases and blind to the rest. Recommender systems that only learn from what they recommend narrow over time. Any system where the model controls its own training data has this problem, and the two fixes above (a penalty in the objective, or an external controller) are the same two families of fixes you see in those settings too.

## What I take from this

**Sparsity buys capacity cheaply, but not free.** Total parameters cost memory and communication. MoE makes sense when you serve at scale on lots of chips, and is much less attractive on a single laptop GPU.

**Feedback loops need explicit counterweights.** Any time a learner chooses its own data, expect collapse and plan for balancing from day one.

**Prefer controllers to penalties when you can.** DeepSeek's bias trick separates "what's the best answer" from "keep the system healthy". I like that design principle a lot: don't make one objective do two jobs.

Next up: the other way to save cost. Not fewer parameters per token, but less *memory* per token, by not remembering everything.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l05_mixture_of_experts.py"><code>l05_mixture_of_experts.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Jacobs, R. A., Jordan, M. I., Nowlan, S. J., and Hinton, G. E. (1991). Adaptive mixtures of local experts. *Neural Computation*, 3(1), 79-87.
2. Shazeer, N., Mirhoseini, A., Maziarz, K., et al. (2017). Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. *ICLR 2017*.
3. Fedus, W., Zoph, B., and Shazeer, N. (2022). Switch Transformers: Scaling to trillion parameter models with simple and efficient sparsity. *JMLR*, 23(120), 1-39.
4. Jiang, A. Q., Sablayrolles, A., Roux, A., et al. (2024). Mixtral of experts. *arXiv:2401.04088*.
5. Dai, D., Deng, C., Zhao, C., et al. (2024). DeepSeekMoE: Towards ultimate expert specialization in mixture-of-experts language models. *arXiv:2401.06066*.
6. DeepSeek-AI (2024). DeepSeek-V3 technical report. *arXiv:2412.19437*.
7. Wang, L., Gao, H., Zhao, C., Sun, X., and Dai, D. (2024). Auxiliary-loss-free load balancing strategy for mixture-of-experts. *arXiv:2408.15664*.
8. Meta AI (2025). The Llama 4 herd. Blog post, April 5. Qwen Team (2025). Qwen3. Blog post, April 29.
