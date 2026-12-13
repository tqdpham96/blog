[category]: <> (Probability)
[date]: <> (2024/12/21)
[title]: <> (Log-Odds, Weight of Evidence and Cromwell's Rule (Evidence adds up, literally))
[pandoc]: <> (--mathjax)

Quick recap of where we are: new odds = likelihood ratio × old odds. Cool. That handles one clue beautifully. But real life rarely hands you one clean clue. It hands you twelve messy ones. And multiplying a chain of ratios like $3 \times 0.5 \times 2 \times 4 \times 0.8$ in your head is annoying, and honestly kind of unnatural.

So here's the trick. Take logarithms, and multiplication turns into addition.

$$\log O(H \mid E_1, \dots, E_n) = \log O(H) + \sum_{i=1}^{n} \log \mathrm{LR}_i$$

That's really the whole post. Belief is a position on a line. Each clue pushes you some steps left or right. The size of each step is the log of its likelihood ratio. You start somewhere (your prior), you walk, and wherever you end up is your posterior.

I find this picture much more natural than the formula. It's how a jury should think, it's how a doctor ought to think, and with a bit of practice it's how you can think about whether to trust a new landlord.

## A unit for belief

Here's a bit of history I love. During World War II at Bletchley Park, Alan Turing and his assistant I. J. Good were trying to break the German naval Enigma. Part of the process, a procedure called Banburismus, involved comparing long strings of intercepted messages and deciding, again and again, whether two messages had been enciphered with related settings. Each small coincidence was weak evidence. They needed a way to add up hundreds of tiny clues quickly, by hand.

So they measured evidence in logs. Turing named the basic unit the **ban** (after Banbury, the town where the special paper sheets they used were printed), and the practical unit was a tenth of that, the **deciban**:

$$\text{weight of evidence (decibans)} = 10 \log_{10} \mathrm{LR}$$

Good later wrote that a deciban was about the smallest change in weight of evidence a person can directly perceive. Some handy values to carry around:

| Likelihood ratio | Decibans | Feels like |
|---|---|---|
| 1.25 | 1 | barely noticeable |
| 2 | 3 | a hint |
| 3 | 5 | a real but weak clue |
| 10 | 10 | solid evidence |
| 100 | 20 | strong evidence |
| 1,000 | 30 | very strong |

And for the starting point: odds of 1 to 100 is -20, even odds is 0, 100 to 1 is +20. So everything lives on one simple ruler.

## Example: many weak clues

Say you start very skeptical about something, 1 to 100 against. That's -20 decibans. Maybe it's "this new acquaintance is actually trustworthy with money" or "this obscure stock is undervalued". Then five separate clues come in, and each one is only weak, with an LR of about 3. Each is worth about +5 decibans.

Five of them: roughly +24. You land at about +4 decibans, which is odds of around 2.4 to 1, or about 71%.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 150" role="img" aria-label="A number line of belief in decibans; five small hops move from 1 to 100 against up to about 2.4 to 1 in favour" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="40" y1="90" x2="560" y2="90" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="60" y1="84" x2="60" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="180" y1="84" x2="180" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="300" y1="84" x2="300" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="420" y1="84" x2="420" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="540" y1="84" x2="540" y2="96" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="116" text-anchor="middle" font-size="13" font-weight="400">1:100</text>
<text x="180" y="116" text-anchor="middle" font-size="13" font-weight="400">1:10</text>
<text x="300" y="116" text-anchor="middle" font-size="13" font-weight="400">1:1</text>
<text x="420" y="116" text-anchor="middle" font-size="13" font-weight="400">10:1</text>
<text x="540" y="116" text-anchor="middle" font-size="13" font-weight="400">100:1</text>
<text x="60" y="134" text-anchor="middle" font-size="11" font-weight="400">-20 db</text>
<text x="300" y="134" text-anchor="middle" font-size="11" font-weight="400">0 db</text>
<text x="540" y="134" text-anchor="middle" font-size="11" font-weight="400">+20 db</text>
<path d="M60 82 Q88 48 117 82" style="fill:none;stroke:var(--blue);stroke-width:2"/>
<path d="M117 82 Q145 48 174 82" style="fill:none;stroke:var(--red);stroke-width:2"/>
<path d="M174 82 Q202 48 231 82" style="fill:none;stroke:var(--yellow);stroke-width:2"/>
<path d="M231 82 Q260 48 289 82" style="fill:none;stroke:var(--green);stroke-width:2"/>
<path d="M289 82 Q317 48 346 82" style="fill:none;stroke:var(--blue);stroke-width:2"/>
<circle cx="60" cy="90" r="6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="346" cy="90" r="6" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<text x="60" y="34" text-anchor="middle" font-size="12" font-weight="400">start</text>
<text x="346" y="34" text-anchor="middle" font-size="12" font-weight="400">after 5 weak clues: 71%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Five weak clues, each worth about +5 decibans, carry you from "almost surely not" to "probably yes".</figcaption>
</figure>

No single clue did it. From 1% to 71% on evidence that, one piece at a time, you would shrug at. That's how a good detective builds a case, and it's also how you should judge things like "is this company a good place to work?". There's rarely a smoking gun. There's a pile of small stuff: how the interviewers talked about their manager, how long people stay, whether the job ad was rewritten three times this year.

It works in the other direction too, of course. A bunch of small red flags about a deal or a person add up, even if you can explain away each one individually. "Each one has an innocent explanation" is true of almost every individual red flag. That's exactly why we have to add them, not judge them one by one.

## Your spam filter does exactly this

If you've ever wondered how email spam filters work, this is basically it. In 2002, Paul Graham wrote an essay called *A Plan for Spam* that kicked off a wave of what are called naive Bayes filters. For each word, the filter learns how much more common it is in spam than in normal mail. That's an LR. "Viagra": huge. "Meeting": below 1. Then it adds up the log-LRs of all the words in a message. Past a threshold, into the spam folder.

The same structure shows up in logistic regression, one of the most used tools in all of statistics and machine learning. A logistic regression model is literally "start at some log-odds, add a weight for each feature". The weights are learned log-likelihood ratios, more or less. So whenever someone says a model "scored" you for a loan or an ad, there's a good chance a version of this ruler is in there.

## From the ruler back to probability

To turn decibans back into a probability you use the logistic function:

$$p = \frac{1}{1 + 10^{-d/10}}$$

where $d$ is your total in decibans. Here's what it looks like:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="The logistic curve turning decibans of evidence into probability; it flattens near 0 and 100 percent and never reaches them" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="190" x2="540" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="112.9" y1="190" x2="112.9" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="112.9" y="209" text-anchor="middle" font-size="11" font-weight="400">-30</text>
<line x1="178.6" y1="190" x2="178.6" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="178.6" y="209" text-anchor="middle" font-size="11" font-weight="400">-20</text>
<line x1="244.3" y1="190" x2="244.3" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="244.3" y="209" text-anchor="middle" font-size="11" font-weight="400">-10</text>
<line x1="310" y1="190" x2="310" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="310" y="209" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="375.7" y1="190" x2="375.7" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="375.7" y="209" text-anchor="middle" font-size="11" font-weight="400">+10</text>
<line x1="441.4" y1="190" x2="441.4" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="441.4" y="209" text-anchor="middle" font-size="11" font-weight="400">+20</text>
<line x1="507.1" y1="190" x2="507.1" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="507.1" y="209" text-anchor="middle" font-size="11" font-weight="400">+30</text>
<text x="310" y="227" text-anchor="middle" font-size="12" font-weight="400">total evidence in decibans</text>
<line x1="80" y1="20" x2="80" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="190" x2="80" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="194" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="75" y1="105" x2="80" y2="105" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="109" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(36 105) rotate(-90)" text-anchor="middle" font-size="12">probability</text>
<line x1="80" y1="20" x2="540" y2="20" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
<line x1="80" y1="190" x2="540" y2="190" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
<path d="M80 189.9L82.3 189.9L84.6 189.9L86.9 189.9L89.2 189.9L91.5 189.9L93.8 189.9L96.1 189.9L98.4 189.9L100.7 189.9L103 189.9L105.3 189.9L107.6 189.9L109.9 189.8L112.2 189.8L114.5 189.8L116.8 189.8L119.1 189.8L121.4 189.8L123.7 189.8L126 189.7L128.3 189.7L130.6 189.7L132.9 189.7L135.2 189.6L137.5 189.6L139.8 189.6L142.1 189.5L144.4 189.5L146.7 189.4L149 189.4L151.3 189.3L153.6 189.3L155.9 189.2L158.2 189.2L160.5 189.1L162.8 189L165.1 188.9L167.4 188.9L169.7 188.8L172 188.7L174.3 188.5L176.6 188.4L178.9 188.3L181.2 188.2L183.5 188L185.8 187.8L188.1 187.7L190.4 187.5L192.7 187.3L195 187L197.3 186.8L199.6 186.5L201.9 186.2L204.2 185.9L206.5 185.6L208.8 185.2L211.1 184.8L213.4 184.4L215.7 184L218 183.5L220.3 183L222.6 182.4L224.9 181.8L227.2 181.1L229.5 180.4L231.8 179.7L234.1 178.9L236.4 178L238.7 177.1L241 176.1L243.3 175L245.6 173.9L247.9 172.7L250.2 171.4L252.5 170L254.8 168.5L257.1 167L259.4 165.3L261.7 163.6L264 161.7L266.3 159.8L268.6 157.7L270.9 155.6L273.2 153.3L275.5 150.9L277.8 148.4L280.1 145.9L282.4 143.2L284.7 140.4L287 137.5L289.3 134.5L291.6 131.5L293.9 128.4L296.2 125.2L298.5 121.9L300.8 118.6L303.1 115.2L305.4 111.8L307.7 108.4L310 105L312.3 101.6L314.6 98.2L316.9 94.8L319.2 91.4L321.5 88.1L323.8 84.8L326.1 81.6L328.4 78.5L330.7 75.5L333 72.5L335.3 69.6L337.6 66.8L339.9 64.1L342.2 61.6L344.5 59.1L346.8 56.7L349.1 54.4L351.4 52.3L353.7 50.2L356 48.3L358.3 46.4L360.6 44.7L362.9 43L365.2 41.5L367.5 40L369.8 38.6L372.1 37.3L374.4 36.1L376.7 35L379 33.9L381.3 32.9L383.6 32L385.9 31.1L388.2 30.3L390.5 29.6L392.8 28.9L395.1 28.2L397.4 27.6L399.7 27L402 26.5L404.3 26L406.6 25.6L408.9 25.2L411.2 24.8L413.5 24.4L415.8 24.1L418.1 23.8L420.4 23.5L422.7 23.2L425 23L427.3 22.7L429.6 22.5L431.9 22.3L434.2 22.2L436.5 22L438.8 21.8L441.1 21.7L443.4 21.6L445.7 21.5L448 21.3L450.3 21.2L452.6 21.1L454.9 21.1L457.2 21L459.5 20.9L461.8 20.8L464.1 20.8L466.4 20.7L468.7 20.7L471 20.6L473.3 20.6L475.6 20.5L477.9 20.5L480.2 20.4L482.5 20.4L484.8 20.4L487.1 20.3L489.4 20.3L491.7 20.3L494 20.3L496.3 20.2L498.6 20.2L500.9 20.2L503.2 20.2L505.5 20.2L507.8 20.2L510.1 20.2L512.4 20.1L514.7 20.1L517 20.1L519.3 20.1L521.6 20.1L523.9 20.1L526.2 20.1L528.5 20.1L530.8 20.1L533.1 20.1L535.4 20.1L537.7 20.1L540 20.1" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="310" cy="105" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="318" y="97" text-anchor="start" font-size="11" font-weight="600">50%</text><circle cx="375.7" cy="35.5" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="375.7" y="53.5" text-anchor="middle" font-size="11" font-weight="600">91%</text><circle cx="441.4" cy="21.7" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="441.4" y="39.7" text-anchor="middle" font-size="11" font-weight="600">99%</text><circle cx="507.1" cy="20.2" r="4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="507.1" y="38.2" text-anchor="middle" font-size="11" font-weight="600">99.9%</text>
<text x="540" y="14" text-anchor="end" font-size="11" font-weight="400">100% is never reached</text>
<text x="84" y="184" text-anchor="start" font-size="11" font-weight="400">0% is never reached</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Each step of 10 decibans adds one more nine. Going from 99% to 99.9% costs as much evidence as going from 50% to 91%. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/03_log_odds.py">See the code</a></figcaption>
</figure>

Look at the shape. Near the middle, every deciban moves your probability a lot. Out at the edges, it flattens. Going from 50% to 91% takes 10 decibans. Going from 91% to 99% takes another 10. Going from 99% to 99.9% takes *another* 10.

So, very sure beliefs are expensive. If you find yourself at 99.99% about something, that's +40 decibans. Did you really collect that much independent evidence? Four separate pieces, each as strong as a solid medical test, all pointing the same way? Sometimes yes. Often, honestly, no. Often it's one decent piece of evidence plus a lot of feeling.

## Cromwell's rule

And now look at the ends of that curve. 0% and 100% aren't on the ruler at all. They're infinitely far away. No finite amount of evidence gets you there.

In 1650 Oliver Cromwell wrote to the Church of Scotland, trying to talk them out of a war, and begged them to "think it possible that you may be mistaken". The statistician Dennis Lindley liked the line so much that he named a rule after it.

**Cromwell's rule:** never give a probability of exactly 0 or exactly 1 to anything, unless it's a matter of pure logic, like $2 + 2 = 4$.

Why? Look at the odds form:

$$P(H) = 0 \quad\Longrightarrow\quad O(H) = 0 \quad\Longrightarrow\quad O(H \mid E) = \mathrm{LR} \times 0 = 0$$

If your prior is zero, your posterior is zero. It doesn't matter what the evidence is. A thousand to one, a billion to one, zero times anything is zero. A person at 0% or 100% hasn't just got a strong opinion. They've left the game. No evidence that could ever exist can reach them.

This doesn't mean "everything is 50-50" or "who can really know anything". I'm extremely sure the sun will rise tomorrow. A trillion to one? Fine. Just not infinity. And notice that small numbers can recover. Start at one in a million against some idea, that's -60 decibans. Six independent pieces of evidence, each with an LR of 10, bring you all the way to even odds. Hard, but possible. From exactly zero, six million of them wouldn't do it.

Where do people quietly hit 0 or 100? In my experience:

- **"He would never do that."** About a partner, a friend, an employee. Usually right! But at "never", you'll explain away every warning sign as it comes in.
- **"This can't fail."** The plan with no plan B.
- **Identity beliefs.** Politics, religion, which diet is correct, which phone is better. When a belief becomes part of who you are, it tends to drift to 100%, and then every counter-argument feels like an attack instead of information.
- **About yourself.** "I'm just not a math person." "I could never speak in public." Those are probability-zero statements, and then people stop collecting evidence about themselves.

## The catch: independence

The adding-up trick only works if the clues are **independent**, given the hypothesis. Five clues that all come from the same source are really one clue wearing five hats. Add them five times and you'll be wildly overconfident. I'll come back to this in a later post because it's a really big deal (think: news stories that all quote each other, or friends who all heard the same rumour).

## Habit

Two habits this time.

First, stop waiting for the one decisive fact. Keep a rough running tally: this pushes me a little toward yes, that one a bit toward no. Even rough decibans work. You'll be surprised how often the tally is clear long before the "proof" arrives.

Second, listen for "never", "always", "impossible" and "definitely" in your own mouth. When you hear one, quietly swap in a number: "okay, 98%". It feels like a tiny change. But a belief at 98% can still learn something, and a belief at 100% can't.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/03_log_odds.py"><code>03_log_odds.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Good, I. J. (1979). Studies in the history of probability and statistics. XXXVII: A. M. Turing's statistical work in World War II. *Biometrika*, 66(2), 393-396.
2. Good, I. J. (1985). Weight of evidence: A brief survey. In *Bayesian Statistics 2*, 249-270. North-Holland.
3. Graham, P. (2002). A plan for spam. *paulgraham.com*.
4. Lindley, D. V. (1985). *Making Decisions* (2nd ed.). Wiley.
5. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 4. Cambridge University Press.
