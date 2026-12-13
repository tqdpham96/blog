[category]: <> (Probability)
[date]: <> (2024/11/05)
[title]: <> (The Odds Form of Bayes' Theorem and Likelihood Ratios (Odds are easier than you think))
[pandoc]: <> (--mathjax)

Last time we solved the medical test puzzle by counting 1,000 imaginary people. That works, and honestly it's the best way to *understand* what's going on. But it's slow. You can't draw a tree diagram every time your friend says something surprising at dinner.

So today I want to show you the version of Bayes' rule I actually use in my head. It's basically one multiplication. Once it clicks, you'll start seeing "likelihood ratios" everywhere, and I promise that's a fun way to live.

## Switch from probability to odds

Odds are just "how many for, how many against". If something has a 20% chance, that's 1 to 4: one way it happens for every four ways it doesn't. A 50% chance is 1 to 1. A 1% chance is 1 to 99. Bookmakers have been using this for centuries, so it can't be that scary.

Converting back and forth:

$$O = \frac{p}{1-p} \qquad\qquad p = \frac{O}{1+O}$$

## The rule

Write Bayes' theorem for the hypothesis $H$, then write it again for "not H", and divide one by the other. The annoying bottom part, $P(E)$, appears in both and cancels out. What's left is this:

$$\frac{P(H \mid E)}{P(\neg H \mid E)} = \frac{P(E \mid H)}{P(E \mid \neg H)} \times \frac{P(H)}{P(\neg H)}$$

In words:

**new odds = likelihood ratio × old odds**

The middle piece, the likelihood ratio (LR), is the star of the show. It asks one very specific question: *how much more likely is this evidence if my idea is true, compared to if it's false?*

I love that the LR is a property of the evidence alone. It doesn't care what you believed before. It's just "how strong is this clue?". The prior is your business, the LR is the clue's business. Bayes simply multiplies them.

## The test puzzle again, in ten seconds

- Old odds of being sick: 1 to 99.
- LR of a positive test: $0.9 / 0.09 = 10$.
- New odds: 10 to 99. That's 10 out of 109, about 9%.

Same answer as last time. No table, no tree.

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

And the second positive test from last time? Just multiply by 10 again. 100 to 99. Basically 50-50. A third: 1,000 to 99, so about 91%. This is why I said chaining becomes trivial.

## Negative results have a likelihood ratio too

Here's something I didn't appreciate for a long time. A *negative* test result is also evidence, and it has its own LR:

$$\text{LR}^{+} = \frac{\text{sensitivity}}{1 - \text{specificity}} \qquad\qquad \text{LR}^{-} = \frac{1 - \text{sensitivity}}{\text{specificity}}$$

For our test: $\text{LR}^{-} = 0.1 / 0.91 \approx 0.11$. A negative result divides your odds by about 9. If you started at 1 to 99, you end up around 1 to 900. Very reassuring.

Clinicians actually use these numbers. Back in 1975, Terrence Fagan published a little chart in the *New England Journal of Medicine*, now called the Fagan nomogram: you put a ruler through the pre-test probability and the test's LR, and read off the post-test probability. It's Bayes' theorem as a piece of cardboard. I find that delightful.

## How strong is a clue, really?

Here's the part that changed how I think. Every piece of evidence in your life has an LR, whether or not you ever compute it. And you can roughly guess it.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 225" role="img" aria-label="A log scale of likelihood ratios from 0.1 to a million with everyday examples placed along it" font-family="Roboto, sans-serif" fill="currentColor">
<rect x="108" y="98" width="41.1" height="24" rx="4" style="fill:var(--surface);stroke:var(--divider)"/>
<line x1="40" y1="110" x2="560" y2="110" style="stroke:var(--muted);stroke-width:2"/>
<line x1="60" y1="104" x2="60" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="60" y="132" text-anchor="middle" font-size="11" font-weight="400">0.1</text>
<line x1="128.6" y1="104" x2="128.6" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="128.6" y="132" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="197.1" y1="104" x2="197.1" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="197.1" y="132" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="265.7" y1="104" x2="265.7" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="265.7" y="132" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="334.3" y1="104" x2="334.3" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="334.3" y="132" text-anchor="middle" font-size="11" font-weight="400">1k</text>
<line x1="402.9" y1="104" x2="402.9" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="402.9" y="132" text-anchor="middle" font-size="11" font-weight="400">10k</text>
<line x1="471.4" y1="104" x2="471.4" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="471.4" y="132" text-anchor="middle" font-size="11" font-weight="400">100k</text>
<line x1="540" y1="104" x2="540" y2="116" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="132" text-anchor="middle" font-size="11" font-weight="400">1M</text>
<line x1="62.7" y1="62" x2="62.7" y2="104" style="stroke:var(--green);stroke-width:1"/>
<circle cx="62.7" cy="110" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<text x="56.7" y="40" text-anchor="start" font-size="12" font-weight="600">clean negative test</text>
<text x="56.7" y="56" text-anchor="start" font-size="12" font-weight="400">0.11</text>
<line x1="130.6" y1="116" x2="130.6" y2="152" style="stroke:var(--muted);stroke-width:1"/>
<circle cx="130.6" cy="110" r="6" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/>
<text x="130.6" y="168" text-anchor="middle" font-size="12" font-weight="600">looked nervous: about 1</text>
<text x="130.6" y="184" text-anchor="middle" font-size="11" font-weight="400">(the useless zone)</text>
<line x1="161.5" y1="62" x2="161.5" y2="104" style="stroke:var(--yellow);stroke-width:1"/>
<circle cx="161.5" cy="110" r="6" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/>
<text x="165.5" y="40" text-anchor="start" font-size="12" font-weight="600">friend recommends it</text>
<text x="165.5" y="56" text-anchor="start" font-size="12" font-weight="400">3</text>
<line x1="197.1" y1="116" x2="197.1" y2="152" style="stroke:var(--blue);stroke-width:1"/>
<circle cx="197.1" cy="110" r="6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="205.1" y="168" text-anchor="start" font-size="12" font-weight="600">decent test: 10</text>
<line x1="540" y1="62" x2="540" y2="104" style="stroke:var(--red);stroke-width:1"/>
<circle cx="540" cy="110" r="6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<text x="546" y="40" text-anchor="end" font-size="12" font-weight="600">DNA match</text>
<text x="546" y="56" text-anchor="end" font-size="12" font-weight="400">a million</text>
<text x="300" y="214" text-anchor="middle" font-size="12" font-weight="400">likelihood ratio (log scale): how much more likely the evidence is if the idea is true</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Every piece of evidence gets a strength number. Anything near 1 should barely move you, however vivid it feels.</figcaption>
</figure>

| Likelihood ratio | What it means | Example |
|---|---|---|
| around 1 | useless | "he looked nervous in court" |
| 1.5 to 3 | weak hint | a friend of a friend recommends it |
| 10 | solid evidence | a decent medical test |
| 100 | strong | a fingerprint match, a signed contract |
| a million and up | overwhelming | a clean DNA match |

Look at that first row. Why is "looked nervous" close to 1? Because innocent people sitting in a courtroom are nervous too! The evidence is almost equally likely under both stories, so it shouldn't move you at all. And yet juries are moved by it all the time, because it *feels* like it means something.

Same thing in dating, which is honestly one of my favourite places to apply this. "They replied really fast!" feels like a great sign. But polite people who aren't interested also reply fast. If interested people reply fast 60% of the time and uninterested polite people reply fast 40% of the time, the LR is 1.5. Nice, a little nudge. Don't plan the wedding.

## More than two hypotheses

The odds form is perfect for "is it A or not A?". But life usually has more than two options. The good news is that the same idea works: multiply each option's prior by how well it predicts the evidence, then rescale so everything adds up to 100%.

$$P(H_i \mid E) = \frac{P(E \mid H_i)\,P(H_i)}{\sum_j P(E \mid H_j)\,P(H_j)}$$

Example. My laptop has been slow. My guesses: too many browser tabs (70%), a dying hard drive (25%), some kind of malware (5%). Then I notice the fan is screaming. How likely is a loud fan under each story? Tabs: quite likely, say 0.8. Dying drive: not really, 0.2. Malware secretly mining something: very likely, 0.9.

Multiply: tabs $0.7 \times 0.8 = 0.56$, drive $0.25 \times 0.2 = 0.05$, malware $0.05 \times 0.9 = 0.045$. Total is 0.655. Rescale:

- Tabs: 0.56 / 0.655, about 85%
- Drive: about 8%
- Malware: about 7%

The loud fan barely changed the ranking, but it did more than double the malware suspicion. Good to know. I closed some tabs, and also ran a scan. (It was the tabs. It's always the tabs.)

## Consistent is not the same as diagnostic

Here's a lesson I picked up from an unexpected place: a CIA training book. Richards Heuer, in *Psychology of Intelligence Analysis*, describes a method called Analysis of Competing Hypotheses. One of its core ideas is that analysts get fooled by evidence that is **consistent** with their favourite theory but equally consistent with all the others.

In LR terms: a piece of evidence that fits every hypothesis has an LR near 1 for every comparison. It's worthless for telling them apart, no matter how much of it you collect. The useful evidence is the stuff that fits one story much better than another. Heuer's advice was to deliberately look for evidence that would *disprove* hypotheses, not evidence that supports them.

I think about this a lot with job interviews. "The candidate seemed confident and articulate." Okay, but do good hires seem confident more often than bad hires? Confident people who can't do the job are everywhere. The LR might be close to 1. "The candidate solved a problem very like the actual job, on the spot"? That one has a real LR.

## Two traps with likelihood ratios

Two mistakes I made a lot when I started using this stuff.

**Trap one: forgetting what "not H" means.** The bottom of the LR is "how likely is this evidence if my idea is false?". But "false" is usually a whole crowd of other explanations, not one. If I think my coworker is upset with me because she was short in a meeting, the alternative isn't "she's perfectly happy". It's "she's tired", "she's stressed about a deadline", "she's always like that in meetings", "she's upset with someone else". Each of those makes a short reply quite likely. When you add them up properly, $P(E \mid \neg H)$ is high, and the LR shrinks toward 1. The more creative you are about alternatives, the more honest your LRs get.

**Trap two: using the same evidence twice.** It's tempting to say "she was short in the meeting (LR 2), and she didn't smile at me (LR 2), and she left early (LR 2), so that's 8 to 1!". But if all three come from the same underlying fact (she had a terrible morning), they're not three clues. They're one clue showing up three times. I'll do a whole post on this later, because it's sneaky and it's everywhere.

## The question to steal

Whenever someone gives you a "sign" that something is true, don't ask "does this fit my theory?". Almost anything fits. Ask this:

*Would I see this just as often if my theory were wrong?*

If yes, the LR is about 1 and the evidence is worth nothing, no matter how vivid or emotional it feels. If no, if this would be really weird under the alternative, then it's strong evidence and you should move.

That one question has saved me from more bad decisions than any other single idea in this series. Next time I'll show you what happens when you have lots of clues, and why the best way to add them up is literally to add them up.

**References**

1. Good, I. J. (1950). *Probability and the Weighing of Evidence*. Charles Griffin.
2. Fagan, T. J. (1975). Nomogram for Bayes's theorem. *New England Journal of Medicine*, 293(5), 257.
3. Heuer, R. J. (1999). *Psychology of Intelligence Analysis*. Center for the Study of Intelligence, CIA.
4. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 4. Cambridge University Press.
