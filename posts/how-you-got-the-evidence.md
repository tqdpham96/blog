[category]: <> (Probability)
[date]: <> (2025/08/30)
[title]: <> (The Data-Generating Process, Selection Effects and the Monty Hall Problem (It matters how you got the evidence))
[pandoc]: <> (--mathjax)

Okay, time for the most argued-about puzzle in all of probability. You probably know it. If you don't, lucky you, you get to be annoyed by it for the first time.

Three doors. A car behind one, goats behind the other two. You pick door 1. The host, who knows where the car is, opens door 3 and shows you a goat. He offers you the chance to switch to door 2. Should you?

Yes. Switching wins two times out of three.

When Marilyn vos Savant printed that answer in her magazine column in 1990, she got thousands of angry letters, a good number of them from people with PhDs, some telling her she was the goat. She was right. The puzzle itself goes back further, to a 1975 letter by Steve Selvin in *The American Statistician*, and Jason Rosenhouse later wrote a whole book about it (an entire book, about three doors!).

I don't want to just re-explain Monty Hall. I want to use it to make a much bigger point, one that I think is underrated: **evidence isn't just what you saw. It's also the process that put it in front of you.**

## Let Bayes settle it

The trick is to stop looking at the goat and start looking at the **host's behaviour**. The evidence isn't "door 3 has a goat". The evidence is "the host *chose to open* door 3".

How likely is that choice, under each possibility for where the car is?

| Car is behind | Chance host opens door 3 |
|---|---|
| Door 1 (your pick) | 1/2, he can open either goat door |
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

If that still feels wrong, try the 100-door version. You pick door 1. The host, who knows everything, opens 98 of the other doors, all goats, carefully leaving door 57 closed. Do you really think your original random pick is as good as the one door he went out of his way to skip?

## Change the host, change the answer

Now here's the part I really want you to notice. Imagine a clumsy host who has no idea where the car is. He trips, door 3 flies open, and there happens to be a goat. Exactly the same thing in front of your eyes: door 1 chosen, door 3 open, goat visible.

But now the likelihoods change. A random trip opens door 3 with the same probability whether the car is behind door 1 or door 2. So:

$$P(\text{car at 2} \mid \text{random reveal of goat at 3}) = \frac{1}{2}$$

Switching gives you only 50%. Same observation, different process, different conclusion.

In general terms: when you see data $x$, the right likelihood isn't just "how likely is $x$ under each hypothesis". It's "how likely is it that *I would end up seeing* $x$ under each hypothesis", which includes how the data was selected:

$$P(\text{I see } x \mid H) \propto P(x \mid H) \times P(\text{selected} \mid x, H)$$

When the selection depends on the hypothesis, like the host avoiding the car, it changes everything. When it doesn't, like a random trip, it drops out. Statisticians call the whole thing, data plus selection, the **data-generating process**. My one-line summary of this post: *always model the data-generating process.*

## The planes that came back

During World War II, the statistician Abraham Wald worked with a group at Columbia University analyzing military problems. A famous story (later retold in many forms, and the details have been embellished over time) is about bombers returning from missions with bullet holes mostly on the wings and tail. The obvious move: add armour where the holes are.

Wald's point was the opposite: armour the places with *no* holes, like the engines. The planes hit there weren't in the data. They didn't come back. The holes you can see are, almost by definition, the holes a plane can survive. Wald's actual technical work on aircraft survivability was more mathematical than the story suggests, and Marc Mangel and Francisco Samaniego wrote a nice paper reconstructing it.

That's the data-generating process again. The filter (surviving the mission) is correlated with exactly the thing you're trying to learn about (where hits are deadly).

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="A filter diagram: many attempts, both wins and losses, go in; only the winners come out the other side to be seen" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="110" y="22" text-anchor="middle" font-size="14" font-weight="600">What happened</text>
<text x="300" y="22" text-anchor="middle" font-size="14" font-weight="600">The filter</text>
<text x="490" y="22" text-anchor="middle" font-size="14" font-weight="600">What you hear about</text>
<rect x="20" y="36" width="180" height="120" rx="8" style="fill:var(--surface);stroke:var(--divider)"/>
<circle cx="36" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="52.5" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="69" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="85.5" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="102" cy="52" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="118.5" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="135" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="151.5" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="168" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="184.5" cy="52" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="36" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="52.5" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="69" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="85.5" cy="69.5" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="102" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="118.5" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="135" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="151.5" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="168" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="184.5" cy="69.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="36" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="52.5" cy="87" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="69" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="85.5" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="102" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="118.5" cy="87" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="135" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="151.5" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="168" cy="87" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="184.5" cy="87" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="36" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="52.5" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="69" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="85.5" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="102" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="118.5" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="135" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="151.5" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="168" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="184.5" cy="104.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="36" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="52.5" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="69" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="85.5" cy="122" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="102" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="118.5" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="135" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="151.5" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="168" cy="122" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="184.5" cy="122" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="36" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="52.5" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="69" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="85.5" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="102" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="118.5" cy="139.5" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="135" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="151.5" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="168" cy="139.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2" opacity="0.7"/><circle cx="184.5" cy="139.5" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<path d="M240 50 L360 80 L360 112 L240 142 Z" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:2"/>
<text x="300" y="92" text-anchor="middle" font-size="12" font-weight="600">only</text>
<text x="300" y="108" text-anchor="middle" font-size="12" font-weight="600">survivors speak</text>
<line x1="200" y1="96" x2="238" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="360" y1="96" x2="398" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="400" y="36" width="180" height="120" rx="8" style="fill:var(--surface);stroke:var(--divider)"/>
<circle cx="420" cy="62" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="447" cy="62" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="474" cy="62" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="501" cy="62" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="528" cy="62" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="555" cy="62" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="420" cy="90" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="447" cy="90" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="474" cy="90" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<text x="110" y="180" text-anchor="middle" font-size="12" font-weight="400">60 attempts, about 1 in 5 wins</text>
<text x="490" y="180" text-anchor="middle" font-size="12" font-weight="400">only wins, so "it always works"</text>
<text x="300" y="215" text-anchor="middle" font-size="12" font-weight="600">Ask what the filter removed before you trust what got through.</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Survivorship bias: the process that delivers evidence to you can delete exactly the cases you needed.</figcaption>
</figure>

## Selection effects everywhere

Once you start looking for filters between the world and your eyes, you find them everywhere.

- **Advice from successful people.** You're only hearing from the planes that came back. "I dropped out and followed my passion" might be great advice, or the thousand people who did the same and failed just aren't giving talks.
- **Mutual funds.** Databases of fund performance used to include only funds still in business. Funds that did badly got closed or merged, and disappeared from the record. So the average historical performance looked better than what investors actually got. Edwin Elton, Martin Gruber and Christopher Blake measured this survivorship bias in a 1996 paper.
- **"Why is my lane always slower?"** Philosopher Nick Bostrom pointed out a neat one: you spend more time in slow lanes (that's what slow means), and while you're in one, you're being passed a lot. So a random moment of your driving life is disproportionately a moment in a slow lane. Your experience is a biased sample of the road.
- **The friendship paradox.** On average, your friends have more friends than you do. Not because you're unpopular, but because popular people show up in many people's friend lists, so they're over-represented when you sample "a friend". Scott Feld showed this in 1991. It's true for almost everyone, which is oddly comforting.
- **The waiting paradox.** Buses come every 10 minutes on average, but you seem to wait longer than 5. If the gaps vary, you're more likely to arrive during a long gap than a short one, simply because long gaps take up more time. Allen Downey calls this the inspection paradox and argues it's everywhere: class sizes, prison sentences, even how crowded a gym feels.
- **Reviews.** Who writes reviews? Mostly the thrilled and the furious. The quietly satisfied majority is filtered out.
- **"I've never had a problem doing it this way."** Sure. The people who had the problem aren't at this dinner.

## A practical framework

When I'm handed some evidence and want to reason about it properly, I ask three questions:

1. **Who or what chose to show me this?** A host, an algorithm, a journalist, my own memory?
2. **Did that choice depend on the answer?** Monty avoided the car. Newsfeeds favour surprising stories. My memory favours vivid examples.
3. **What would I have seen if the answer were different?** If I'd have seen the same thing either way, the evidence is weak. If the filter would have hidden the opposite, then what got through tells me less than it seems.

## Habit

For any evidence, ask one extra question: *what process put this in front of me, and what would that process have hidden?* It's the single question that most improved my reading of news, advice and statistics.

**References**

1. Selvin, S. (1975). A problem in probability (letter to the editor). *The American Statistician*, 29(1), 67.
2. Rosenhouse, J. (2009). *The Monty Hall Problem: The Remarkable Story of Math's Most Contentious Brain Teaser*. Oxford University Press.
3. Mangel, M., and Samaniego, F. J. (1984). Abraham Wald's work on aircraft survivability. *Journal of the American Statistical Association*, 79(386), 259-267.
4. Elton, E. J., Gruber, M. J., and Blake, C. R. (1996). Survivorship bias and mutual fund performance. *The Review of Financial Studies*, 9(4), 1097-1120.
5. Feld, S. L. (1991). Why your friends have more friends than you do. *American Journal of Sociology*, 96(6), 1464-1477.
6. Bostrom, N. (2002). *Anthropic Bias: Observation Selection Effects in Science and Philosophy*. Routledge.
