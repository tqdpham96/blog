[category]: <> (Mindset)
[date]: <> (2026/05/29)
[title]: <> (Keep score on yourself)
[pandoc]: <> (--mathjax)

Everything in this series so far depends on one input: your probabilities. If your "90% sure" is really more like 60%, all the nice formulas are going to give you confident nonsense.

So how good are your probabilities? There's only one way to know. Write them down and check later.

## What "good" means: calibration

You're well calibrated if, out of all the things you call 70% likely, about 70% happen. Not each one. The whole group.

Weather forecasters are famously good at this. Murphy and Winkler studied it back in the 1970s: when forecasters said 30% chance of rain, it rained close to 30% of the time. Why are they so good? They make the same kind of forecast every day and find out the next day whether they were right. Fast, clear feedback. Most of us never get that about our own predictions.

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

## A score

Glenn Brier, a meteorologist, came up with a simple score in 1950. For each prediction, take the gap between your probability $f_i$ and what happened $o_i$ (1 if it happened, 0 if not), square it, and average:

$$\mathrm{BS} = \frac{1}{N} \sum_{i=1}^{N} (f_i - o_i)^2$$

Lower is better. Zero is perfect. Saying 50% on everything gets you 0.25.

Try it. Say you made ten predictions at "90% sure" and six came true.

$$\mathrm{BS} = \frac{6 \times (0.9 - 1)^2 + 4 \times (0.9 - 0)^2}{10} = \frac{0.06 + 3.24}{10} = 0.33$$

That's *worse* than the person who shrugged and said 50% every time. If you'd said 60%, which was the truth, you'd get 0.24. The score punishes confident misses hard, and that's the whole design: you can't game it. Your best move is to say what you really believe.

## How to start (it takes five minutes)

Tetlock's forecasting research found that ordinary people who practised this got remarkably good, in some cases beating professionals who had access to secret information. The ones who improved weren't geniuses. They kept score and adjusted.

1. Open a note on your phone.
2. Write predictions about your own life with a probability and a date. "I'll finish the report by Friday: 80%." "She'll say yes to the proposal: 60%." "This will take under two hours: 70%."
3. When the date passes, mark it right or wrong.
4. After 30 or so, group them. How did your 80%s do?

The first time I'd expect you to find what almost everyone finds: your 90s are more like 70s. And then something nice happens. You start to *feel* the difference between 70 and 90 before you write the number down.

## It's not only about being less sure

Calibration cuts both ways. Some people are underconfident: their "maybe, 50-50" things happen 85% of the time. If that's you, the score will show it, and you get to trust yourself more. With data to back it up.

## Habit

One prediction a day, with a number. That's the habit. Everything else in this series gets better when your numbers mean something.

**References**

1. Brier, G. W. (1950). Verification of forecasts expressed in terms of probability. *Monthly Weather Review*, 78(1), 1-3.
2. Murphy, A. H., and Winkler, R. L. (1977). Reliability of subjective probability forecasts of precipitation and temperature. *Journal of the Royal Statistical Society, Series C*, 26(1), 41-47.
3. Tetlock, P. E., and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown.
