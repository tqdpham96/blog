[category]: <> (Foundations)
[date]: <> (2024/10/17)
[title]: <> (The test said positive. So what?)
[pandoc]: <> (--mathjax)

Hey, welcome. This is the first post in what's going to be a long series about Bayesian thinking. I want to start with the puzzle that got me hooked in the first place.

A disease affects 1% of people. There's a test for it. If you're sick, the test catches it 90% of the time. If you're healthy, it still comes back positive 9% of the time. You take the test and it's positive. How worried should you be?

Most people say "about 90%". Doctors too, by the way. Eddy ran a version of this on physicians back in 1982 and most of them were off by roughly a factor of ten. The real answer is around 9%. Yeah. Nine.

## Count people, not percentages

Forget formulas for a second and just imagine 1,000 people.

- 10 of them are sick. 9 of those test positive.
- 990 are healthy. About 89 of those test positive anyway.

So 98 people are walking around with a positive result, and only 9 of them are actually sick.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Out of 1000 people, 98 test positive and only 9 of them are sick" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="40" y="12" width="200" height="46" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="140" y="40" text-anchor="middle" font-size="14" font-weight="600">10 sick</text>
<rect x="360" y="12" width="200" height="46" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="460" y="40" text-anchor="middle" font-size="14" font-weight="600">990 healthy</text>
<line x1="140" y1="58" x2="140" y2="104" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="460" y1="58" x2="460" y2="104" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="150" y="86" text-anchor="start" font-size="12" font-weight="400">90% test positive</text>
<text x="470" y="86" text-anchor="start" font-size="12" font-weight="400">9% test positive</text>
<rect x="40" y="106" width="200" height="46" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="140" y="134" text-anchor="middle" font-size="14" font-weight="600">9 true positives</text>
<rect x="360" y="106" width="200" height="46" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="460" y="134" text-anchor="middle" font-size="14" font-weight="600">89 false alarms</text>
<line x1="140" y1="152" x2="262" y2="196" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="460" y1="152" x2="338" y2="196" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="160" y="198" width="280" height="54" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="300" y="222" text-anchor="middle" font-size="14" font-weight="600">98 positive results</text><text x="300" y="240" text-anchor="middle" font-size="12" font-weight="400">only 9 are sick, so about 9%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">1,000 people, one test. The healthy group is so big that its small error rate swamps everything.</figcaption>
</figure>

## Now the formula

Same thing, written the fancy way:

$$P(\text{sick} \mid +) = \frac{P(+ \mid \text{sick})\,P(\text{sick})}{P(+)} = \frac{0.9 \times 0.01}{0.9 \times 0.01 + 0.09 \times 0.99} \approx 0.092$$

Three parts, and you'll see them in every post from here on:

- **Prior**, $P(\text{sick})$: what you believed before the evidence showed up.
- **Likelihood**, $P(+ \mid \text{sick})$: how well the evidence fits the idea.
- **Posterior**, $P(\text{sick} \mid +)$: what you should believe now.

The mistake almost everybody makes is skipping the prior. It even has a name: base rate neglect.

## This is not just about medicine

Once you see it, it's everywhere.

- **Hiring.** A glowing reference letter feels like strong evidence. But nearly all reference letters are glowing, for great people and average people alike. The base rate of "glowing" is huge, so the letter tells you little.
- **Money.** "This stock tip came from a guy who was right last time." Okay, but how many tipsters were right last time by pure luck? A lot.
- **Friends.** Someone didn't text back. Is she angry at you? Well, how often is a person simply busy, compared to how often she's angry? The boring explanation starts with a massive head start.

Gigerenzer and Hoffrage showed something I find kind of beautiful: when you give people the same problem as counts (9 out of 98) and not as percentages, most of them suddenly get it right. So the trick isn't being smarter. It's changing the format.

## One habit to take away

Before you react to any piece of evidence, ask: *how common was this thing to begin with?* That's it. That one question already puts you ahead of a lot of experts.

**References**

1. Eddy, D. M. (1982). Probabilistic reasoning in clinical medicine: Problems and opportunities. In Kahneman, Slovic and Tversky (Eds.), *Judgment Under Uncertainty: Heuristics and Biases*. Cambridge University Press.
2. Gigerenzer, G., and Hoffrage, U. (1995). How to improve Bayesian reasoning without instruction: Frequency formats. *Psychological Review*, 102(4), 684-704.
3. Kahneman, D. (2011). *Thinking, Fast and Slow*. Farrar, Straus and Giroux.
