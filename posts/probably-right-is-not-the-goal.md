[category]: <> (Probability)
[date]: <> (2026/05/21)
[title]: <> (Bayesian Decision Theory, Loss Functions and the Value of Information (Being probably right is not the goal))
[pandoc]: <> (--mathjax)

Sixteen posts about beliefs. How to form them, update them, combine them, compute them. Time to actually *do* something with them.

Here's a question to start. The forecast says 20% chance of rain. Do you take an umbrella?

If your rule is "go with the most likely outcome", you leave it at home, since 80% says dry. And one day in five you get soaked. Is that a good rule? It depends completely on what's at stake, and that's today's whole point: **beliefs alone don't tell you what to do. You also need to know what each mistake costs.**

## The rule

Bayesian decision theory says: pick the action with the best expected outcome under your posterior beliefs.

$$a^* = \arg\max_a \sum_s P(s \mid \text{data})\,U(a, s)$$

Scary notation, simple meaning. For each thing you could do ($a$), go through each way the world might be ($s$), weigh how good the result would be ($U$, for utility) by how likely that world is, and add up. Pick the action with the highest total.

Leonard Savage put this on solid foundations in his 1954 book *The Foundations of Statistics*. He showed that if your choices follow a few reasonable consistency rules, then you are acting *as if* you have probabilities and utilities and are maximizing this expected value. So in a sense, this isn't one method among many. It's what consistent choice looks like.

## The threshold for a precaution

For a yes-or-no precaution, the formula boils down to something tiny. Let $C$ be the cost of taking the precaution and $L$ the loss if the bad thing happens and you're unprotected. Then take the precaution when

$$p \times L > C \quad\Longleftrightarrow\quad p > \frac{C}{L}$$

Umbrella: carrying it is a small annoyance, call it 1. Getting drenched on the way to an important meeting, call it 10. Threshold: $1/10$. At a 20% chance of rain, you take it. Easy.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 130" role="img" aria-label="A probability bar from 0 to 100 percent with the decision threshold at 10 percent; the forecast of 20 percent falls in the carry-it zone" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="60" y="50" width="48" height="30" rx="2" style="fill:var(--yellow)"/>
<rect x="108" y="50" width="432" height="30" rx="2" style="fill:var(--blue)"/>
<line x1="108" y1="38" x2="108" y2="92" style="stroke:var(--red);stroke-width:2.5"/>
<text x="108" y="30" text-anchor="start" font-size="12" font-weight="600">threshold = C / L = 10%</text>
<text x="84" y="106" text-anchor="middle" font-size="12" font-weight="400">skip it</text>
<text x="324" y="106" text-anchor="middle" font-size="12" font-weight="400">carry the umbrella</text>
<circle cx="156" cy="65" r="7" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<text x="170" y="70" text-anchor="start" font-size="12" font-weight="600">forecast: 20%</text>
<text x="60" y="124" text-anchor="middle" font-size="11" font-weight="400">0%</text>
<text x="540" y="124" text-anchor="middle" font-size="11" font-weight="400">100%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The threshold sits where the costs put it, and it is often nowhere near 50%.</figcaption>
</figure>

## The threshold is almost never 50%

This is the part people miss. We talk as if the question is "is it more likely than not?". But look:

- **Seatbelt.** Chance of a crash on any given trip: tiny. Cost of buckling up: basically zero. Loss if you crash without it: enormous. So you buckle up for a risk far below 1%.
- **Backing up your files.** Same shape. Low probability, cheap precaution, painful loss.
- **Smoke detectors** are *designed* to be wrong most of the time. A false alarm is annoying. A missed fire is catastrophic. So the threshold is set very low on purpose, and the burnt-toast alarms are the price.
- **Going the other way: convicting someone of a crime.** Here acting wrongly, punishing an innocent person, is the terrible outcome. So we demand a probability far above 50%. "Beyond reasonable doubt" is a statement about *costs*, not only about evidence. William Blackstone's old line that it's better for ten guilty people to go free than for one innocent person to suffer is, in this language, a loss ratio of 10 to 1.
- **Applying for a long-shot job.** 5% chance, an hour of your time, a potentially life-changing upside. Apply!

That last one matters a lot to me. Many people don't try things because "it probably won't work". Correct! It probably won't. That was never the question.

## Loss functions and best guesses

Decision theory also answers a question that sounds purely statistical: what single number should I report as my "best guess"?

It depends on how you're penalized for being wrong, the **loss function**:

- If being off by 2 is four times as bad as being off by 1 (squared error), your best guess is the **mean** of your posterior.
- If being off by 2 is just twice as bad (absolute error), your best guess is the **median**.
- If you only care about being exactly right, your best guess is the **mode**, the peak.

And if over-guessing and under-guessing cost different amounts, it's neither. Your best guess is a **quantile**. If each unit of under-guessing costs $c_u$ and each unit of over-guessing costs $c_o$, the best guess is the quantile at

$$q^* = \frac{c_u}{c_u + c_o}$$

Operations researchers know this as the **newsvendor problem**: how many newspapers to stock when unsold ones are wasted and missing sales loses profit.

Here's my favourite everyday version. How early should you leave for the airport? Say the trip usually takes 40 minutes, but it varies. Arriving early costs you some boring minutes at the gate. Arriving late costs you the flight. If a minute of being late is, roughly, 19 times worse than a minute of waiting, then $q^* = 19/20 = 0.95$. You should plan for the 95th percentile of travel time, not the typical one:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 240" role="img" aria-label="A skewed distribution of travel time to the airport, with the median at 40 minutes and the 95th percentile at about 60 minutes" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="170" x2="550" y2="170" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="95" y1="170" x2="95" y2="175" style="stroke:var(--muted);stroke-width:1.5"/><text x="95" y="189" text-anchor="middle" font-size="11" font-weight="400">20</text>
<line x1="235" y1="170" x2="235" y2="175" style="stroke:var(--muted);stroke-width:1.5"/><text x="235" y="189" text-anchor="middle" font-size="11" font-weight="400">40</text>
<line x1="375" y1="170" x2="375" y2="175" style="stroke:var(--muted);stroke-width:1.5"/><text x="375" y="189" text-anchor="middle" font-size="11" font-weight="400">60</text>
<line x1="515" y1="170" x2="515" y2="175" style="stroke:var(--muted);stroke-width:1.5"/><text x="515" y="189" text-anchor="middle" font-size="11" font-weight="400">80</text>
<text x="305" y="207" text-anchor="middle" font-size="12" font-weight="400">minutes to get to the airport</text>
<path d="M60 169.8L62.5 169.8L64.9 169.7L67.4 169.6L69.8 169.5L72.3 169.3L74.7 169.1L77.1 168.8L79.6 168.5L82 168.1L84.5 167.7L87 167.1L89.4 166.5L91.9 165.7L94.3 164.9L96.8 163.9L99.2 162.8L101.7 161.5L104.1 160.1L106.5 158.5L109 156.8L111.5 154.9L113.9 152.9L116.4 150.7L118.8 148.3L121.3 145.8L123.7 143.1L126.2 140.2L128.6 137.2L131.1 134.1L133.5 130.8L136 127.4L138.4 123.9L140.9 120.3L143.3 116.6L145.8 112.9L148.2 109.1L150.7 105.3L153.1 101.4L155.5 97.6L158 93.8L160.5 90L162.9 86.2L165.4 82.5L167.8 78.9L170.3 75.4L172.7 72L175.1 68.8L177.6 65.6L180 62.6L182.5 59.8L185 57.1L187.4 54.6L189.8 52.3L192.3 50.2L194.8 48.2L197.2 46.5L199.7 44.9L202.1 43.6L204.5 42.4L207 41.5L209.5 40.7L211.9 40.1L214.3 39.8L216.8 39.6L219.3 39.6L221.7 39.8L224.2 40.1L226.6 40.6L229.1 41.3L231.5 42.1L234 43.1L236.4 44.2L238.8 45.5L241.3 46.8L243.8 48.3L246.2 49.9L248.7 51.6L251.1 53.4L253.6 55.3L256 57.2L258.5 59.2L260.9 61.3L263.4 63.4L265.8 65.6L268.3 67.8L270.7 70.1L273.2 72.4L275.6 74.7L278.1 77L280.5 79.3L283 81.6L285.4 83.9L287.9 86.3L290.3 88.6L292.8 90.9L295.2 93.2L297.7 95.4L300.1 97.7L302.6 99.9L305 102.1L307.5 104.2L309.9 106.4L312.4 108.5L314.8 110.5L317.3 112.5L319.7 114.5L322.2 116.4L324.6 118.3L327 120.1L329.5 121.9L332 123.7L334.4 125.4L336.8 127.1L339.3 128.7L341.8 130.3L344.2 131.8L346.7 133.3L349.1 134.7L351.6 136.1L354 137.5L356.5 138.8L358.9 140.1L361.4 141.3L363.8 142.5L366.3 143.6L368.7 144.7L371.2 145.8L373.6 146.8L376.1 147.8L378.5 148.8L381 149.7L383.4 150.6L385.8 151.4L388.3 152.2L390.8 153L393.2 153.8L395.7 154.5L398.1 155.2L400.5 155.9L403 156.5L405.5 157.1L407.9 157.7L410.4 158.3L412.8 158.8L415.3 159.3L417.7 159.8L420.2 160.3L422.6 160.8L425.1 161.2L427.5 161.6L429.9 162L432.4 162.4L434.9 162.8L437.3 163.1L439.8 163.4L442.2 163.8L444.7 164.1L447.1 164.3L449.6 164.6L452 164.9L454.5 165.1L456.9 165.4L459.4 165.6L461.8 165.8L464.3 166L466.7 166.2L469.2 166.4L471.6 166.6L474.1 166.8L476.5 166.9L478.9 167.1L481.4 167.2L483.9 167.4L486.3 167.5L488.8 167.6L491.2 167.7L493.7 167.9L496.1 168L498.6 168.1L501 168.2L503.4 168.3L505.9 168.4L508.4 168.4L510.8 168.5L513.3 168.6L515.7 168.7L518.2 168.7L520.6 168.8L523.1 168.9L525.5 168.9L528 169L530.4 169L532.8 169.1L535.3 169.1L537.8 169.2L540.2 169.2L542.7 169.3L545.1 169.3L547.6 169.3L550 169.4L550 170L60 170Z" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:2"/>
<line x1="235" y1="30" x2="235" y2="170" style="stroke:var(--yellow);stroke-width:2.5"/>
<text x="229" y="28" text-anchor="end" font-size="12" font-weight="600">median: 40 min</text>
<line x1="377.4" y1="30" x2="377.4" y2="170" style="stroke:var(--red);stroke-width:2.5"/>
<text x="383.4" y="28" text-anchor="start" font-size="12" font-weight="600">95th percentile: 60 min</text>
<text x="445" y="140" text-anchor="middle" font-size="12" font-weight="400">plan for this</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Missing the flight costs far more than waiting at the gate, so you should plan for a bad day, not a typical one. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/17_decisions_value_of_information.py">See the code</a></figcaption>
</figure>

That's why your most anxious friend, the one who's always two hours early for flights, is being more rational than they get credit for. (Okay, maybe not two hours.)

## Two different jobs

I find it helps to keep two steps separate in my head:

1. **What's true?** Here you want to be cold and accurate. No wishful thinking.
2. **What should I do?** Here your values, costs and risks come in.

The classic failure is letting step 2 leak into step 1. "It would be awful if this lump were serious, so it's probably nothing." The cost of an outcome doesn't change its probability. It changes what you should *do* about it, which in that case is to get it checked, precisely *because* the stakes are high.

The opposite failure exists too: "I really want this to be true, so it is." Same leak, other direction.

## Part two: when is it worth finding out?

Should you get a second medical opinion? Run a pilot before the big launch? Read ten more reviews before buying the thing? Ask her directly, or keep guessing?

These are all the same question: **what is information worth?** And nicely, decision theory gives it an actual number. Ronald Howard formalized it in 1966 as the **value of information**:

$$\mathrm{VOI} = \underbrace{\mathbb{E}\big[\max_a U(a) \mid \text{info}\big]}_{\text{decide after learning}} - \underbrace{\max_a \mathbb{E}\big[U(a)\big]}_{\text{decide now}}$$

How much better you do, on average, if you get to look before you leap.

## An example

You're thinking about turning your side project into a small business. You reckon there's a 40% chance it works. If it does, you gain 100 (any units you like). If it flops, you lose 50.

**Decide now.** Launching has an expected value of $0.4 \times 100 - 0.6 \times 50 = +10$. Not launching is 0. So you launch, and your expected result is +10.

**Decide after a perfect test.** Imagine an oracle could tell you for sure whether it'll work. 40% of the time the answer is "yes": you launch and get 100. 60% of the time it's "no": you skip it and get 0. Expected result: $0.4 \times 100 = +40$.

$$\mathrm{VOI}_{\text{perfect}} = 40 - 10 = 30$$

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

- **You'd do the same thing either way.** If you'd take the job whether the commute is 30 or 40 minutes, stop measuring the commute. Information that can't change your action has zero value. Not low. Zero.
- **The decision is cheap to undo.** Don't research a book for an hour. Read ten pages.
- **You're stalling.** A lot of "I need more data" is really "I don't want to decide". If no possible answer would change your mind, you aren't gathering information. You're hiding.

And the reverse: information is worth *most* when you're close to the fence and the stakes are big. That's when a second medical opinion, a home inspection, or one honest conversation is a bargain.

Douglas Hubbard, who has done this kind of analysis for lots of organizations, makes a point I really like in *How to Measure Anything*: people tend to measure the things that are easy to measure, while the one or two uncertain numbers that could actually flip the decision go unmeasured.

## Habit

Two questions, every time you face a decision under uncertainty:

1. *What does it cost me if I'm wrong in each direction?* Divide them. That's your threshold, and it's probably not 50%.
2. *What answer could I get that would change what I do?* If you can't name one, stop gathering information and decide.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/17_decisions_value_of_information.py"><code>17_decisions_value_of_information.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Savage, L. J. (1954). *The Foundations of Statistics*. Wiley.
2. Raiffa, H., and Schlaifer, R. (1961). *Applied Statistical Decision Theory*. Harvard University Press.
3. Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis* (2nd ed.). Springer.
4. Howard, R. A. (1966). Information value theory. *IEEE Transactions on Systems Science and Cybernetics*, 2(1), 22-26.
5. Hubbard, D. W. (2014). *How to Measure Anything: Finding the Value of Intangibles in Business* (3rd ed.). Wiley.
