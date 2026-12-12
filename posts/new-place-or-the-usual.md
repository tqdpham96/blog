[category]: <> (Decisions)
[date]: <> (2026/04/11)
[title]: <> (Try the new place or go to the usual?)
[pandoc]: <> (--mathjax)

Friday night. There's a café you've been to ten times, and it was good on eight of them. And there's a new one you tried once, and it was great. Where do you go?

This little dilemma has a big name: **explore versus exploit**. Go with what you know works, or try something that might be better? It's the same problem for a company choosing which ad to run, a doctor choosing between treatments, and you, choosing what to do with your twenties.

## What we know

Let's use the Beta curves from the restaurant post.

- The usual: 8 good out of 10, so $\mathrm{Beta}(9, 3)$. Average 75%, and we're fairly sure.
- The new one: 1 good out of 1, so $\mathrm{Beta}(2, 1)$. Average 67%, but honestly it could be anywhere.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="Two belief curves: a fairly narrow one around 75 percent for the usual cafe and a wide rising one for the new cafe" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="180" x2="540" y2="180" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="200" text-anchor="middle" font-size="13" font-weight="400">0%</text>
<text x="300" y="200" text-anchor="middle" font-size="13" font-weight="400">50%</text>
<text x="540" y="200" text-anchor="middle" font-size="13" font-weight="400">100%</text>
<text x="300" y="216" text-anchor="middle" font-size="12" font-weight="400">true chance of a good evening</text>
<path d="M60 180 L540 70 L540 180 Z" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:2"/>
<path d="M250 180 C350 180 380 35 425 35 C465 35 490 180 540 180 Z" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:2"/>
<text x="395" y="24" text-anchor="middle" font-size="12" font-weight="600">the usual: about 75%, fairly sure</text>
<text x="170" y="125" text-anchor="middle" font-size="12" font-weight="600">the new one: could be anything</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The usual has the higher average. The new one has the bigger upside, because we know so little.</figcaption>
</figure>

If you only look at the averages, you go to the usual place. Forever. And you never find out the new one is actually a 95%.

## Thompson's trick

In 1933 William Thompson proposed a rule that's almost silly in how simple it is:

1. For each option, draw one random sample from your belief curve.
2. Pick the option whose sample is highest.
3. See what happens, update the curve, repeat.

What this does is choose each option with exactly the probability that it's the best one:

$$P(\text{choose } i) = P\big(\theta_i = \max_j \theta_j \mid \text{data}\big)$$

The wide curve of the new café will sometimes throw out a high number, so you'll try it now and then. If it keeps being great, its curve tightens up around a high value and you go more and more. If it disappoints, the curve slides down and you naturally stop. Nobody has to decide "now I'm exploring". The uncertainty does it for you.

Decades later people tested it properly on things like online ads, and it performed as well as or better than far more complicated methods (Chapelle and Li, 2011).

## What this says about life

- **Uncertainty has value of its own.** An option you know little about isn't just "risky". It might be much better than you think, and trying it is the only way to learn. That's worth something even when the average looks worse.
- **Explore early, exploit late.** The value of learning depends on how many more times you'll get to use it. New in a city? Try everything. Last night of the trip? Go to your favourite. Christian and Griffiths make this point about whole lives: it's rational for the young to try lots of things and for the old to stick with what they love. Neither is foolish.
- **A bad try is not a waste.** You paid for information. (Remember the value of information post.)
- **Careers, hobbies, friendships.** If you only ever do what has the best known track record, you'll never learn about anything new. Budget some tries for wide curves.

## Habit

When you're choosing, don't only ask "which is best on average?" Ask "which one do I know least about, and how many more times will I face this choice?" If the answer to the second is "lots", go and learn something.

**References**

1. Thompson, W. R. (1933). On the likelihood that one unknown probability exceeds another in view of the evidence of two samples. *Biometrika*, 25(3/4), 285-294.
2. Chapelle, O., and Li, L. (2011). An empirical evaluation of Thompson sampling. *Advances in Neural Information Processing Systems*, 24.
3. Christian, B., and Griffiths, T. (2016). *Algorithms to Live By: The Computer Science of Human Decisions*. Henry Holt.
