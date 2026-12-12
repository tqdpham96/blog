[category]: <> (Decisions)
[date]: <> (2026/03/07)
[title]: <> (When is it worth finding out?)
[pandoc]: <> (--mathjax)

Should you get a second opinion? Run a pilot before the big launch? Read ten more reviews before buying the thing? Ask her directly, or keep guessing?

These are all the same question: **what is information worth?** And nicely, it has an actual answer with a number on it.

## The idea

Information is worth something only if it might change what you do. That's it. That's the post. But let's do it properly.

$$\mathrm{VOI} = \underbrace{\mathbb{E}\big[\max_a U(a) \mid \text{info}\big]}_{\text{decide after learning}} - \underbrace{\max_a \mathbb{E}\big[U(a)\big]}_{\text{decide now}}$$

The value of information is how much better you do, on average, if you get to look before you leap.

## An example

You're thinking about turning your side project into a small business. You reckon there's a 40% chance it works. If it does, you gain 100 (whatever units you like). If it flops, you lose 50.

**Decide now.** Launching has an expected value of $0.4 \times 100 - 0.6 \times 50 = +10$. Not launching is 0. So you launch, and your expected result is +10.

**Decide after a perfect test.** Imagine someone could tell you for sure whether it'll work. 40% of the time the answer is "yes": you launch and get 100. 60% of the time it's "no": you skip it and get 0. Expected result: $0.4 \times 100 = +40$.

$$\mathrm{VOI} = 40 - 10 = 30$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="A decision tree. Deciding now gives an expected plus 10. Learning first gives plus 100 with 40 percent chance and zero otherwise, an expected plus 40" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="100" width="110" height="50" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="75" y="130" text-anchor="middle" font-size="14" font-weight="600">You</text>
<line x1="130" y1="112" x2="220" y2="52" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="130" y1="138" x2="220" y2="188" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="225" y="25" width="150" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="300" y="47" text-anchor="middle" font-size="14" font-weight="600">Decide now</text><text x="300" y="65" text-anchor="middle" font-size="12" font-weight="400">launch blind</text>
<rect x="225" y="165" width="150" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="300" y="187" text-anchor="middle" font-size="14" font-weight="600">Learn first</text><text x="300" y="205" text-anchor="middle" font-size="12" font-weight="400">then decide</text>
<line x1="375" y1="50" x2="455" y2="50" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="460" y="25" width="125" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="522.5" y="47" text-anchor="middle" font-size="14" font-weight="600">+10</text><text x="522.5" y="65" text-anchor="middle" font-size="12" font-weight="400">on average</text>
<line x1="375" y1="178" x2="455" y2="142" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="375" y1="202" x2="455" y2="222" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="412" y="150" text-anchor="middle" font-size="12" font-weight="400">40%</text>
<text x="412" y="226" text-anchor="middle" font-size="12" font-weight="400">60%</text>
<rect x="460" y="112" width="125" height="46" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="522.5" y="132" text-anchor="middle" font-size="14" font-weight="600">+100</text><text x="522.5" y="150" text-anchor="middle" font-size="12" font-weight="400">it works: launch</text>
<rect x="460" y="196" width="125" height="46" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="522.5" y="216" text-anchor="middle" font-size="14" font-weight="600">0</text><text x="522.5" y="234" text-anchor="middle" font-size="12" font-weight="400">it will not: skip</text>
<text x="300" y="240" text-anchor="middle" font-size="13" font-weight="600">average: +40</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A perfect answer is worth 40 minus 10 = 30 here. No test, however good, can be worth more than that.</figcaption>
</figure>

So you should be willing to pay up to 30 for a perfect answer. Real tests aren't perfect (a pilot, a survey, asking ten potential customers), so they're worth less. But now you have a ceiling. If someone offers you market research for 50, the answer is no, and you know it before the sales pitch ends.

## When information is worth nothing

This is my favourite part, because it saves so much time.

- **You'd do the same thing either way.** If you'd take the job whether the commute is 30 or 40 minutes, stop measuring the commute.
- **The decision is cheap to undo.** Don't research a book for an hour. Read ten pages.
- **You're stalling.** A lot of "I need more data" is really "I don't want to decide". If no possible answer would change your mind, you aren't gathering information.

And the reverse: information is worth *most* when you're close to the fence and the stakes are big. That's when a second medical opinion, a home inspection, or one honest conversation is a bargain.

Doug Hubbard has a line of argument I like a lot: in most business cases, people measure the things that are easy to measure, while the few uncertain numbers that could really flip the decision go unmeasured.

## Habit

Before you go looking for more information, ask: "What answer could I get that would change what I do?" If you can't name one, you're done. Decide.

**References**

1. Howard, R. A. (1966). Information value theory. *IEEE Transactions on Systems Science and Cybernetics*, 2(1), 22-26.
2. Hubbard, D. W. (2014). *How to Measure Anything: Finding the Value of Intangibles in Business* (3rd ed.). Wiley.
