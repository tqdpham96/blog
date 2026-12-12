[category]: <> (Mindset)
[date]: <> (2026/07/18)
[title]: <> (Never say 100 percent)
[pandoc]: <> (--mathjax)

Short one today, but I think it's one of the most important.

In 1650 Oliver Cromwell wrote a letter to the Church of Scotland, trying to talk them out of a war, and begged them to "think it possible that you may be mistaken". The statistician Dennis Lindley liked the line so much that he named a rule after it.

**Cromwell's rule:** never give a probability of exactly 0 or exactly 1 to anything, unless it's a matter of pure logic.

## Why? Look at the formula

Odds form again:

$$\text{new odds} = \mathrm{LR} \times \text{old odds}$$

If your old odds are zero, your new odds are zero. It doesn't matter what the LR is. A thousand, a billion. Zero times anything is zero.

$$P(H) = 0 \quad\Longrightarrow\quad P(H \mid E) = 0 \ \text{ for every possible } E$$

A person at 0% or 100% hasn't just got a strong opinion. They've left the game. No evidence that could ever exist can reach them. That's no longer a belief about the world; it's a decision to stop looking.

## The log-odds picture

Remember the line from the "evidence adds up" post, where each clue moves you some steps? On that line, 0% and 100% aren't the ends. There are no ends. They're infinitely far away in both directions.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 140" role="img" aria-label="A line of belief with 1 percent, 10 percent, 50 percent, 90 percent and 99 percent marked; 0 and 100 percent lie infinitely far off both ends" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="300" y1="70" x2="45" y2="70" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="300" y1="70" x2="555" y2="70" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="120" y1="63" x2="120" y2="77" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="210" y1="63" x2="210" y2="77" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="300" y1="63" x2="300" y2="77" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="390" y1="63" x2="390" y2="77" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="480" y1="63" x2="480" y2="77" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="120" y="98" text-anchor="middle" font-size="13" font-weight="400">1%</text>
<text x="210" y="98" text-anchor="middle" font-size="13" font-weight="400">10%</text>
<text x="300" y="98" text-anchor="middle" font-size="13" font-weight="400">50%</text>
<text x="390" y="98" text-anchor="middle" font-size="13" font-weight="400">90%</text>
<text x="480" y="98" text-anchor="middle" font-size="13" font-weight="400">99%</text>
<text x="45" y="46" text-anchor="start" font-size="12" font-weight="600">0% is out here,</text>
<text x="45" y="30" text-anchor="start" font-size="12" font-weight="400"></text>
<text x="45" y="124" text-anchor="start" font-size="12" font-weight="400">infinitely far</text>
<text x="555" y="46" text-anchor="end" font-size="12" font-weight="600">and so is 100%</text>
<text x="555" y="124" text-anchor="end" font-size="12" font-weight="400">infinitely far</text>
<circle cx="300" cy="70" r="5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">99% to 99.9% is as big a step as 50% to 91%. Certainty is always one more step away.</figcaption>
</figure>

This also tells you something useful about very strong beliefs. Going from 99% to 99.9% takes the same amount of evidence as going from 50% to about 91%. Those last few nines are expensive. If you find yourself at 99.99% on something, ask whether you really collected that much independent evidence.

## Being very sure is still fine

I don't want to be misread here. Cromwell's rule doesn't say "everything is 50-50" or "who can really know anything". I'm extremely sure the sun will come up tomorrow. One in a million against? Lower? Fine. Just not zero.

And small numbers can recover. Say you start at one in a million against some idea. Six independent pieces of evidence, each with an LR of 10, bring you to even odds. That's hard, but possible. From exactly zero, six million pieces wouldn't do it.

## Where people hit 100%

- **"He would never do that."** About a partner, a friend, an employee. Usually right! But at "never", you'll explain away every warning sign.
- **"This can't fail."** The plan with no plan B.
- **Identity beliefs.** Politics, religion, which diet is correct, which phone is better. When a belief becomes part of who you are, it tends to drift to 100%, and then every counter-argument feels like an attack.
- **About yourself.** "I'm just not a math person." "I could never speak in public." Those are probability-zero statements, and people then stop collecting evidence about themselves.

## Habit

Listen for the words "never", "always", "impossible", "definitely" in your own mouth. When you hear one, quietly swap in a number: "okay, 98%". It feels like a tiny change. But 98% is a belief that can still learn, and 100% isn't.

**References**

1. Lindley, D. V. (1985). *Making Decisions* (2nd ed.). Wiley.
2. Cromwell, O. (1650). Letter to the General Assembly of the Church of Scotland, 3 August 1650.
3. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
