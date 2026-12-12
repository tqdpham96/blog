[category]: <> (Foundations)
[date]: <> (2025/01/09)
[title]: <> (You can not plan to be convinced)
[pandoc]: <> (--mathjax)

Here's a weird little law that took me a while to really feel. It says: on average, you should expect your belief to stay exactly where it is.

Wait, what? Isn't the point of evidence to change your mind?

Yes. But *before* you look, your expected change is zero. In symbols:

$$P(H) = P(H \mid E)\,P(E) + P(H \mid \neg E)\,P(\neg E)$$

Your current belief is the weighted average of the beliefs you might end up with. People call this conservation of expected evidence.

## A small example

You're 50% sure your new business idea is good. You plan to show it to a tough investor. You figure there's a 25% chance she loves it, and if she does, you'd go up to 80%.

So what happens if she doesn't love it? You don't get to stay at 50%. The math forces it:

$$0.5 = 0.8 \times 0.25 + x \times 0.75 \quad\Rightarrow\quad x = 0.4$$

A "no" has to pull you down to 40%.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 190" role="img" aria-label="A belief of 50 percent splits into 80 percent with a 25 percent chance and 40 percent with a 75 percent chance" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="30" y="70" width="150" height="56" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="105" y="103" text-anchor="middle" font-size="14" font-weight="600">Now: 50%</text>
<line x1="180" y1="85" x2="330" y2="42" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="180" y1="110" x2="330" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="250" y="48" text-anchor="middle" font-size="12" font-weight="400">25% chance</text>
<text x="250" y="150" text-anchor="middle" font-size="12" font-weight="400">75% chance</text>
<rect x="335" y="14" width="235" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="452.5" y="47" text-anchor="middle" font-size="14" font-weight="600">She loves it: 80%</text>
<rect x="335" y="124" width="235" height="56" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="452.5" y="157" text-anchor="middle" font-size="14" font-weight="600">She does not: 40%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A big jump up that is unlikely is balanced by a small slide down that is likely. The average is still 50%.</figcaption>
</figure>

## Why this matters in real life

If seeing something would make you more confident, then *not* seeing it has to make you less confident. You can't have it both ways. And people try to have it both ways constantly.

- "If the project succeeds, my strategy was right. If it fails, the team executed badly." Then the outcome tells you nothing about the strategy, and you shouldn't feel smarter after a success either.
- The old witch trial logic: if she confesses, she's guilty; if she denies it, well, that's just what a witch would say. Any theory that wins on both outcomes isn't being tested at all.
- "No sign of a problem" counts. If a problem would usually leave traces, then a clean check is real evidence that things are fine. Usually weak evidence, but not zero. Absence of evidence *is* evidence of absence; it's just often small.

## A test for self-deception

Before you go looking for information, write down two things: what you'd conclude if it comes back one way, and what you'd conclude if it comes back the other way. If both answers are "I was right", don't bother looking. You've already decided, and you're only shopping for decoration.

I do this before reading reviews of something I already want to buy. It's a bit embarrassing how often I catch myself.

**References**

1. Yudkowsky, E. (2007). Conservation of expected evidence. *LessWrong*.
2. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
