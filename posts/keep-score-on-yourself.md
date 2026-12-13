[category]: <> (Probability)
[date]: <> (2026/08/26)
[title]: <> (Proper Scoring Rules, Calibration and the Brier Score (Keep score on yourself))
[pandoc]: <> (--mathjax)

Everything in this series so far depends on one input: your probabilities. Your priors, your likelihood ratios, your "give or take". If your "90% sure" is really more like 60%, all the beautiful formulas are going to give you confident nonsense. Garbage in, Bayesian garbage out.

So how good are your probabilities? There's only one honest way to know. Write them down, and check later.

This post is about how to do that properly, and about a surprisingly deep idea underneath it: some ways of keeping score make you more honest, and some quietly reward you for lying.

## What "good" means: calibration

You're **well calibrated** if, out of all the things you call 70% likely, about 70% actually happen. Not each one, the whole group. A single prediction can't be calibrated or not: if you say 70% and it doesn't happen, you weren't necessarily wrong. You'd *expect* it not to happen 30% of the time. Calibration is a property of a track record.

Weather forecasters are famously good at this. Allan Murphy and Robert Winkler studied US forecasters back in the 1970s: when they said 30% chance of rain, it rained close to 30% of the time, and so on up the scale. Why are they so good? They make the same kind of forecast every single day, and find out the very next day whether they were right. Fast, clear, frequent feedback. Most of us never get that about our own predictions, and it shows.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="A calibration chart: the diagonal is perfect calibration, and an overconfident person falls below it at high confidence" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="200" y1="205" x2="400" y2="205" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="200" y1="205" x2="200" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="200" y1="205" x2="400" y2="25" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<path d="M300 115 L320 101 L340 92 L360 83 L380 76 L400 61" style="fill:none;stroke:var(--red);stroke-width:2"/>
<circle cx="300" cy="115" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="320" cy="101" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="340" cy="92" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="360" cy="83" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="380" cy="76" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="400" cy="61" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<text x="200" y="224" text-anchor="middle" font-size="11" font-weight="400">0%</text>
<text x="300" y="224" text-anchor="middle" font-size="11" font-weight="400">50%</text>
<text x="400" y="224" text-anchor="middle" font-size="11" font-weight="400">100%</text>
<text x="300" y="244" text-anchor="middle" font-size="12" font-weight="400">how sure you said you were</text>
<text x="190" y="209" text-anchor="end" font-size="11" font-weight="400">0%</text>
<text x="190" y="29" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="185" y="118" text-anchor="end" font-size="12" font-weight="400">how often</text>
<text x="185" y="134" text-anchor="end" font-size="12" font-weight="400">you were right</text>
<text x="410" y="30" text-anchor="start" font-size="12" font-weight="400">perfect</text>
<text x="410" y="66" text-anchor="start" font-size="12" font-weight="600">typical person:</text>
<text x="410" y="82" text-anchor="start" font-size="12" font-weight="400">says 90%, right 70%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Most of us sit under the diagonal: more sure than we have any right to be.</figcaption>
</figure>

That red line is roughly what research on overconfidence tends to find for ordinary people answering ordinary questions: at the top of the confidence range, people's stated certainty runs well ahead of their hit rate.

## A score: Brier

Glenn Brier, a meteorologist, came up with a simple scoring rule in 1950. For each prediction, take the gap between the probability you gave, $f_i$, and what actually happened, $o_i$ (1 if it happened, 0 if not), square it, and average:

$$\mathrm{BS} = \frac{1}{N} \sum_{i=1}^{N} (f_i - o_i)^2$$

Lower is better. Zero is perfect (you said 100% and it happened, or 0% and it didn't, every time). Saying 50% on everything gets you exactly 0.25, so that's the "I have no idea" baseline.

Try it. Say you made ten predictions at "90% sure" and six came true:

$$\mathrm{BS} = \frac{6 \times (0.9 - 1)^2 + 4 \times (0.9 - 0)^2}{10} = \frac{0.06 + 3.24}{10} = 0.33$$

That's *worse* than the person who shrugged and said 50% every time. If you'd said 60%, which was the truth, you'd have scored 0.24. Confident misses hurt a lot.

## Why squared? Proper scoring rules

Here's the deeper idea, and it's one of my favourite things in all of statistics.

Imagine you honestly believe something is 70% likely. You're about to report a number $f$, and you'll be scored. Under the Brier score, your *expected* penalty is:

$$\mathbb{E}[\text{penalty}] = 0.7\,(1-f)^2 + 0.3\,f^2$$

Take the derivative and set it to zero, and you get $f = 0.7$. Your best possible move is to report exactly what you believe. A scoring rule with this property is called **proper**. (Strictly proper, if the honest answer is the *only* best one.)

Now compare with a rule that seems perfectly reasonable: absolute error, $|f - o|$. Expected penalty: $0.7\,(1 - f) + 0.3\,f$. That's a straight line, and it's lowest at $f = 1$. So if you're scored by absolute error and you believe 70%, your best move is to *say 100%*. The rule rewards exaggeration.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Expected penalty against the probability you report when the truth is 70 percent: Brier and log scores are lowest at 70 percent, absolute error is lowest at 100 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="190" x2="540" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="190" x2="80" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="80" y="209" text-anchor="middle" font-size="11" font-weight="400">0%</text>
<line x1="195" y1="190" x2="195" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="195" y="209" text-anchor="middle" font-size="11" font-weight="400">25%</text>
<line x1="310" y1="190" x2="310" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="310" y="209" text-anchor="middle" font-size="11" font-weight="400">50%</text>
<line x1="402" y1="190" x2="402" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="402" y="209" text-anchor="middle" font-size="11" font-weight="400">70%</text>
<line x1="540" y1="190" x2="540" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="209" text-anchor="middle" font-size="11" font-weight="400">100%</text>
<text x="310" y="227" text-anchor="middle" font-size="12" font-weight="400">the probability you report (truth is 70%)</text>
<line x1="80" y1="20" x2="80" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="190" x2="80" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="194" text-anchor="end" font-size="11" font-weight="400">low</text>
<line x1="75" y1="28.1" x2="80" y2="28.1" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="32.1" text-anchor="end" font-size="11" font-weight="400">high</text>
<text x="0" y="0" transform="translate(36 105) rotate(-90)" text-anchor="middle" font-size="12">expected penalty</text>
<line x1="402" y1="20" x2="402" y2="190" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
<path d="M80 28.1L82.3 30.4L84.6 32.6L86.9 34.9L89.2 37.1L91.5 39.3L93.8 41.5L96.1 43.7L98.4 45.9L100.7 48L103 50.1L105.3 52.3L107.6 54.4L109.9 56.4L112.2 58.5L114.5 60.6L116.8 62.6L119.1 64.6L121.4 66.6L123.7 68.6L126 70.6L128.3 72.5L130.6 74.5L132.9 76.4L135.2 78.3L137.5 80.2L139.8 82.1L142.1 83.9L144.4 85.8L146.7 87.6L149 89.4L151.3 91.2L153.6 93L155.9 94.7L158.2 96.5L160.5 98.2L162.8 99.9L165.1 101.6L167.4 103.3L169.7 105L172 106.6L174.3 108.2L176.6 109.9L178.9 111.5L181.2 113L183.5 114.6L185.8 116.2L188.1 117.7L190.4 119.2L192.7 120.7L195 122.2L197.3 123.7L199.6 125.1L201.9 126.6L204.2 128L206.5 129.4L208.8 130.8L211.1 132.2L213.4 133.5L215.7 134.9L218 136.2L220.3 137.5L222.6 138.8L224.9 140.1L227.2 141.3L229.5 142.6L231.8 143.8L234.1 145L236.4 146.2L238.7 147.4L241 148.6L243.3 149.7L245.6 150.8L247.9 152L250.2 153.1L252.5 154.1L254.8 155.2L257.1 156.3L259.4 157.3L261.7 158.3L264 159.3L266.3 160.3L268.6 161.3L270.9 162.2L273.2 163.2L275.5 164.1L277.8 165L280.1 165.9L282.4 166.8L284.7 167.6L287 168.5L289.3 169.3L291.6 170.1L293.9 170.9L296.2 171.7L298.5 172.4L300.8 173.2L303.1 173.9L305.4 174.6L307.7 175.3L310 176L312.3 176.7L314.6 177.3L316.9 177.9L319.2 178.6L321.5 179.2L323.8 179.7L326.1 180.3L328.4 180.9L330.7 181.4L333 181.9L335.3 182.4L337.6 182.9L339.9 183.4L342.2 183.8L344.5 184.3L346.8 184.7L349.1 185.1L351.4 185.5L353.7 185.9L356 186.2L358.3 186.6L360.6 186.9L362.9 187.2L365.2 187.5L367.5 187.8L369.8 188L372.1 188.3L374.4 188.5L376.7 188.7L379 188.9L381.3 189.1L383.6 189.2L385.9 189.4L388.2 189.5L390.5 189.6L392.8 189.7L395.1 189.8L397.4 189.9L399.7 189.9L402 190L404.3 190L406.6 190L408.9 190L411.2 190L413.5 189.9L415.8 189.8L418.1 189.8L420.4 189.7L422.7 189.6L425 189.4L427.3 189.3L429.6 189.1L431.9 189L434.2 188.8L436.5 188.6L438.8 188.3L441.1 188.1L443.4 187.8L445.7 187.6L448 187.3L450.3 187L452.6 186.7L454.9 186.3L457.2 186L459.5 185.6L461.8 185.2L464.1 184.8L466.4 184.4L468.7 184L471 183.5L473.3 183.1L475.6 182.6L477.9 182.1L480.2 181.6L482.5 181L484.8 180.5L487.1 179.9L489.4 179.4L491.7 178.8L494 178.1L496.3 177.5L498.6 176.9L500.9 176.2L503.2 175.5L505.5 174.9L507.8 174.1L510.1 173.4L512.4 172.7L514.7 171.9L517 171.2L519.3 170.4L521.6 169.6L523.9 168.7L526.2 167.9L528.5 167.1L530.8 166.2L533.1 165.3L535.4 164.4L537.7 163.5L540 162.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 28.1L82.3 39.4L84.6 48.7L86.9 56.6L89.2 63.4L91.5 69.4L93.8 74.8L96.1 79.7L98.4 84.1L100.7 88.2L103 92L105.3 95.5L107.6 98.7L109.9 101.8L112.2 104.7L114.5 107.4L116.8 110L119.1 112.4L121.4 114.8L123.7 117L126 119.1L128.3 121.2L130.6 123.1L132.9 125L135.2 126.8L137.5 128.5L139.8 130.1L142.1 131.8L144.4 133.3L146.7 134.8L149 136.2L151.3 137.6L153.6 139L155.9 140.3L158.2 141.6L160.5 142.8L162.8 144L165.1 145.2L167.4 146.3L169.7 147.5L172 148.5L174.3 149.6L176.6 150.6L178.9 151.6L181.2 152.6L183.5 153.5L185.8 154.5L188.1 155.4L190.4 156.2L192.7 157.1L195 157.9L197.3 158.8L199.6 159.6L201.9 160.4L204.2 161.1L206.5 161.9L208.8 162.6L211.1 163.3L213.4 164.1L215.7 164.7L218 165.4L220.3 166.1L222.6 166.7L224.9 167.4L227.2 168L229.5 168.6L231.8 169.2L234.1 169.8L236.4 170.4L238.7 170.9L241 171.5L243.3 172L245.6 172.5L247.9 173.1L250.2 173.6L252.5 174.1L254.8 174.6L257.1 175L259.4 175.5L261.7 176L264 176.4L266.3 176.9L268.6 177.3L270.9 177.7L273.2 178.2L275.5 178.6L277.8 179L280.1 179.4L282.4 179.7L284.7 180.1L287 180.5L289.3 180.8L291.6 181.2L293.9 181.5L296.2 181.9L298.5 182.2L300.8 182.5L303.1 182.9L305.4 183.2L307.7 183.5L310 183.8L312.3 184L314.6 184.3L316.9 184.6L319.2 184.9L321.5 185.1L323.8 185.4L326.1 185.6L328.4 185.9L330.7 186.1L333 186.3L335.3 186.5L337.6 186.8L339.9 187L342.2 187.2L344.5 187.4L346.8 187.6L349.1 187.7L351.4 187.9L353.7 188.1L356 188.2L358.3 188.4L360.6 188.5L362.9 188.7L365.2 188.8L367.5 188.9L369.8 189.1L372.1 189.2L374.4 189.3L376.7 189.4L379 189.5L381.3 189.6L383.6 189.6L385.9 189.7L388.2 189.8L390.5 189.8L392.8 189.9L395.1 189.9L397.4 189.9L399.7 190L402 190L404.3 190L406.6 190L408.9 190L411.2 190L413.5 190L415.8 189.9L418.1 189.9L420.4 189.8L422.7 189.8L425 189.7L427.3 189.6L429.6 189.5L431.9 189.4L434.2 189.3L436.5 189.2L438.8 189.1L441.1 188.9L443.4 188.7L445.7 188.6L448 188.4L450.3 188.2L452.6 188L454.9 187.7L457.2 187.5L459.5 187.2L461.8 187L464.1 186.7L466.4 186.4L468.7 186L471 185.7L473.3 185.3L475.6 184.9L477.9 184.5L480.2 184.1L482.5 183.6L484.8 183.1L487.1 182.6L489.4 182L491.7 181.4L494 180.8L496.3 180.1L498.6 179.4L500.9 178.6L503.2 177.8L505.5 176.9L507.8 176L510.1 175L512.4 173.9L514.7 172.7L517 171.4L519.3 170L521.6 168.5L523.9 166.8L526.2 164.9L528.5 162.9L530.8 160.5L533.1 157.8L535.4 154.6L537.7 150.9L540 146.2" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<path d="M80 28.1L82.3 28.9L84.6 29.7L86.9 30.5L89.2 31.3L91.5 32.1L93.8 33L96.1 33.8L98.4 34.6L100.7 35.4L103 36.2L105.3 37L107.6 37.8L109.9 38.6L112.2 39.4L114.5 40.2L116.8 41L119.1 41.9L121.4 42.7L123.7 43.5L126 44.3L128.3 45.1L130.6 45.9L132.9 46.7L135.2 47.5L137.5 48.3L139.8 49.1L142.1 50L144.4 50.8L146.7 51.6L149 52.4L151.3 53.2L153.6 54L155.9 54.8L158.2 55.6L160.5 56.4L162.8 57.2L165.1 58L167.4 58.9L169.7 59.7L172 60.5L174.3 61.3L176.6 62.1L178.9 62.9L181.2 63.7L183.5 64.5L185.8 65.3L188.1 66.1L190.4 67L192.7 67.8L195 68.6L197.3 69.4L199.6 70.2L201.9 71L204.2 71.8L206.5 72.6L208.8 73.4L211.1 74.2L213.4 75L215.7 75.9L218 76.7L220.3 77.5L222.6 78.3L224.9 79.1L227.2 79.9L229.5 80.7L231.8 81.5L234.1 82.3L236.4 83.1L238.7 84L241 84.8L243.3 85.6L245.6 86.4L247.9 87.2L250.2 88L252.5 88.8L254.8 89.6L257.1 90.4L259.4 91.2L261.7 92L264 92.9L266.3 93.7L268.6 94.5L270.9 95.3L273.2 96.1L275.5 96.9L277.8 97.7L280.1 98.5L282.4 99.3L284.7 100.1L287 101L289.3 101.8L291.6 102.6L293.9 103.4L296.2 104.2L298.5 105L300.8 105.8L303.1 106.6L305.4 107.4L307.7 108.2L310 109L312.3 109.9L314.6 110.7L316.9 111.5L319.2 112.3L321.5 113.1L323.8 113.9L326.1 114.7L328.4 115.5L330.7 116.3L333 117.1L335.3 118L337.6 118.8L339.9 119.6L342.2 120.4L344.5 121.2L346.8 122L349.1 122.8L351.4 123.6L353.7 124.4L356 125.2L358.3 126L360.6 126.9L362.9 127.7L365.2 128.5L367.5 129.3L369.8 130.1L372.1 130.9L374.4 131.7L376.7 132.5L379 133.3L381.3 134.1L383.6 135L385.9 135.8L388.2 136.6L390.5 137.4L392.8 138.2L395.1 139L397.4 139.8L399.7 140.6L402 141.4L404.3 142.2L406.6 143L408.9 143.9L411.2 144.7L413.5 145.5L415.8 146.3L418.1 147.1L420.4 147.9L422.7 148.7L425 149.5L427.3 150.3L429.6 151.1L431.9 152L434.2 152.8L436.5 153.6L438.8 154.4L441.1 155.2L443.4 156L445.7 156.8L448 157.6L450.3 158.4L452.6 159.2L454.9 160L457.2 160.9L459.5 161.7L461.8 162.5L464.1 163.3L466.4 164.1L468.7 164.9L471 165.7L473.3 166.5L475.6 167.3L477.9 168.1L480.2 169L482.5 169.8L484.8 170.6L487.1 171.4L489.4 172.2L491.7 173L494 173.8L496.3 174.6L498.6 175.4L500.9 176.2L503.2 177L505.5 177.9L507.8 178.7L510.1 179.5L512.4 180.3L514.7 181.1L517 181.9L519.3 182.7L521.6 183.5L523.9 184.3L526.2 185.1L528.5 186L530.8 186.8L533.1 187.6L535.4 188.4L537.7 189.2L540 190" style="fill:none;stroke:var(--red);stroke-width:2.5" stroke-dasharray="7 4"/>
<circle cx="402" cy="190" r="5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<circle cx="530.8" cy="190" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<line x1="60" y1="252" x2="82" y2="252" style="stroke:var(--blue);stroke-width:3"/><text x="88" y="256" text-anchor="start" font-size="12" font-weight="400">Brier (proper)</text>
<line x1="220" y1="252" x2="242" y2="252" style="stroke:var(--green);stroke-width:3"/><text x="248" y="256" text-anchor="start" font-size="12" font-weight="400">log score (proper)</text>
<line x1="400" y1="252" x2="422" y2="252" style="stroke:var(--red);stroke-width:3" stroke-dasharray="7 4"/><text x="428" y="256" text-anchor="start" font-size="12" font-weight="400">absolute error (not proper)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">With a proper score, your best move is to report what you really believe. Absolute error rewards exaggerating toward 0% or 100%. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/19_scoring_rules.py">See the code</a></figcaption>
</figure>

This isn't just a math curiosity. Many real incentive systems are improper. Pundits are rewarded for bold calls, because "I said it would happen!" makes headlines and a 70% forecast doesn't. Job interviews often reward confident answers over calibrated ones. If you're surrounded by improper scoring, you'll drift toward overconfidence, and it'll feel like being decisive.

Tilmann Gneiting and Adrian Raftery wrote the definitive modern survey of proper scoring rules in 2007, if you want the full theory.

## The log score

The other famous proper rule is the **log score**: if the thing happened, your penalty is $-\log f$; if it didn't, $-\log(1-f)$. It's the one information theorists like, because it measures surprise in bits.

The log score has a sharp edge: if you said 0% and the thing happened, your penalty is infinite. One "impossible" event that happens wipes you out forever. Remember Cromwell's rule from the log-odds post, never say 0 or 100? The log score enforces it brutally.

## Calibration isn't everything: resolution

Here's a trap. Suppose it rains on 30% of days in your city. A forecaster who says "30%" every single day is *perfectly calibrated*. When they say 30%, it rains 30% of the time! But they're useless. They never tell you anything about a specific day.

Murphy showed in 1973 that the Brier score splits neatly into three parts:

$$\mathrm{BS} = \underbrace{\text{reliability}}_{\text{calibration error}} - \underbrace{\text{resolution}}_{\text{how much you discriminate}} + \underbrace{\text{uncertainty}}_{\text{how hard the questions are}}$$

**Reliability** is how far your stated probabilities are from the actual frequencies (smaller is better). **Resolution** is how much your forecasts vary in useful ways, saying 90% on days that really are rainy and 10% on days that aren't (bigger is better). **Uncertainty** is just about the questions, nothing you can control.

So you want both: be calibrated, *and* be bold where you have real reason to be. The "always 30%" forecaster nails reliability and gets zero resolution. The overconfident person might have great resolution and terrible reliability.

## Superforecasters

The most famous modern work on this is Philip Tetlock's. In the 2010s his team ran the Good Judgment Project as part of a large forecasting tournament funded by the US intelligence research agency IARPA. Thousands of ordinary volunteers forecast real geopolitical questions, and everyone was scored with Brier scores.

A small group, the "superforecasters", were consistently and remarkably accurate, beating many professionals. And what made them good wasn't genius or secret information. It was habits: starting from base rates, updating in small steps, thinking in fine-grained probabilities (they'd distinguish 65% from 70%), and keeping score. The book *Superforecasting*, with Dan Gardner, is a great read.

## How to start (it takes five minutes)

1. Open a note on your phone.
2. Write predictions about your own life with a probability and a date. "I'll finish the report by Friday: 80%." "She'll say yes to the proposal: 60%." "This task will take under two hours: 70%."
3. When the date passes, mark it 1 or 0.
4. After 30 or so, group them. How did your 80%s do? Compute your Brier score if you like.

The first time, I'd expect you to find what almost everyone finds: your 90s behave more like 70s. And then something nice happens. You start to *feel* the difference between 70 and 90 before you write the number down.

## It's not only about being less sure

Calibration cuts both ways. Some people are underconfident: their "maybe, 50-50" things happen 85% of the time. If that's you, the scorecard will show it, and you get to trust yourself more, with data to back it up. I've seen this especially in people who are anxious about being wrong.

## Habit

One prediction a day, with a number, written down. That's the habit. Everything else in this series gets better when your numbers actually mean something.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/19_scoring_rules.py"><code>19_scoring_rules.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review*, 78(1), 1-3.
2. Murphy, A. H. (1973). A new vector partition of the probability score. *Journal of Applied Meteorology*, 12(4), 595-600.
3. Murphy, A. H., and Winkler, R. L. (1977). Reliability of subjective probability forecasts of precipitation and temperature. *Journal of the Royal Statistical Society, Series C*, 26(1), 41-47.
4. Gneiting, T., and Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association*, 102(477), 359-378.
5. Tetlock, P. E., and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown.
