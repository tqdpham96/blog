[category]: <> (Toolbox)
[date]: <> (2025/09/27)
[title]: <> (It matters how you got the evidence)
[pandoc]: <> (--mathjax)

Okay, time for the most argued-about puzzle in probability. You know the one.

Three doors. A car behind one, goats behind the other two. You pick door 1. The host, who knows where the car is, opens door 3 and shows a goat. He offers you a switch to door 2. Should you?

Yes. Switching wins two times out of three. When Marilyn vos Savant printed that answer in her magazine column in 1990, she got thousands of angry letters, quite a few from people with PhDs. She was right.

## Let Bayes settle it

The trick is to stop looking at the goat and start looking at the **host's behaviour**. The evidence isn't "door 3 has a goat". The evidence is "the host *chose to open* door 3".

How likely is that, under each possibility?

| Car is behind | Chance host opens door 3 |
|---|---|
| Door 1 (your pick) | 1/2, he picks either goat door |
| Door 2 | 1, door 3 is his only option |
| Door 3 | 0, he never reveals the car |

The priors are all 1/3, so the posteriors are proportional to those likelihoods:

$$P(\text{car at 2} \mid \text{opens 3}) = \frac{1 \times \frac13}{\frac12 \times \frac13 + 1 \times \frac13 + 0 \times \frac13} = \frac{2}{3}$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 170" role="img" aria-label="Three doors: your pick keeps one third, the opened door drops to zero, and the remaining door gets two thirds" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="40" y="15" width="150" height="110" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="115" y="67" text-anchor="middle" font-size="14" font-weight="600">Door 1</text><text x="115" y="85" text-anchor="middle" font-size="12" font-weight="400">your pick</text>
<rect x="225" y="15" width="150" height="110" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="300" y="67" text-anchor="middle" font-size="14" font-weight="600">Door 2</text><text x="300" y="85" text-anchor="middle" font-size="12" font-weight="400">still closed</text>
<rect x="410" y="15" width="150" height="110" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="485" y="67" text-anchor="middle" font-size="14" font-weight="600">Door 3</text><text x="485" y="85" text-anchor="middle" font-size="12" font-weight="400">opened: goat</text>
<text x="115" y="152" text-anchor="middle" font-size="18" font-weight="600">1/3</text>
<text x="300" y="152" text-anchor="middle" font-size="18" font-weight="600">2/3</text>
<text x="485" y="152" text-anchor="middle" font-size="18" font-weight="600">0</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The host was forced to avoid the car. That constraint is where the extra information comes from.</figcaption>
</figure>

## Change the host, change the answer

Now imagine a clumsy host who has no idea where the car is. He trips, door 3 flies open, and there happens to be a goat. Same thing in front of your eyes. But the likelihoods are now 1/2 for door 1 and 1/2 for door 2, and switching gives you only 50%.

Same observation, different process, different conclusion. To me that's the real lesson, and it goes way beyond game shows:

> Evidence is not just *what* you saw. It's also *why you got to see it*.

## The planes that came back

During World War II, the statistician Abraham Wald was asked where to add armour to bombers. The planes returning from missions had bullet holes mostly on the wings and tail. The obvious move is to armour those spots.

Wald said no: armour the places with *no* holes, like the engines. The planes hit there weren't in the data. They didn't come back.

Everyday versions:

- Advice from successful people. You're only hearing from the planes that returned.
- A friend shows you three great trades he made. How were those three chosen?
- Product reviews. Who bothers to write one? Mostly the thrilled and the furious.
- "I've never had a problem doing it this way." Sure. The people who had the problem are not at this dinner.

## Habit

For any evidence, ask one extra question: *what process put this in front of me, and what would that process have hidden?*

**References**

1. Selvin, S. (1975). A problem in probability (letter to the editor). *The American Statistician*, 29(1), 67.
2. Rosenhouse, J. (2009). *The Monty Hall Problem: The Remarkable Story of Math's Most Contentious Brain Teaser*. Oxford University Press.
3. Mangel, M., and Samaniego, F. J. (1984). Abraham Wald's work on aircraft survivability. *Journal of the American Statistical Association*, 79(386), 259-267.
