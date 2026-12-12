[category]: <> (Toolbox)
[date]: <> (2025/03/30)
[title]: <> (Five stars from three people)
[pandoc]: <> (--mathjax)

You're hungry. Two restaurants on the map:

- Place A: 5.0 stars, 3 reviews.
- Place B: 4.6 stars, 2,000 reviews.

You pick B, right? Me too. But *why*? A has the higher score. Your gut is doing Bayes here, and today I want to write down what the gut is doing.

## A belief is a curve, not a number

So far in this series a belief was a single number, like 9%. But for a question like "what fraction of visitors enjoy this place?", the honest answer is a whole curve: a bit of belief on 60%, more on 80%, and so on.

The standard curve for this is the Beta distribution, and its update rule is the easiest in all of statistics. Start with $\mathrm{Beta}(\alpha, \beta)$. See $k$ good outcomes and $n-k$ bad ones. You now have:

$$\mathrm{Beta}(\alpha + k,\ \beta + n - k)$$

You just add the counts. And the average of that curve is

$$\frac{\alpha + k}{\alpha + \beta + n}$$

If you start from "no idea" (that's $\alpha = \beta = 1$, a flat line), this becomes Laplace's famous rule of succession: $\frac{k+1}{n+2}$.

## Back to dinner

Let's simplify and count a review as "happy" or "not happy".

- Place A: 3 happy out of 3. Estimate: $(3+1)/(3+2) = 80\%$.
- Place B: 1,840 happy out of 2,000. Estimate: $1841/2002 \approx 92\%$.

So B wins, and now with a reason.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Two belief curves: a wide one for the place with 3 reviews and a narrow tall one for the place with 2000 reviews" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="185" x2="540" y2="185" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="205" text-anchor="middle" font-size="13" font-weight="400">0%</text>
<text x="300" y="205" text-anchor="middle" font-size="13" font-weight="400">50%</text>
<text x="540" y="205" text-anchor="middle" font-size="13" font-weight="400">100%</text>
<text x="300" y="224" text-anchor="middle" font-size="12" font-weight="400">share of happy customers</text>
<path d="M60 185 C330 185 470 150 540 60 L540 185 Z" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:2"/>
<path d="M472 185 C490 185 494 25 502 25 C510 25 514 185 532 185 Z" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:2"/>
<text x="330" y="120" text-anchor="middle" font-size="13" font-weight="600">Place A: 3 reviews</text>
<text x="330" y="138" text-anchor="middle" font-size="12" font-weight="400">wide, could be anything</text>
<text x="415" y="40" text-anchor="end" font-size="13" font-weight="600">Place B: 2,000 reviews</text>
<text x="415" y="58" text-anchor="end" font-size="12" font-weight="400">narrow, we know</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Three reviews barely narrow things down. Two thousand pin the answer to a thin spike.</figcaption>
</figure>

Notice that the estimate for A (80%) is *lower* than what the three reviews say (100%). The "+1 and +2" in Laplace's rule are like two imaginary reviews, one good, one bad, that you add to everything. With 3 real reviews they matter a lot. With 2,000 they vanish.

## Where else this shows up

- A new colleague nails their first two tasks. Great start, but two for two is not a 100% person. Laplace says 75% for now.
- You tried meditating three times and hated it all three times. Okay, but 0 for 3 gives 20%, not 0%. Maybe one more try.
- A seller with 100% positive feedback from 8 sales versus 98% from 5,000. You know which one to pick.

It works the other way too: don't write somebody off after one bad day.

## Habit

When you see a rate, immediately ask "out of how many?" Then, in your head, add one imaginary success and one imaginary failure. It takes two seconds and it protects you from every "perfect" small sample out there.

**References**

1. Laplace, P.-S. (1814). *Essai philosophique sur les probabilités*. Courcier, Paris.
2. Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis* (3rd ed.), chapter 2. CRC Press.
3. Miller, E. (2009). How not to sort by average rating. *evanmiller.org*.
