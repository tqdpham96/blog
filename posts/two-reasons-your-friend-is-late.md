[category]: <> (Toolbox)
[date]: <> (2025/08/19)
[title]: <> (Two reasons your friend is late)
[pandoc]: <> (--mathjax)

Your friend is late for dinner. There are two usual suspects: traffic, or he overslept his nap (he's that kind of friend). Then you check your phone and see there's a massive jam on his route.

What just happened to your belief that he overslept? It dropped. Even though traffic and napping have nothing to do with each other.

This is called **explaining away**, and it's one of those ideas that, once you get it, you can't stop seeing.

## The picture

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 190" role="img" aria-label="Two independent causes, traffic and overslept, both point to one effect: late" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="40" y="15" width="200" height="52" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="140" y="38" text-anchor="middle" font-size="14" font-weight="600">Traffic jam</text><text x="140" y="56" text-anchor="middle" font-size="12" font-weight="400">20% of evenings</text>
<rect x="360" y="15" width="200" height="52" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="460" y="38" text-anchor="middle" font-size="14" font-weight="600">Overslept</text><text x="460" y="56" text-anchor="middle" font-size="12" font-weight="400">20% of evenings</text>
<line x1="140" y1="67" x2="262" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="460" y1="67" x2="338" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="200" y="130" width="200" height="50" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="300" y="160" text-anchor="middle" font-size="14" font-weight="600">He is late</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Two causes that are unrelated, until you learn the effect they share.</figcaption>
</figure>

## The numbers

Let's keep it simple. Each cause happens on 20% of evenings, independently, and he's late if either one happens.

Before you know anything: $P(\text{overslept}) = 0.2$.

You learn he's late. Being late happens with probability $1 - 0.8 \times 0.8 = 0.36$, so

$$P(\text{overslept} \mid \text{late}) = \frac{0.2}{0.36} \approx 0.56$$

Now you also learn about the jam. The traffic already fully explains the lateness, so the lateness no longer says anything about napping:

$$P(\text{overslept} \mid \text{late}, \text{traffic}) = 0.2$$

From 56% back down to 20%. One cause "explained away" the other. Judea Pearl made this pattern famous in his work on Bayesian networks; in the jargon, the node in the middle is a *collider*.

## The sneaky version: selection

Here's where it gets interesting for real life. You get the same effect whenever you only look at cases that passed some filter.

Berkson noticed it in hospital data in 1946. Two diseases that are unrelated in the general population can look *negatively* linked among hospital patients. Why? Being in hospital is the shared effect. If a patient doesn't have disease A, something else must have brought them in, so B becomes more likely.

Other places this bites:

- **"Why are the good-looking ones such jerks?"** If you only date people who are attractive *or* kind enough to clear your bar, then among the people you date, the very attractive ones didn't need kindness to get in. The trade-off is created by your filter, not by nature.
- **"Great restaurants in bad locations."** A place in a terrible location that's still open has to have good food. The ones with bad food and a bad location closed years ago.
- **Published research.** Studies get published for being rigorous or for being surprising. Among published papers, the most surprising ones are, on average, the less rigorous ones.
- **Your own success.** If you made it, either skill or luck got you there. The more luck you can honestly identify, the less the success proves about skill. Humbling, but there it is.

## Habit

Whenever you see a surprising trade-off inside a group ("the smart ones are all awkward", "the cheap ones are all unreliable"), ask: *how did these cases get into my sample?* If there was a door they all had to walk through, the pattern may be made by the door.

**References**

1. Pearl, J. (1988). *Probabilistic Reasoning in Intelligent Systems: Networks of Plausible Inference*. Morgan Kaufmann.
2. Berkson, J. (1946). Limitations of the application of fourfold table analysis to hospital data. *Biometrics Bulletin*, 2(3), 47-53.
