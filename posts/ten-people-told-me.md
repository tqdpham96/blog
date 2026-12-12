[category]: <> (Toolbox)
[date]: <> (2025/11/02)
[title]: <> (Ten people told me. Or was it one?)
[pandoc]: <> (--mathjax)

A while back I promised to come back to the catch in the "evidence adds up" post. Here it is.

Adding up evidence only works when the pieces are independent. When they're not, you count the same thing twice. Or ten times. And in the age of group chats and reposts, I'd say this is the single most common thinking error out there.

## What the math says

For two pieces of evidence, the correct combined strength is:

$$\mathrm{LR}(E_1, E_2) = \mathrm{LR}(E_1) \times \mathrm{LR}(E_2 \mid E_1)$$

Look at that second factor. It's not the strength of $E_2$ alone. It's the strength of $E_2$ *given that you already know* $E_1$. If the second source is just repeating the first, then hearing it adds nothing new, and that factor is 1.

Example. Three people tell you a restaurant is great, and each recommendation alone is worth an LR of 4.

- If they each went there separately: $4 \times 4 \times 4 = 64$. Strong.
- If two of them are just repeating what the first one said: $4 \times 1 \times 1 = 4$. Weak.

Sixteen times less evidence. Same number of voices.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Left: three independent sources each reach you directly. Right: one source feeds three repeaters who then reach you" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="18" text-anchor="middle" font-size="13" font-weight="600">Independent</text>
<text x="450" y="18" text-anchor="middle" font-size="13" font-weight="600">One source, repeated</text>
<rect x="20" y="32" width="76" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="58" y="55" text-anchor="middle" font-size="14" font-weight="600">A</text>
<rect x="112" y="32" width="76" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="150" y="55" text-anchor="middle" font-size="14" font-weight="600">B</text>
<rect x="204" y="32" width="76" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="242" y="55" text-anchor="middle" font-size="14" font-weight="600">C</text>
<line x1="58" y1="68" x2="130" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="150" y1="68" x2="150" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="242" y1="68" x2="170" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="100" y="162" width="100" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="150" y="187" text-anchor="middle" font-size="14" font-weight="600">You</text>
<text x="150" y="222" text-anchor="middle" font-size="13" font-weight="400">LR = 4 × 4 × 4 = 64</text>
<rect x="412" y="32" width="76" height="32" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="450" y="53" text-anchor="middle" font-size="14" font-weight="600">A</text>
<line x1="430" y1="64" x2="362" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="450" y1="64" x2="450" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="470" y1="64" x2="538" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="320" y="98" width="76" height="32" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="358" y="119" text-anchor="middle" font-size="14" font-weight="600">B</text>
<rect x="412" y="98" width="76" height="32" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="450" y="119" text-anchor="middle" font-size="14" font-weight="600">C</text>
<rect x="504" y="98" width="76" height="32" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="542" y="119" text-anchor="middle" font-size="14" font-weight="600">D</text>
<line x1="362" y1="130" x2="432" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="450" y1="130" x2="450" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="538" y1="130" x2="468" y2="160" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="400" y="162" width="100" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="450" y="187" text-anchor="middle" font-size="14" font-weight="600">You</text>
<text x="450" y="222" text-anchor="middle" font-size="13" font-weight="400">LR = 4 × 1 × 1 = 4</text>
<line x1="300" y1="10" x2="300" y2="225" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Three voices on both sides. Only the left side is three pieces of evidence.</figcaption>
</figure>

## Where it gets you

- **News.** Ten articles about the same event often trace back to a single wire report or one anonymous source. You feel like you've read ten confirmations. You've read one, ten times.
- **Social feeds.** "Everyone is saying..." Everyone in a feed that was selected to agree with itself.
- **Investing.** Five analysts recommend the same stock after reading the same company presentation.
- **Medicine.** Three doctors agree. Did each examine you, or did the second and third read the first one's notes?
- **Your own head.** This one's sneaky. You remember the same embarrassing moment fifty times and it starts to feel like fifty embarrassing moments.

There's nice research on this. Surowiecki's "wisdom of crowds" only works when people guess independently. Lorenz and colleagues ran experiments where people could see each other's estimates. The group's answers got closer together, people got more confident, and the accuracy of the crowd did not improve. More agreement, no more truth.

## How to check

Two quick questions:

1. **Where did each source get it?** Trace it back one step. Very often the branches join.
2. **Could they have disagreed?** If source B would have repeated A no matter what, B carries no information.

And the flip side, which I find useful: when you want real confirmation, go find a source that had a *different way of knowing*. A second measurement by a different method beats five repeats of the first.

## Habit

Count origins, not voices.

**References**

1. Surowiecki, J. (2004). *The Wisdom of Crowds*. Doubleday.
2. Lorenz, J., Rauhut, H., Schweitzer, F., and Helbing, D. (2011). How social influence can undermine the wisdom of crowd effect. *Proceedings of the National Academy of Sciences*, 108(22), 9020-9025.
3. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 4. Cambridge University Press.
