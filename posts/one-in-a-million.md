[category]: <> (Foundations)
[date]: <> (2025/02/26)
[title]: <> (One in a million is not what you think)
[pandoc]: <> (--mathjax)

Today's post is about a mistake that has put real people in prison. So, a bit heavier than usual.

Picture a trial. An expert says: "The chance that a random innocent person would match this DNA sample is one in a million." The jury hears: "There's a one in a million chance he's innocent."

Those two sentences sound the same. They are not even close.

## Two different questions

$$P(\text{match} \mid \text{innocent}) \quad \neq \quad P(\text{innocent} \mid \text{match})$$

The first one is what the expert measured. The second one is what the jury needs. To get from one to the other you need, guess what, the prior.

Say the crime happened in a city where 5 million people could in principle have done it, and the match is the *only* evidence. With a one-in-a-million match rate, you'd expect about 5 innocent people in that city to match by pure chance. Plus the one guilty person. Six matching people, and the suspect is one of them.

$$P(\text{guilty} \mid \text{match}) \approx \frac{1}{1 + 5{,}000{,}000 \times 10^{-6}} = \frac{1}{6}$$

So not 99.9999% guilty. About 17%.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 200" role="img" aria-label="In a city of 5 million, a one in a million match leaves about six matching people, only one of them guilty" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="150" y="10" width="300" height="46" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="300" y="38" text-anchor="middle" font-size="14" font-weight="600">5,000,000 possible people</text>
<line x1="300" y1="56" x2="300" y2="84" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="310" y="75" text-anchor="start" font-size="12" font-weight="400">match rate: 1 in a million</text>
<circle cx="175" cy="120" r="16" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="225" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="275" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="325" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="375" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="425" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<text x="175" y="160" text-anchor="middle" font-size="12" font-weight="400">guilty</text>
<text x="325" y="160" text-anchor="middle" font-size="12" font-weight="400">5 innocent people who match by chance</text>
<text x="300" y="188" text-anchor="middle" font-size="14" font-weight="600">1 guilty out of 6 matches: about 17%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">With no other evidence, a one-in-a-million match in a big city is nowhere near proof.</figcaption>
</figure>

Of course, real cases have other evidence, and that changes the prior a lot. If the suspect was also seen near the scene, the pool is no longer 5 million. That's fine, that's Bayes working. The point is only that the match number on its own doesn't answer the question.

This is called the **prosecutor's fallacy**, a name from a 1987 paper by Thompson and Schumann.

## It really happened

In 1999 in the UK, Sally Clark was convicted of murdering her two baby sons. An expert witness told the court that the chance of two cot deaths in a family like hers was 1 in 73 million. The Royal Statistical Society later put out a public statement saying the figure had no statistical basis, and that even a correct figure would be easy to misread in exactly the way I described above. Her conviction was overturned in 2003.

## You do this too (so do I)

The courtroom version is dramatic, but the everyday version is the same shape:

- "Most successful founders are risk-takers" does not mean "most risk-takers become successful founders".
- "Almost all people with this illness have headaches" does not mean "almost all people with headaches have this illness". Thank goodness.
- "Liars avoid eye contact" (even if true) does not mean "people who avoid eye contact are lying".

Every time, somebody flipped the conditional and forgot how big the innocent, healthy, boring group is.

## Habit

When you hear "the chance of seeing this if X is false is tiny", say back to yourself: "Okay, and how many not-X cases are out there?" If that number is huge, tiny times huge can still be a crowd.

**References**

1. Thompson, W. C., and Schumann, E. L. (1987). Interpretation of statistical evidence in criminal trials: The prosecutor's fallacy and the defense attorney's fallacy. *Law and Human Behavior*, 11(3), 167-187.
2. Royal Statistical Society (2001). Statement regarding statistical issues in the Sally Clark case. News release, 23 October 2001.
