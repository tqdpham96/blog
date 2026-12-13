[category]: <> (Probability)
[date]: <> (2024/10/17)
[title]: <> (Base-Rate Neglect and the Anatomy of the Posterior (The test said positive. So what?))
[pandoc]: <> (--mathjax)

Hey, welcome. This is the first post in what's going to be a long series about Bayesian thinking. Not the "here's a formula, good luck" kind. More like: how do you actually change your mind properly, about anything? Medicine, money, people, your own life.

I want to start with the puzzle that got me hooked in the first place, because it's the cleanest example I know of how badly our intuition can fail, and how a tiny bit of structure fixes it.

## The puzzle

A disease affects 1% of people. There's a test for it. If you're sick, the test catches it 90% of the time. If you're healthy, it still comes back positive 9% of the time. You take the test and it's positive.

How worried should you be?

Take a second and actually guess a number. Seriously, it's more fun that way.

Most people say something like 80% or 90%. And it's not just "most people". In 2007, Gigerenzer and colleagues gave basically this exact problem, with these exact numbers, to around 160 gynecologists during a training session. Only about one in five picked the right answer. Years earlier, David Eddy had found doctors making the same kind of error when they interpreted mammograms, often off by roughly a factor of ten.

The real answer is around 9%. Yeah. Nine.

## Count people, not percentages

Forget formulas for a second and just imagine 1,000 people walking into a clinic.

- 10 of them are sick. The test catches 9 of those.
- 990 are healthy. About 9% of those, so 89 people, test positive anyway.

So 98 people walk out holding a positive result, and only 9 of them are actually sick.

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

When I first saw this laid out I felt slightly cheated, honestly. The test is "90% accurate"! How can a positive result mean only 9%? But look at the picture. The problem isn't the test. The problem is that healthy people outnumber sick people 99 to 1, so even a small error rate in the healthy group produces way more false alarms than the sick group produces true alarms.

## Now the formula, piece by piece

Same thing, written the official way:

$$P(\text{sick} \mid +) = \frac{P(+ \mid \text{sick})\,P(\text{sick})}{P(+)}$$

And the bottom part, $P(+)$, is just "all the ways to get a positive", added up:

$$P(+) = P(+ \mid \text{sick})\,P(\text{sick}) + P(+ \mid \text{healthy})\,P(\text{healthy})$$

Plug in the numbers:

$$P(\text{sick} \mid +) = \frac{0.9 \times 0.01}{0.9 \times 0.01 + 0.09 \times 0.99} = \frac{0.009}{0.0981} \approx 0.092$$

There are four named parts here, and you'll see them in every single post from now on, so let's meet them properly:

- **Prior**, $P(\text{sick})$. What you believed before the evidence showed up. Here, 1%.
- **Likelihood**, $P(+ \mid \text{sick})$. How well the evidence fits the idea. Here, 90%.
- **Evidence** (or "marginal likelihood"), $P(+)$. How common this evidence is overall, across every possible explanation. Here, about 9.8%.
- **Posterior**, $P(\text{sick} \mid +)$. What you should believe now. Here, about 9%.

I like to think of the posterior as "the share of the evidence that belongs to my hypothesis". Out of all the positive results floating around in the world (the 98 people), what fraction came from sick people? That's it. That's Bayes' theorem. Everything else is bookkeeping.

## Doctors have names for these

In medicine, the 90% is called **sensitivity** (how often the test catches real cases), the 91% is called **specificity** (how often it correctly clears healthy people), and the 9% we just computed is the **positive predictive value**, or PPV.

The thing to notice is that sensitivity and specificity belong to the *test*. The PPV doesn't. It depends on the test *and* on who's being tested. Here's the general formula with prevalence $p$:

$$\text{PPV} = \frac{\text{se} \cdot p}{\text{se} \cdot p + (1 - \text{sp})(1 - p)}$$

And here's what that looks like as you change how common the disease is:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Chance you are sick after a positive test, plotted against how common the disease is, for an okay test and a very good test" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="90" y1="200" x2="550" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="90" y1="200" x2="90" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="90" y="219" text-anchor="middle" font-size="11" font-weight="400">0.1%</text>
<line x1="260.4" y1="200" x2="260.4" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="260.4" y="219" text-anchor="middle" font-size="11" font-weight="400">1%</text>
<line x1="430.9" y1="200" x2="430.9" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="430.9" y="219" text-anchor="middle" font-size="11" font-weight="400">10%</text>
<line x1="550" y1="200" x2="550" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="550" y="219" text-anchor="middle" font-size="11" font-weight="400">50%</text>
<text x="320" y="237" text-anchor="middle" font-size="12" font-weight="400">how common the disease is (log scale)</text>
<line x1="90" y1="20" x2="90" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="85" y1="200" x2="90" y2="200" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="204" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="85" y1="110" x2="90" y2="110" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="114" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="85" y1="20" x2="90" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(46 110) rotate(-90)" text-anchor="middle" font-size="12">chance you are sick</text>
<path d="M90 198.2L92.3 198.2L94.6 198.1L96.9 198L99.2 198L101.5 197.9L103.8 197.9L106.1 197.8L108.4 197.7L110.7 197.6L113 197.6L115.3 197.5L117.6 197.4L119.9 197.3L122.2 197.3L124.5 197.2L126.8 197.1L129.1 197L131.4 196.9L133.7 196.8L136 196.7L138.3 196.6L140.6 196.5L142.9 196.4L145.2 196.3L147.5 196.2L149.8 196L152.1 195.9L154.4 195.8L156.7 195.7L159 195.5L161.3 195.4L163.6 195.3L165.9 195.1L168.2 195L170.5 194.8L172.8 194.6L175.1 194.5L177.4 194.3L179.7 194.1L182 194L184.3 193.8L186.6 193.6L188.9 193.4L191.2 193.2L193.5 193L195.8 192.8L198.1 192.5L200.4 192.3L202.7 192.1L205 191.8L207.3 191.6L209.6 191.3L211.9 191.1L214.2 190.8L216.5 190.5L218.8 190.2L221.1 190L223.4 189.7L225.7 189.3L228 189L230.3 188.7L232.6 188.4L234.9 188L237.2 187.7L239.5 187.3L241.8 186.9L244.1 186.5L246.4 186.1L248.7 185.7L251 185.3L253.3 184.9L255.6 184.4L257.9 184L260.2 183.5L262.5 183.1L264.8 182.6L267.1 182.1L269.4 181.6L271.7 181L274 180.5L276.3 179.9L278.6 179.4L280.9 178.8L283.2 178.2L285.5 177.6L287.8 177L290.1 176.3L292.4 175.7L294.7 175L297 174.3L299.3 173.6L301.6 172.9L303.9 172.1L306.2 171.4L308.5 170.6L310.8 169.8L313.1 169L315.4 168.2L317.7 167.4L320 166.5L322.3 165.6L324.6 164.7L326.9 163.8L329.2 162.9L331.5 161.9L333.8 161L336.1 160L338.4 159L340.7 158L343 156.9L345.3 155.9L347.6 154.8L349.9 153.7L352.2 152.6L354.5 151.4L356.8 150.3L359.1 149.1L361.4 147.9L363.7 146.7L366 145.5L368.3 144.3L370.6 143L372.9 141.7L375.2 140.4L377.5 139.1L379.8 137.8L382.1 136.5L384.4 135.1L386.7 133.7L389 132.3L391.3 130.9L393.6 129.5L395.9 128.1L398.2 126.7L400.5 125.2L402.8 123.8L405.1 122.3L407.4 120.8L409.7 119.3L412 117.8L414.3 116.3L416.6 114.8L418.9 113.3L421.2 111.7L423.5 110.2L425.8 108.7L428.1 107.1L430.4 105.6L432.7 104L435 102.5L437.3 100.9L439.6 99.4L441.9 97.8L444.2 96.3L446.5 94.7L448.8 93.2L451.1 91.6L453.4 90.1L455.7 88.5L458 87L460.3 85.5L462.6 84L464.9 82.5L467.2 81L469.5 79.5L471.8 78L474.1 76.5L476.4 75.1L478.7 73.6L481 72.2L483.3 70.7L485.6 69.3L487.9 67.9L490.2 66.5L492.5 65.2L494.8 63.8L497.1 62.5L499.4 61.1L501.7 59.8L504 58.5L506.3 57.2L508.6 56L510.9 54.7L513.2 53.5L515.5 52.3L517.8 51.1L520.1 49.9L522.4 48.8L524.7 47.7L527 46.5L529.3 45.4L531.6 44.4L533.9 43.3L536.2 42.2L538.5 41.2L540.8 40.2L543.1 39.2L545.4 38.2L547.7 37.3L550 36.4" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M90 183.8L92.3 183.3L94.6 182.8L96.9 182.3L99.2 181.8L101.5 181.3L103.8 180.8L106.1 180.3L108.4 179.7L110.7 179.1L113 178.6L115.3 178L117.6 177.3L119.9 176.7L122.2 176.1L124.5 175.4L126.8 174.8L129.1 174.1L131.4 173.4L133.7 172.7L136 171.9L138.3 171.2L140.6 170.4L142.9 169.7L145.2 168.9L147.5 168.1L149.8 167.2L152.1 166.4L154.4 165.5L156.7 164.7L159 163.8L161.3 162.8L163.6 161.9L165.9 161L168.2 160L170.5 159L172.8 158L175.1 157L177.4 156L179.7 155L182 153.9L184.3 152.8L186.6 151.7L188.9 150.6L191.2 149.5L193.5 148.4L195.8 147.2L198.1 146L200.4 144.8L202.7 143.6L205 142.4L207.3 141.2L209.6 139.9L211.9 138.7L214.2 137.4L216.5 136.1L218.8 134.8L221.1 133.5L223.4 132.2L225.7 130.9L228 129.6L230.3 128.2L232.6 126.9L234.9 125.5L237.2 124.1L239.5 122.8L241.8 121.4L244.1 120L246.4 118.6L248.7 117.2L251 115.8L253.3 114.4L255.6 113L257.9 111.6L260.2 110.1L262.5 108.7L264.8 107.3L267.1 105.9L269.4 104.5L271.7 103.1L274 101.7L276.3 100.3L278.6 98.9L280.9 97.5L283.2 96.1L285.5 94.7L287.8 93.4L290.1 92L292.4 90.6L294.7 89.3L297 87.9L299.3 86.6L301.6 85.3L303.9 84L306.2 82.7L308.5 81.4L310.8 80.1L313.1 78.9L315.4 77.6L317.7 76.4L320 75.1L322.3 73.9L324.6 72.7L326.9 71.6L329.2 70.4L331.5 69.2L333.8 68.1L336.1 67L338.4 65.9L340.7 64.8L343 63.7L345.3 62.7L347.6 61.6L349.9 60.6L352.2 59.6L354.5 58.6L356.8 57.7L359.1 56.7L361.4 55.8L363.7 54.9L366 54L368.3 53.1L370.6 52.2L372.9 51.4L375.2 50.5L377.5 49.7L379.8 48.9L382.1 48.1L384.4 47.3L386.7 46.6L389 45.9L391.3 45.1L393.6 44.4L395.9 43.7L398.2 43.1L400.5 42.4L402.8 41.8L405.1 41.1L407.4 40.5L409.7 39.9L412 39.3L414.3 38.7L416.6 38.2L418.9 37.6L421.2 37.1L423.5 36.6L425.8 36.1L428.1 35.6L430.4 35.1L432.7 34.6L435 34.2L437.3 33.7L439.6 33.3L441.9 32.9L444.2 32.4L446.5 32L448.8 31.6L451.1 31.3L453.4 30.9L455.7 30.5L458 30.2L460.3 29.8L462.6 29.5L464.9 29.2L467.2 28.9L469.5 28.5L471.8 28.2L474.1 28L476.4 27.7L478.7 27.4L481 27.1L483.3 26.9L485.6 26.6L487.9 26.4L490.2 26.1L492.5 25.9L494.8 25.7L497.1 25.4L499.4 25.2L501.7 25L504 24.8L506.3 24.6L508.6 24.4L510.9 24.2L513.2 24.1L515.5 23.9L517.8 23.7L520.1 23.6L522.4 23.4L524.7 23.2L527 23.1L529.3 22.9L531.6 22.8L533.9 22.7L536.2 22.5L538.5 22.4L540.8 22.3L543.1 22.1L545.4 22L547.7 21.9L550 21.8" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<line x1="260.4" y1="20" x2="260.4" y2="200" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
<circle cx="260.4" cy="183.5" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<text x="270.4" y="187.5" text-anchor="start" font-size="12" font-weight="600">9%</text>
<circle cx="260.4" cy="110" r="5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="270.4" y="114" text-anchor="start" font-size="12" font-weight="600">50%</text>
<line x1="110" y1="30" x2="132" y2="30" style="stroke:var(--red);stroke-width:3"/><text x="138" y="34" text-anchor="start" font-size="12" font-weight="400">okay test (90% / 91%)</text><line x1="110" y1="48" x2="132" y2="48" style="stroke:var(--blue);stroke-width:3"/><text x="138" y="52" text-anchor="start" font-size="12" font-weight="400">great test (99% / 99%)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same test, different crowd. A positive result means a lot more when the condition is common. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/01_base_rate.py">See the code</a></figcaption>
</figure>

Two things jump out at me from this chart.

First, the same "okay" test gives you 9% when the disease is rare (1%) but more like 50% when the disease is common (10%). So the identical positive result means something totally different in a random screening program versus in a clinic full of people who already have symptoms. Symptoms raise the prior. That's why doctors don't test everyone for everything.

Second, even a great test, 99% sensitive and 99% specific, only gets you to about 50% at a 1% base rate. That surprised me a lot when I first plotted it. "99% accurate" sounds like certainty. It isn't, unless the thing you're testing for is reasonably common.

## A second classic: the taxi

Here's another one from Kahneman and Tversky's work on how people handle base rates. A city has two taxi companies: 85% of cabs are Green, 15% are Blue. A cab was in a hit-and-run at night. A witness says it was Blue. Tests show the witness identifies colours correctly 80% of the time at night.

What's the chance it really was Blue?

People usually answer 80%. Run it through:

$$P(\text{Blue} \mid \text{says Blue}) = \frac{0.8 \times 0.15}{0.8 \times 0.15 + 0.2 \times 0.85} = \frac{0.12}{0.29} \approx 0.41$$

So it's actually *more likely to be Green*, even though a fairly reliable witness said Blue. There are just so many Green cabs that the witness's 20% error rate on them produces more "Blue" reports than the real Blue cabs do.

## Why our brains skip the prior

Psychologists call this **base rate neglect**, and the usual explanation is that we judge by resemblance. A positive test *looks like* a sick person. A witness saying Blue *looks like* a Blue cab. We answer the question "how well does the evidence match the story?" and then forget the question "how common was the story in the first place?".

Maya Bar-Hillel showed in 1980 that people do use base rates when the base rate feels *causally relevant*. For example, "Green cabs cause 85% of accidents" gets taken into account more than "85% of cabs are Green", even though mathematically both should matter. Our brains like causes, not counts.

The good news: Gigerenzer and Hoffrage showed in 1995 that just presenting the problem as counts ("9 out of 98") instead of percentages makes a huge share of people suddenly get it right. So the trick isn't being smarter. It's changing the format. Which is exactly why I started with the 1,000-people picture.

## What about a second test?

Here's a nice preview of where the series is going. Say you test positive, and then you take a second, independent test, also positive. Now what?

The trick is: **yesterday's posterior is today's prior**. After the first test you're at about 9.2%. Run the same formula again with 9.2% as the starting point:

$$\frac{0.9 \times 0.092}{0.9 \times 0.092 + 0.09 \times 0.908} \approx 0.50$$

Now it's a coin flip. A third positive would take you to about 91%. Evidence stacks up. I'll show you a much faster way to do this kind of chaining in the next post, it's basically one multiplication.

## This is not just about medicine

Once you see the pattern, it's everywhere.

- **Hiring.** A glowing reference letter feels like strong evidence. But nearly all reference letters are glowing, for great candidates and average ones alike. When "positive" is the default result, a positive result tells you almost nothing.
- **Security screening.** Imagine a system that flags "suspicious" travellers with 99% accuracy, looking for something that's one in a million. For every real case it catches, it flags around ten thousand innocent people. That's not a detail of the technology, it's arithmetic.
- **Money.** "This guy predicted the last crash." Okay, but out of thousands of people making loud predictions, how many would be right by luck alone? The base rate of lucky prophets is high.
- **Friends.** Someone didn't text back. Is she angry with you? Well, how often is a person just busy, compared to how often she's angry? The boring explanation starts with a massive head start.
- **Spam filters.** Your inbox does this every day. A word like "winner" is more common in spam, sure, but the filter also has to know what share of all your mail is spam to begin with.

## One habit to take away

Before you react to any piece of evidence, ask: *how common was this thing to begin with?* Better yet, translate it to people. "Out of 1,000 cases like this, how many would show this evidence, and how many of those are really what I'm worried about?"

That one question already puts you ahead of a lot of experts. And it's the foundation for everything else in this series.

Next time: a faster, cleaner way to do all of this in your head, using odds.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/01_base_rate.py"><code>01_base_rate.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Eddy, D. M. (1982). Probabilistic reasoning in clinical medicine: Problems and opportunities. In Kahneman, Slovic and Tversky (Eds.), *Judgment Under Uncertainty: Heuristics and Biases*. Cambridge University Press.
2. Gigerenzer, G., and Hoffrage, U. (1995). How to improve Bayesian reasoning without instruction: Frequency formats. *Psychological Review*, 102(4), 684-704.
3. Gigerenzer, G., Gaissmaier, W., Kurz-Milcke, E., Schwartz, L. M., and Woloshin, S. (2007). Helping doctors and patients make sense of health statistics. *Psychological Science in the Public Interest*, 8(2), 53-96.
4. Tversky, A., and Kahneman, D. (1982). Evidential impact of base rates. In Kahneman, Slovic and Tversky (Eds.), *Judgment Under Uncertainty: Heuristics and Biases*. Cambridge University Press.
5. Bar-Hillel, M. (1980). The base-rate fallacy in probability judgments. *Acta Psychologica*, 44(3), 211-233.
