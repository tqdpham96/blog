[category]: <> (Decisions)
[date]: <> (2026/01/24)
[title]: <> (Being probably right is not the goal)
[pandoc]: <> (--mathjax)

Thirteen posts about beliefs. Time to actually *do* something with them.

Here's a question. The forecast says 20% chance of rain. Do you take an umbrella?

If your rule is "go with the most likely outcome", you leave it at home, since 80% says dry. And one day in five you get soaked. Is that a good rule? Depends completely on what's at stake, and that's today's point: **beliefs alone don't tell you what to do. You also need the costs.**

## The rule

Pick the action with the best expected outcome:

$$a^* = \arg\max_a \sum_s P(s)\,U(a, s)$$

Scary notation, simple meaning: for each thing you could do, go through each way the world might be, weigh how good the result is by how likely that world is, add up. Pick the winner.

For a yes-or-no precaution it boils down to something tiny. Let $C$ be the cost of the precaution and $L$ the loss if the bad thing happens and you're unprotected. Take the precaution when

$$p \times L > C \quad\Longleftrightarrow\quad p > \frac{C}{L}$$

Umbrella: carrying it is a small annoyance, call it 1. Getting drenched on the way to a meeting, call it 10. Threshold: $1/10$. At a 20% chance of rain, you take it. Easy.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 130" role="img" aria-label="A probability bar from 0 to 100 percent with the decision threshold at 10 percent; the forecast of 20 percent falls in the carry-it zone" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="60" y="50" width="48" height="30" rx="3" style="fill:var(--yellow)"/>
<rect x="108" y="50" width="432" height="30" rx="3" style="fill:var(--blue)"/>
<line x1="108" y1="38" x2="108" y2="92" style="stroke:var(--red);stroke-width:2.5"/>
<text x="108" y="30" text-anchor="start" font-size="12" font-weight="600">threshold = C / L = 10%</text>
<text x="84" y="106" text-anchor="middle" font-size="12" font-weight="400">skip it</text>
<text x="324" y="106" text-anchor="middle" font-size="12" font-weight="400">carry the umbrella</text>
<circle cx="156" cy="65" r="7" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<text x="170" y="70" text-anchor="start" font-size="12" font-weight="600">forecast: 20%</text>
<text x="60" y="124" text-anchor="middle" font-size="11" font-weight="400">0%</text>
<text x="540" y="124" text-anchor="middle" font-size="11" font-weight="400">100%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The threshold sits where the costs put it, and it is often nowhere near 50%.</figcaption>
</figure>

## The threshold is almost never 50%

This is the part people miss. We talk as if the question is "is it more likely than not?" But look:

- **Seatbelt.** Chance of a crash on any given trip: tiny. Cost of buckling: basically zero. Loss if you don't: enormous. You buckle up for a risk far below 1%.
- **Backing up your files.** Same shape.
- **Smoke detectors** are *designed* to be wrong most of the time. False alarm: annoying. Missed fire: catastrophic. So the threshold is set very low on purpose.
- **Going the other way:** convicting someone of a crime. Here acting wrongly is the terrible outcome, so we demand a probability far above 50%. "Beyond reasonable doubt" is a statement about costs, not only about evidence.
- **Applying for a long-shot job.** 5% chance, an hour of your time, a potentially life-changing upside. Apply!

That last one matters to me. A lot of people don't try things because "it probably won't work". Correct! It probably won't. That was never the question.

## Two different jobs

I find it helps to keep two steps apart in my head:

1. **What's true?** Here you want to be cold and accurate. No wishful thinking.
2. **What should I do?** Here your values, costs and risks come in.

The classic failure is letting step 2 leak into step 1. "It would be awful if this lump were serious, so it's probably nothing." The cost of an outcome doesn't change its probability. It changes what you do about it, which in that case is to get it checked.

## Habit

Next time you catch yourself asking "will it happen?", add two more questions: "what does it cost me to prepare?" and "what does it cost me if I don't?" Divide the first by the second. That's your threshold.

**References**

1. Savage, L. J. (1954). *The Foundations of Statistics*. Wiley.
2. Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis* (2nd ed.). Springer.
