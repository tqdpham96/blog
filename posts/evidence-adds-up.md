[category]: <> (Foundations)
[date]: <> (2024/12/21)
[title]: <> (Evidence adds up, literally)
[pandoc]: <> (--mathjax)

Quick recap: new odds = likelihood ratio times old odds. Cool. But what about when you have five clues, or twenty? Multiplying a chain of ratios in your head is annoying.

So here's the trick. Take logs, and multiplication turns into addition.

$$\log O(H \mid E_1, \dots, E_n) = \log O(H) + \sum_{i=1}^{n} \log \mathrm{LR}_i$$

That's the whole post, really. Belief is a position on a line. Each clue pushes you a few steps left or right. The size of the step is the log of the likelihood ratio.

## A unit for belief

Alan Turing and I. J. Good used exactly this at Bletchley Park when they were breaking Enigma. Their unit was the **deciban**: ten times the base-10 log of the LR. Some handy values:

| Likelihood ratio | Decibans |
|---|---|
| 2 | about 3 |
| 3 | about 5 |
| 10 | 10 |
| 100 | 20 |

And for odds: 1 to 100 is -20, even odds is 0, 100 to 1 is +20.

## Example: many weak clues

Say you start very skeptical about something, 1 to 100 against. That's -20 decibans. Then five separate clues come in, and each one is only weak, an LR of 3. Each is worth about +5.

Five of them: roughly +24. You land at about +4 decibans, which is odds of around 2.4 to 1, or 71%.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 150" role="img" aria-label="A number line of belief in decibans; five small hops move from 1 to 100 against up to about 2.4 to 1 in favour" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="40" y1="90" x2="560" y2="90" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="60" y1="84" x2="60" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="180" y1="84" x2="180" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="300" y1="84" x2="300" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="420" y1="84" x2="420" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="540" y1="84" x2="540" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="116" text-anchor="middle" font-size="13" font-weight="400">1:100</text>
<text x="180" y="116" text-anchor="middle" font-size="13" font-weight="400">1:10</text>
<text x="300" y="116" text-anchor="middle" font-size="13" font-weight="400">1:1</text>
<text x="420" y="116" text-anchor="middle" font-size="13" font-weight="400">10:1</text>
<text x="540" y="116" text-anchor="middle" font-size="13" font-weight="400">100:1</text>
<text x="60" y="134" text-anchor="middle" font-size="11" font-weight="400">-20 db</text>
<text x="300" y="134" text-anchor="middle" font-size="11" font-weight="400">0 db</text>
<text x="540" y="134" text-anchor="middle" font-size="11" font-weight="400">+20 db</text>
<path d="M60 82 Q88 48 117 82" style="fill:none;stroke:var(--blue);stroke-width:2"/>
<path d="M117 82 Q145 48 174 82" style="fill:none;stroke:var(--red);stroke-width:2"/>
<path d="M174 82 Q202 48 231 82" style="fill:none;stroke:var(--yellow);stroke-width:2"/>
<path d="M231 82 Q260 48 289 82" style="fill:none;stroke:var(--green);stroke-width:2"/>
<path d="M289 82 Q317 48 346 82" style="fill:none;stroke:var(--blue);stroke-width:2"/>
<circle cx="60" cy="90" r="6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="346" cy="90" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<text x="60" y="34" text-anchor="middle" font-size="12" font-weight="400">start</text>
<text x="346" y="34" text-anchor="middle" font-size="12" font-weight="400">after 5 weak clues: 71%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Five weak clues, each worth about +5 decibans, carry you from "almost surely not" to "probably yes".</figcaption>
</figure>

No single clue did it. From 1% to 71% on evidence that, one piece at a time, you would shrug at. That's how a detective builds a case, and it's also how you should judge things like "is this company a good place to work?" There's rarely a smoking gun. There's a pile of small stuff.

It works in the other direction too, of course. A bunch of small red flags about a deal or a person add up, even if you can explain away each one.

## The catch

The sum only works if the clues are **independent**. Five clues that all come from the same source are really one clue wearing five hats. I'll come back to this in a later post because it's a big deal (think: news stories that all quote each other).

## Habit

Stop waiting for the one decisive fact. Keep a rough running tally: this pushes me a little toward yes, that one a bit toward no. You'll be surprised how often the tally is clear long before the "proof" arrives.

**References**

1. Good, I. J. (1979). Studies in the history of probability and statistics. XXXVII: A. M. Turing's statistical work in World War II. *Biometrika*, 66(2), 393-396.
2. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 4. Cambridge University Press.
3. Good, I. J. (1985). Weight of evidence: A brief survey. In *Bayesian Statistics 2*, 249-270. North-Holland.
