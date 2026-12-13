[category]: <> (Probability)
[date]: <> (2025/10/06)
[title]: <> (Conditional Dependence and Double-Counted Evidence (Ten people told me. Or was it one?))
[pandoc]: <> (--mathjax)

A few posts back, when I showed you how evidence adds up in log-odds, I promised to come back to the catch. Here it is, and honestly I think it might be the single most practically important post in this series.

Adding up evidence only works when the pieces are **independent**. When they're not, you count the same thing twice. Or ten times. And in the age of group chats, reposts and news aggregators, I'd say this is the most common thinking error out there. Smart people make it all the time, because it doesn't feel like an error. It feels like being well-informed.

## What the math says

For two pieces of evidence, the correct combined likelihood ratio comes from the chain rule of probability:

$$\mathrm{LR}(E_1, E_2) = \mathrm{LR}(E_1) \times \mathrm{LR}(E_2 \mid E_1)$$

Look carefully at that second factor. It's not the strength of $E_2$ on its own. It's the strength of $E_2$ *given that you already know* $E_1$. Written out:

$$\mathrm{LR}(E_2 \mid E_1) = \frac{P(E_2 \mid E_1, H)}{P(E_2 \mid E_1, \neg H)}$$

If the second source is just repeating the first, then once you know what the first said, hearing the second is practically guaranteed whether $H$ is true or not. Both top and bottom are near 1. The factor is 1. The second source adds nothing.

Only when the pieces are **conditionally independent given the hypothesis** do you get to just multiply the individual ratios. That's the assumption hiding inside every "naive" Bayes calculation, including the spam filter I mentioned earlier. It's called naive for a reason.

## A restaurant example

Three friends tell you a new restaurant is great, and each recommendation alone is worth an LR of about 4.

- If they each went there separately, on different nights: $4 \times 4 \times 4 = 64$. Strong.
- If two of them are just repeating what the first one said: $4 \times 1 \times 1 = 4$. Weak.

Sixteen times less evidence. Same number of voices.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Left: three independent sources each reach you directly. Right: one source feeds three repeaters who then reach you" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="18" text-anchor="middle" font-size="13" font-weight="600">Independent</text>
<text x="450" y="18" text-anchor="middle" font-size="13" font-weight="600">One source, repeated</text>
<rect x="20" y="32" width="76" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="58" y="55" text-anchor="middle" font-size="14" font-weight="600">A</text>
<rect x="112" y="32" width="76" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="150" y="55" text-anchor="middle" font-size="14" font-weight="600">B</text>
<rect x="204" y="32" width="76" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="242" y="55" text-anchor="middle" font-size="14" font-weight="600">C</text>
<line x1="58" y1="68" x2="130" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="150" y1="68" x2="150" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="242" y1="68" x2="170" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="100" y="162" width="100" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="187" text-anchor="middle" font-size="14" font-weight="600">You</text>
<text x="150" y="222" text-anchor="middle" font-size="13" font-weight="400">LR = 4 × 4 × 4 = 64</text>
<rect x="412" y="32" width="76" height="32" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="450" y="53" text-anchor="middle" font-size="14" font-weight="600">A</text>
<line x1="430" y1="64" x2="362" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="450" y1="64" x2="450" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="470" y1="64" x2="538" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="320" y="98" width="76" height="32" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="358" y="119" text-anchor="middle" font-size="14" font-weight="600">B</text>
<rect x="412" y="98" width="76" height="32" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="450" y="119" text-anchor="middle" font-size="14" font-weight="600">C</text>
<rect x="504" y="98" width="76" height="32" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="542" y="119" text-anchor="middle" font-size="14" font-weight="600">D</text>
<line x1="362" y1="130" x2="432" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="450" y1="130" x2="450" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="538" y1="130" x2="468" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="400" y="162" width="100" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="450" y="187" text-anchor="middle" font-size="14" font-weight="600">You</text>
<text x="450" y="222" text-anchor="middle" font-size="13" font-weight="400">LR = 4 × 1 × 1 = 4</text>
<line x1="300" y1="10" x2="300" y2="225" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Three voices on both sides. Only the left side is three pieces of evidence.</figcaption>
</figure>

Real life is usually in between. Your friends didn't all just copy each other, but they read the same food blogger, they have similar taste, and one of them probably mentioned it in the group chat before the others went. Partial overlap.

## How much is partial overlap worth?

Here's a formula I find super useful, borrowed from survey statistics (Leslie Kish called the idea a "design effect"). If you have $n$ sources, and any two of them are correlated with strength $\rho$ (0 means fully independent, 1 means identical), then they're worth about this many independent sources:

$$n_{\text{eff}} = \frac{n}{1 + (n-1)\rho}$$

Now watch what happens as $n$ grows. The formula approaches $1/\rho$ and never goes past it:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Effective number of independent sources against the number of sources, for different amounts of overlap between them" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="200" x2="520" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="200" x2="80" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="80" y="219" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="172.6" y1="200" x2="172.6" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="172.6" y="219" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="288.4" y1="200" x2="288.4" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="288.4" y="219" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="404.2" y1="200" x2="404.2" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="404.2" y="219" text-anchor="middle" font-size="11" font-weight="400">15</text>
<line x1="520" y1="200" x2="520" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="520" y="219" text-anchor="middle" font-size="11" font-weight="400">20</text>
<text x="300" y="237" text-anchor="middle" font-size="12" font-weight="400">number of sources you heard from</text>
<line x1="80" y1="20" x2="80" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="200" x2="80" y2="200" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="204" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="75" y1="155" x2="80" y2="155" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="159" text-anchor="end" font-size="11" font-weight="400">5</text>
<line x1="75" y1="110" x2="80" y2="110" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="114" text-anchor="end" font-size="11" font-weight="400">10</text>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">20</text>
<text x="0" y="0" transform="translate(36 110) rotate(-90)" text-anchor="middle" font-size="12">worth this many independent ones</text>
<path d="M80 191L82.2 190.1L84.4 189.3L86.6 188.4L88.8 187.6L91 186.7L93.2 185.9L95.4 185L97.6 184.2L99.8 183.3L102 182.5L104.2 181.6L106.4 180.7L108.6 179.9L110.8 179L113 178.2L115.2 177.3L117.4 176.5L119.6 175.6L121.8 174.8L124 173.9L126.2 173L128.4 172.2L130.6 171.3L132.8 170.5L135 169.6L137.2 168.8L139.4 167.9L141.6 167.1L143.8 166.2L146 165.4L148.2 164.5L150.4 163.6L152.6 162.8L154.8 161.9L157 161.1L159.2 160.2L161.4 159.4L163.6 158.5L165.8 157.7L168 156.8L170.2 155.9L172.4 155.1L174.6 154.2L176.8 153.4L179 152.5L181.2 151.7L183.4 150.8L185.6 150L187.8 149.1L190 148.3L192.2 147.4L194.4 146.5L196.6 145.7L198.8 144.8L201 144L203.2 143.1L205.4 142.3L207.6 141.4L209.8 140.6L212 139.7L214.2 138.8L216.4 138L218.6 137.1L220.8 136.3L223 135.4L225.2 134.6L227.4 133.7L229.6 132.9L231.8 132L234 131.2L236.2 130.3L238.4 129.4L240.6 128.6L242.8 127.7L245 126.9L247.2 126L249.4 125.2L251.6 124.3L253.8 123.5L256 122.6L258.2 121.7L260.4 120.9L262.6 120L264.8 119.2L267 118.3L269.2 117.5L271.4 116.6L273.6 115.8L275.8 114.9L278 114.1L280.2 113.2L282.4 112.3L284.6 111.5L286.8 110.6L289 109.8L291.2 108.9L293.4 108.1L295.6 107.2L297.8 106.4L300 105.5L302.2 104.6L304.4 103.8L306.6 102.9L308.8 102.1L311 101.2L313.2 100.4L315.4 99.5L317.6 98.7L319.8 97.8L322 97L324.2 96.1L326.4 95.2L328.6 94.4L330.8 93.5L333 92.7L335.2 91.8L337.4 91L339.6 90.1L341.8 89.3L344 88.4L346.2 87.5L348.4 86.7L350.6 85.8L352.8 85L355 84.1L357.2 83.3L359.4 82.4L361.6 81.6L363.8 80.7L366 79.9L368.2 79L370.4 78.1L372.6 77.3L374.8 76.4L377 75.6L379.2 74.7L381.4 73.9L383.6 73L385.8 72.2L388 71.3L390.2 70.4L392.4 69.6L394.6 68.7L396.8 67.9L399 67L401.2 66.2L403.4 65.3L405.6 64.5L407.8 63.6L410 62.8L412.2 61.9L414.4 61L416.6 60.2L418.8 59.3L421 58.5L423.2 57.6L425.4 56.8L427.6 55.9L429.8 55.1L432 54.2L434.2 53.3L436.4 52.5L438.6 51.6L440.8 50.8L443 49.9L445.2 49.1L447.4 48.2L449.6 47.4L451.8 46.5L454 45.7L456.2 44.8L458.4 43.9L460.6 43.1L462.8 42.2L465 41.4L467.2 40.5L469.4 39.7L471.6 38.8L473.8 38L476 37.1L478.2 36.2L480.4 35.4L482.6 34.5L484.8 33.7L487 32.8L489.2 32L491.4 31.1L493.6 30.3L495.8 29.4L498 28.6L500.2 27.7L502.4 26.8L504.6 26L506.8 25.1L509 24.3L511.2 23.4L513.4 22.6L515.6 21.7L517.8 20.9L520 20" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><path d="M80 191L82.2 190.2L84.4 189.5L86.6 188.8L88.8 188L91 187.3L93.2 186.6L95.4 185.9L97.6 185.3L99.8 184.6L102 184L104.2 183.3L106.4 182.7L108.6 182.1L110.8 181.5L113 180.9L115.2 180.3L117.4 179.7L119.6 179.2L121.8 178.6L124 178.1L126.2 177.5L128.4 177L130.6 176.5L132.8 176L135 175.5L137.2 175L139.4 174.5L141.6 174L143.8 173.5L146 173L148.2 172.6L150.4 172.1L152.6 171.7L154.8 171.2L157 170.8L159.2 170.4L161.4 169.9L163.6 169.5L165.8 169.1L168 168.7L170.2 168.3L172.4 167.9L174.6 167.5L176.8 167.1L179 166.7L181.2 166.4L183.4 166L185.6 165.6L187.8 165.3L190 164.9L192.2 164.6L194.4 164.2L196.6 163.9L198.8 163.5L201 163.2L203.2 162.9L205.4 162.5L207.6 162.2L209.8 161.9L212 161.6L214.2 161.3L216.4 161L218.6 160.7L220.8 160.4L223 160.1L225.2 159.8L227.4 159.5L229.6 159.2L231.8 158.9L234 158.6L236.2 158.4L238.4 158.1L240.6 157.8L242.8 157.6L245 157.3L247.2 157L249.4 156.8L251.6 156.5L253.8 156.3L256 156L258.2 155.8L260.4 155.5L262.6 155.3L264.8 155.1L267 154.8L269.2 154.6L271.4 154.3L273.6 154.1L275.8 153.9L278 153.7L280.2 153.4L282.4 153.2L284.6 153L286.8 152.8L289 152.6L291.2 152.4L293.4 152.2L295.6 151.9L297.8 151.7L300 151.5L302.2 151.3L304.4 151.1L306.6 150.9L308.8 150.7L311 150.6L313.2 150.4L315.4 150.2L317.6 150L319.8 149.8L322 149.6L324.2 149.4L326.4 149.2L328.6 149.1L330.8 148.9L333 148.7L335.2 148.5L337.4 148.4L339.6 148.2L341.8 148L344 147.9L346.2 147.7L348.4 147.5L350.6 147.4L352.8 147.2L355 147L357.2 146.9L359.4 146.7L361.6 146.6L363.8 146.4L366 146.2L368.2 146.1L370.4 145.9L372.6 145.8L374.8 145.6L377 145.5L379.2 145.3L381.4 145.2L383.6 145L385.8 144.9L388 144.8L390.2 144.6L392.4 144.5L394.6 144.3L396.8 144.2L399 144.1L401.2 143.9L403.4 143.8L405.6 143.7L407.8 143.5L410 143.4L412.2 143.3L414.4 143.1L416.6 143L418.8 142.9L421 142.8L423.2 142.6L425.4 142.5L427.6 142.4L429.8 142.3L432 142.1L434.2 142L436.4 141.9L438.6 141.8L440.8 141.7L443 141.5L445.2 141.4L447.4 141.3L449.6 141.2L451.8 141.1L454 141L456.2 140.9L458.4 140.8L460.6 140.6L462.8 140.5L465 140.4L467.2 140.3L469.4 140.2L471.6 140.1L473.8 140L476 139.9L478.2 139.8L480.4 139.7L482.6 139.6L484.8 139.5L487 139.4L489.2 139.3L491.4 139.2L493.6 139.1L495.8 139L498 138.9L500.2 138.8L502.4 138.7L504.6 138.6L506.8 138.5L509 138.4L511.2 138.3L513.4 138.2L515.6 138.1L517.8 138L520 137.9" style="fill:none;stroke:var(--green);stroke-width:2.5"/><path d="M80 191L82.2 190.4L84.4 189.9L86.6 189.3L88.8 188.9L91 188.4L93.2 187.9L95.4 187.5L97.6 187.1L99.8 186.7L102 186.3L104.2 186L106.4 185.6L108.6 185.3L110.8 185L113 184.7L115.2 184.4L117.4 184.1L119.6 183.9L121.8 183.6L124 183.4L126.2 183.1L128.4 182.9L130.6 182.7L132.8 182.5L135 182.3L137.2 182.1L139.4 181.9L141.6 181.7L143.8 181.5L146 181.3L148.2 181.1L150.4 181L152.6 180.8L154.8 180.7L157 180.5L159.2 180.4L161.4 180.2L163.6 180.1L165.8 179.9L168 179.8L170.2 179.7L172.4 179.6L174.6 179.4L176.8 179.3L179 179.2L181.2 179.1L183.4 179L185.6 178.9L187.8 178.8L190 178.7L192.2 178.6L194.4 178.5L196.6 178.4L198.8 178.3L201 178.2L203.2 178.1L205.4 178L207.6 177.9L209.8 177.8L212 177.7L214.2 177.7L216.4 177.6L218.6 177.5L220.8 177.4L223 177.4L225.2 177.3L227.4 177.2L229.6 177.1L231.8 177.1L234 177L236.2 176.9L238.4 176.9L240.6 176.8L242.8 176.8L245 176.7L247.2 176.6L249.4 176.6L251.6 176.5L253.8 176.5L256 176.4L258.2 176.3L260.4 176.3L262.6 176.2L264.8 176.2L267 176.1L269.2 176.1L271.4 176L273.6 176L275.8 175.9L278 175.9L280.2 175.8L282.4 175.8L284.6 175.8L286.8 175.7L289 175.7L291.2 175.6L293.4 175.6L295.6 175.5L297.8 175.5L300 175.5L302.2 175.4L304.4 175.4L306.6 175.3L308.8 175.3L311 175.3L313.2 175.2L315.4 175.2L317.6 175.1L319.8 175.1L322 175.1L324.2 175L326.4 175L328.6 175L330.8 174.9L333 174.9L335.2 174.9L337.4 174.8L339.6 174.8L341.8 174.8L344 174.8L346.2 174.7L348.4 174.7L350.6 174.7L352.8 174.6L355 174.6L357.2 174.6L359.4 174.5L361.6 174.5L363.8 174.5L366 174.5L368.2 174.4L370.4 174.4L372.6 174.4L374.8 174.4L377 174.3L379.2 174.3L381.4 174.3L383.6 174.3L385.8 174.2L388 174.2L390.2 174.2L392.4 174.2L394.6 174.1L396.8 174.1L399 174.1L401.2 174.1L403.4 174L405.6 174L407.8 174L410 174L412.2 174L414.4 173.9L416.6 173.9L418.8 173.9L421 173.9L423.2 173.9L425.4 173.8L427.6 173.8L429.8 173.8L432 173.8L434.2 173.8L436.4 173.7L438.6 173.7L440.8 173.7L443 173.7L445.2 173.7L447.4 173.6L449.6 173.6L451.8 173.6L454 173.6L456.2 173.6L458.4 173.6L460.6 173.5L462.8 173.5L465 173.5L467.2 173.5L469.4 173.5L471.6 173.5L473.8 173.4L476 173.4L478.2 173.4L480.4 173.4L482.6 173.4L484.8 173.4L487 173.3L489.2 173.3L491.4 173.3L493.6 173.3L495.8 173.3L498 173.3L500.2 173.3L502.4 173.2L504.6 173.2L506.8 173.2L509 173.2L511.2 173.2L513.4 173.2L515.6 173.2L517.8 173.1L520 173.1" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/><path d="M80 191L82.2 190.7L84.4 190.4L86.6 190.1L88.8 189.9L91 189.7L93.2 189.5L95.4 189.3L97.6 189.1L99.8 189L102 188.8L104.2 188.7L106.4 188.6L108.6 188.4L110.8 188.3L113 188.2L115.2 188.1L117.4 188L119.6 188L121.8 187.9L124 187.8L126.2 187.7L128.4 187.7L130.6 187.6L132.8 187.5L135 187.5L137.2 187.4L139.4 187.4L141.6 187.3L143.8 187.3L146 187.2L148.2 187.2L150.4 187.1L152.6 187.1L154.8 187L157 187L159.2 187L161.4 186.9L163.6 186.9L165.8 186.9L168 186.8L170.2 186.8L172.4 186.8L174.6 186.7L176.8 186.7L179 186.7L181.2 186.7L183.4 186.6L185.6 186.6L187.8 186.6L190 186.6L192.2 186.5L194.4 186.5L196.6 186.5L198.8 186.5L201 186.5L203.2 186.4L205.4 186.4L207.6 186.4L209.8 186.4L212 186.4L214.2 186.3L216.4 186.3L218.6 186.3L220.8 186.3L223 186.3L225.2 186.3L227.4 186.2L229.6 186.2L231.8 186.2L234 186.2L236.2 186.2L238.4 186.2L240.6 186.2L242.8 186.1L245 186.1L247.2 186.1L249.4 186.1L251.6 186.1L253.8 186.1L256 186.1L258.2 186.1L260.4 186.1L262.6 186L264.8 186L267 186L269.2 186L271.4 186L273.6 186L275.8 186L278 186L280.2 186L282.4 186L284.6 186L286.8 185.9L289 185.9L291.2 185.9L293.4 185.9L295.6 185.9L297.8 185.9L300 185.9L302.2 185.9L304.4 185.9L306.6 185.9L308.8 185.9L311 185.9L313.2 185.9L315.4 185.8L317.6 185.8L319.8 185.8L322 185.8L324.2 185.8L326.4 185.8L328.6 185.8L330.8 185.8L333 185.8L335.2 185.8L337.4 185.8L339.6 185.8L341.8 185.8L344 185.8L346.2 185.8L348.4 185.8L350.6 185.7L352.8 185.7L355 185.7L357.2 185.7L359.4 185.7L361.6 185.7L363.8 185.7L366 185.7L368.2 185.7L370.4 185.7L372.6 185.7L374.8 185.7L377 185.7L379.2 185.7L381.4 185.7L383.6 185.7L385.8 185.7L388 185.7L390.2 185.7L392.4 185.7L394.6 185.7L396.8 185.7L399 185.6L401.2 185.6L403.4 185.6L405.6 185.6L407.8 185.6L410 185.6L412.2 185.6L414.4 185.6L416.6 185.6L418.8 185.6L421 185.6L423.2 185.6L425.4 185.6L427.6 185.6L429.8 185.6L432 185.6L434.2 185.6L436.4 185.6L438.6 185.6L440.8 185.6L443 185.6L445.2 185.6L447.4 185.6L449.6 185.6L451.8 185.6L454 185.6L456.2 185.6L458.4 185.6L460.6 185.6L462.8 185.5L465 185.5L467.2 185.5L469.4 185.5L471.6 185.5L473.8 185.5L476 185.5L478.2 185.5L480.4 185.5L482.6 185.5L484.8 185.5L487 185.5L489.2 185.5L491.4 185.5L493.6 185.5L495.8 185.5L498 185.5L500.2 185.5L502.4 185.5L504.6 185.5L506.8 185.5L509 185.5L511.2 185.5L513.4 185.5L515.6 185.5L517.8 185.5L520 185.5" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<line x1="100" y1="32" x2="122" y2="32" style="stroke:var(--blue);stroke-width:3"/><text x="128" y="36" text-anchor="start" font-size="12" font-weight="400">no overlap</text><line x1="100" y1="50" x2="122" y2="50" style="stroke:var(--green);stroke-width:3"/><text x="128" y="54" text-anchor="start" font-size="12" font-weight="400">10% overlap</text><line x1="100" y1="68" x2="122" y2="68" style="stroke:var(--yellow);stroke-width:3"/><text x="128" y="72" text-anchor="start" font-size="12" font-weight="400">30% overlap</text><line x1="100" y1="86" x2="122" y2="86" style="stroke:var(--red);stroke-width:3"/><text x="128" y="90" text-anchor="start" font-size="12" font-weight="400">60% overlap</text>
<text x="520" y="165.1" text-anchor="end" font-size="12" font-weight="600">stuck near 3</text>
<text x="520" y="177.5" text-anchor="end" font-size="12" font-weight="600">stuck near 1.6</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">With even modest overlap, adding more sources stops helping. Twenty voices can be worth fewer than three. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/11_effective_sources.py">See the code</a></figcaption>
</figure>

This chart changed how I read the news. With 30% overlap between sources, which honestly seems optimistic for many news stories, you can never get more than about 3.3 sources' worth of evidence, no matter how many outlets you read. Article number 20 is worth almost nothing on top of the first five. The feeling of "everyone is reporting it" keeps growing. The evidence doesn't.

## Information cascades

There's an even sneakier version, studied by economists Sushil Bikhchandani, David Hirshleifer and Ivo Welch in a famous 1992 paper. They asked: what happens when people make decisions one after another, each seeing what the previous people chose?

Picture two restaurants side by side. The first diner has a slight private hint that A is better, so she picks A. The second diner has a slight hint that B is better, but sees someone in A. Now it's one vote against one hint, roughly a tie, so maybe he goes to A too. The third diner sees two people in A. Even if her private hint says B, two observed choices outweigh one private hint, so she rationally picks A. And so does everyone after her.

From that point on, nobody's choice reveals their private information. They're all just following the crowd, **rationally**. The crowd looks like it has 50 votes for A, but it really has the information of about two people. That's an **information cascade**. It explains fashions, bank runs, and why a restaurant with a queue gets a longer queue. And cascades are fragile: a small piece of public information can flip the whole crowd, because there was never much real evidence underneath.

## Wisdom of crowds, but only if they're independent

James Surowiecki's book *The Wisdom of Crowds* made the idea famous that the average of many guesses is often remarkably accurate. But he was clear that this works only under certain conditions, and independence is the big one: errors have to cancel out, and they only cancel if they're not all the same error.

Jan Lorenz and colleagues tested this in a 2011 experiment. People estimated facts (like population densities and crime numbers), and in some groups they could see each other's guesses between rounds. Social influence made the guesses converge, which made people *more confident*, while the crowd's accuracy didn't improve. More agreement, no more truth. I find that result kind of haunting, because it describes a lot of online life.

## Circular reporting

A particularly fun (and annoying) form of dependence is **circular reporting**. A blog makes an unsourced claim. A journalist picks it up. Wikipedia cites the journalist. Another journalist checks Wikipedia and repeats it, now with a "citation". The claim now has three sources, and they're all one blog post in a trench coat.

Your memory does this too. Psychologists have known since a 1977 study by Lynn Hasher and colleagues that repeated statements get rated as more likely to be true, even when people were told they might be false. It's called the **illusory truth effect**. Hearing something ten times feels like ten pieces of evidence. It's one piece, ten times.

## Where it gets you

- **News.** Ten articles about the same event often trace back to a single wire report or one anonymous source.
- **Social feeds.** "Everyone is saying..." Everyone in a feed that was selected to agree with itself.
- **Investing.** Five analysts recommend the same stock after reading the same company presentation and talking to each other at the same conference.
- **Medicine.** Three doctors agree. Did each examine you independently, or did the second and third read the first one's notes?
- **Hiring.** Five interviewers all liked the candidate. Did they compare notes over lunch before writing their feedback?
- **Your own head.** You replay the same embarrassing moment fifty times and it starts to feel like fifty embarrassing moments.

## How to check

Three quick questions:

1. **Where did each source get it?** Trace it back one step. Very often the branches join.
2. **Could they have disagreed?** If source B would have repeated A no matter what, B carries no information. If B had a real chance to contradict A and didn't, that's worth something.
3. **Did they have a different way of knowing?** This is the flip side, and it's the useful one. When you want real confirmation, find a source with a different method. A second measurement with a different instrument beats five repeats of the first. A friend who visited the restaurant on her own beats five who read the same review.

Scientists call this triangulation. Intelligence analysts call it source independence. I call it not getting fooled by my group chat.

## Habit

Count origins, not voices. When you notice a belief getting stronger, ask whether you've received new *information*, or just new *repetitions*.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/11_effective_sources.py"><code>11_effective_sources.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Bikhchandani, S., Hirshleifer, D., and Welch, I. (1992). A theory of fads, fashion, custom, and cultural change as informational cascades. *Journal of Political Economy*, 100(5), 992-1026.
2. Lorenz, J., Rauhut, H., Schweitzer, F., and Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. *Proceedings of the National Academy of Sciences*, 108(22), 9020-9025.
3. Surowiecki, J. (2004). *The Wisdom of Crowds*. Doubleday.
4. Hasher, L., Goldstein, D., and Toppino, T. (1977). Frequency and the conference of referential validity. *Journal of Verbal Learning and Verbal Behavior*, 16(1), 107-112.
5. Kish, L. (1965). *Survey Sampling*. Wiley.
