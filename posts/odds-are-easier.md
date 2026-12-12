[category]: <> (Foundations)
[date]: <> (2024/11/05)
[title]: <> (Odds are easier than you think)
[pandoc]: <> (--mathjax)

Last time we got the answer to the medical test puzzle by counting people. That works, but it's slow. Today I want to show you the version of Bayes' rule I actually use in my head, because it's basically one multiplication.

## Switch from probability to odds

Odds are just "how many for, how many against". A 1% chance is odds of 1 to 99. A 50% chance is 1 to 1. Nothing scary.

Here's the rule in odds form:

$$\frac{P(H \mid E)}{P(\neg H \mid E)} = \frac{P(E \mid H)}{P(E \mid \neg H)} \times \frac{P(H)}{P(\neg H)}$$

In words: **new odds = likelihood ratio times old odds**.

The middle piece, the likelihood ratio (LR), is the star of the show. It asks one question: how much more likely is this evidence if my idea is true than if it's false?

## The test puzzle again, in ten seconds

- Old odds of being sick: 1 to 99.
- LR of a positive test: 0.9 divided by 0.09, so 10.
- New odds: 10 to 99. That's 10 out of 109, about 9%.

Same answer as before, no table needed.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 120" role="img" aria-label="Prior odds 1 to 99, times likelihood ratio 10, equals posterior odds 10 to 99" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="25" width="150" height="60" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="95" y="52" text-anchor="middle" font-size="14" font-weight="600">1 : 99</text><text x="95" y="70" text-anchor="middle" font-size="12" font-weight="400">old odds</text>
<text x="195" y="62" text-anchor="middle" font-size="22" font-weight="600">×</text>
<rect x="220" y="25" width="150" height="60" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="295" y="52" text-anchor="middle" font-size="14" font-weight="600">10</text><text x="295" y="70" text-anchor="middle" font-size="12" font-weight="400">likelihood ratio</text>
<text x="395" y="62" text-anchor="middle" font-size="22" font-weight="600">=</text>
<rect x="420" y="25" width="160" height="60" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="500" y="52" text-anchor="middle" font-size="14" font-weight="600">10 : 99</text><text x="500" y="70" text-anchor="middle" font-size="12" font-weight="400">new odds, about 9%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The whole of Bayes in one line: multiply your odds by how strong the evidence is.</figcaption>
</figure>

## How strong is a clue, really?

What I like about the LR is that it gives every piece of evidence a "strength" number, and you can compare them.

| Likelihood ratio | What it means | Example |
|---|---|---|
| around 1 | useless | "he looked nervous in court" |
| 2 to 3 | weak hint | a friend of a friend recommends it |
| 10 | solid evidence | a decent medical test |
| 1,000 and up | very strong | a clean DNA match |

Look at that first row. Why is "looked nervous" close to 1? Because innocent people in a courtroom are nervous too. The evidence is almost equally likely under both stories, so it shouldn't move you. And yet juries are moved by it all the time.

Same thing in dating, honestly one of my favourite examples. "They replied really fast" feels like a great sign. But polite people who aren't interested also reply fast. LR of maybe 1.5. Don't plan the wedding.

## The question to steal

Whenever someone gives you a "sign" that something is true, don't ask "does this fit my theory?" Almost anything fits. Ask this:

*Would I see this just as often if my theory were wrong?*

If yes, the LR is about 1 and the evidence is worth nothing, no matter how vivid it feels.

**References**

1. Good, I. J. (1950). *Probability and the Weighing of Evidence*. Charles Griffin.
2. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 4. Cambridge University Press.
