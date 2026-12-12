[category]: <> (Toolbox)
[date]: <> (2025/12/16)
[title]: <> (Whose number do you trust more?)
[pandoc]: <> (--mathjax)

You're selling your apartment. You think it's worth about 300 (in thousands, pick your currency). A professional appraiser says 340. What number should you walk around with in your head?

"Split the difference, 320" is the lazy answer. Bayes has a better one, and it's a formula I use maybe more than any other in this series.

## Weigh by precision

Suppose you're honest and admit your own guess is rough: 300, give or take 30. The appraiser does this for a living: 340, give or take 15.

When both beliefs are bell curves, the combined belief is a weighted average, where the weights are the **precisions**. Precision is just one over the variance, $1/\sigma^2$:

$$\mu_{\text{new}} = \frac{\dfrac{\mu_1}{\sigma_1^2} + \dfrac{\mu_2}{\sigma_2^2}}{\dfrac{1}{\sigma_1^2} + \dfrac{1}{\sigma_2^2}}, \qquad \frac{1}{\sigma_{\text{new}}^2} = \frac{1}{\sigma_1^2} + \frac{1}{\sigma_2^2}$$

Plug in. Your precision is $1/900$, the appraiser's is $1/225$. That's four times as much, so the appraiser gets 80% of the weight:

$$\mu_{\text{new}} = 0.2 \times 300 + 0.8 \times 340 = 332$$

And the new uncertainty is $\sqrt{180} \approx 13$. Smaller than either one alone.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Three bell curves: your wide guess at 300, the narrow appraisal at 340, and the combined belief at 332, narrowest of all" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="40" y1="180" x2="570" y2="180" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="200" text-anchor="middle" font-size="13" font-weight="400">240</text>
<text x="300" y="200" text-anchor="middle" font-size="13" font-weight="400">300</text>
<text x="460" y="200" text-anchor="middle" font-size="13" font-weight="400">340</text>
<text x="540" y="200" text-anchor="middle" font-size="13" font-weight="400">360</text>
<path d="M120 180 C220 180 250 120 300 120 C350 120 380 180 480 180" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:2"/>
<path d="M370 180 C420 180 435 70 460 70 C485 70 500 180 550 180" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:2"/>
<path d="M345 180 C392 180 406 30 428 30 C450 30 464 180 511 180" style="fill:none;stroke:var(--green);stroke-width:2"/>
<text x="230" y="108" text-anchor="middle" font-size="12" font-weight="600">you: 300 ± 30</text>
<text x="540" y="60" text-anchor="middle" font-size="12" font-weight="600">appraiser:</text>
<text x="540" y="76" text-anchor="middle" font-size="12" font-weight="600">340 ± 15</text>
<text x="400" y="20" text-anchor="end" font-size="12" font-weight="600">combined: 332 ± 13</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The combined curve sits closer to the more precise source, and it is tighter than both.</figcaption>
</figure>

Two things I love about this.

**One: precisions add.** Every honest, independent estimate makes you more certain, even a bad one. A vague opinion carries little weight, but it never makes things worse. (This is the same math that runs inside a Kalman filter, the thing that lets your phone combine a jumpy GPS signal with its motion sensors.)

**Two: the answer isn't in the middle.** It leans toward whoever knows more. Sounds obvious when I say it like that. But we split things down the middle all the time out of politeness.

## Using it on people

- **Your doctor versus your internet research.** Both are information. They don't have the same precision. Weight them that way. That doesn't mean your reading gets zero.
- **Salary negotiations.** Your feeling about what you're worth versus three real offers. The offers are a tighter curve.
- **Feedback.** One person's comment on your work is a wide curve. The same comment from five independent people is a narrow one. (Independent! See the last post.)
- **Estimating anything in a team.** Don't average everyone's guess equally. Ask each person how sure they are, and weight by that.

## The awkward part

All of this needs you to put an honest "give or take" on your own opinion. Most of us draw our own curve way too narrow. If you tell yourself "300, give or take 5", the formula will happily ignore the expert, and you'll have learned nothing while feeling very mathematical.

So how do you find out how wide your curve should be? You keep score. That's coming up in a later post.

## Habit

Whenever two numbers disagree, don't ask "who's right?" Ask "how sure is each one?" Then lean accordingly.

**References**

1. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis* (3rd ed.), section 2.5. CRC Press.
2. Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering*, 82(1), 35-45.
