[category]: <> (Probability)
[date]: <> (2026/11/18)
[title]: <> (Rational Polarization, Aumann's Agreement Theorem and the Limits of Bayes (Same news, opposite conclusions))
[pandoc]: <> (--mathjax)

Last post of the series. Twenty of them! I started with a medical test and a square of 1,000 imaginary people, and somehow we went through courtrooms, restaurants, school rankings, Markov chains, a hiker in the fog, blurry photos and slot machines. Thanks for sticking around, seriously.

For the finale I want to tackle the question that I think matters most outside the math: **why do smart, honest people look at the same evidence and walk away believing opposite things?** And then I want to be fair about where all of this stops working, and leave you with what I actually keep.

## Same news, opposite conclusions

Two people read the same article. One comes away more convinced, the other *less* convinced. And both think the other one is being irrational.

I used to assume at least one of them must be bad at thinking. Then I read chapter 5 of E. T. Jaynes's *Probability Theory*, and it turns out two perfectly logical people can do exactly this. I found that both comforting and a little scary.

Here's how. Remember, evidence is never "X is true". It's "*this source says* X is true". So the likelihood ratio depends on what you believe about the source:

$$\mathrm{LR} = \frac{P(\text{source says X} \mid \text{X true})}{P(\text{source says X} \mid \text{X false})}$$

Alice thinks the source is reliable: it mostly says X when X is true. For her, the LR is maybe 4. Bob thinks the source has an agenda, and in his view it pushes X hardest exactly when the case for X is weak. For him, the LR is below 1, say 1/2. Both start at 50%. Both read the same headline.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 210" role="img" aria-label="Alice and Bob both start at 50 percent. After the same report Alice goes to 80 percent and Bob goes to 33 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="215" y="78" width="170" height="54" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="300" y="102" text-anchor="middle" font-size="14" font-weight="600">Source says: X</text><text x="300" y="120" text-anchor="middle" font-size="12" font-weight="400">the same report</text>
<rect x="20" y="15" width="150" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="95" y="37" text-anchor="middle" font-size="14" font-weight="600">Alice: 50%</text><text x="95" y="55" text-anchor="middle" font-size="12" font-weight="400">trusts the source</text>
<rect x="20" y="145" width="150" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="95" y="167" text-anchor="middle" font-size="14" font-weight="600">Bob: 50%</text><text x="95" y="185" text-anchor="middle" font-size="12" font-weight="400">distrusts it</text>
<line x1="170" y1="40" x2="300" y2="76" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="170" y1="170" x2="300" y2="134" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="385" y1="95" x2="440" y2="45" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="385" y1="115" x2="440" y2="165" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="445" y="15" width="140" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="515" y="37" text-anchor="middle" font-size="14" font-weight="600">Alice: 80%</text><text x="515" y="55" text-anchor="middle" font-size="12" font-weight="400">LR = 4</text>
<rect x="445" y="145" width="140" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="515" y="167" text-anchor="middle" font-size="14" font-weight="600">Bob: 33%</text><text x="515" y="185" text-anchor="middle" font-size="12" font-weight="400">LR = 1/2</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Nobody made a math error. They disagree about the source, and that turns into disagreement about the world.</figcaption>
</figure>

And it compounds. If the outlet keeps publishing:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Over six reports from the same source, Alice climbs toward certainty while Bob slides toward disbelief" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="180" x2="520" y2="180" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="180" x2="80" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="80" y="199" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="153.3" y1="180" x2="153.3" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="153.3" y="199" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="226.7" y1="180" x2="226.7" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="226.7" y="199" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="300" y1="180" x2="300" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="300" y="199" text-anchor="middle" font-size="11" font-weight="400">3</text>
<line x1="373.3" y1="180" x2="373.3" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="373.3" y="199" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="446.7" y1="180" x2="446.7" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="446.7" y="199" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="520" y1="180" x2="520" y2="185" style="stroke:var(--muted);stroke-width:1.5"/><text x="520" y="199" text-anchor="middle" font-size="11" font-weight="400">6</text>
<text x="300" y="217" text-anchor="middle" font-size="12" font-weight="400">number of reports from the same outlet</text>
<line x1="80" y1="20" x2="80" y2="180" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="180" x2="80" y2="180" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="184" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="75" y1="100" x2="80" y2="100" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="104" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(36 100) rotate(-90)" text-anchor="middle" font-size="12">belief that X is true</text>
<path d="M80 100L153.3 52L226.7 29.4L300 22.5L373.3 20.6L446.7 20.2L520 20" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 100L153.3 126.7L226.7 148L300 162.2L373.3 170.6L446.7 175.2L520 177.5" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<circle cx="80" cy="100" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="153.3" cy="52" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="226.7" cy="29.4" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="300" cy="22.5" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="373.3" cy="20.6" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="446.7" cy="20.2" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="520" cy="20" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<circle cx="80" cy="100" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="153.3" cy="126.7" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="226.7" cy="148" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="300" cy="162.2" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="373.3" cy="170.6" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="446.7" cy="175.2" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/><circle cx="520" cy="177.5" r="3.5" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/>
<text x="520" y="38" text-anchor="end" font-size="12" font-weight="600">Alice</text>
<text x="520" y="167.5" text-anchor="end" font-size="12" font-weight="600">Bob</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Both update correctly at every step. The more the outlet publishes, the further apart they get. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/20_rational_polarization.py">See the code</a></figcaption>
</figure>

Both update perfectly at every step. Both are being Bayesian. And they're being driven apart by the very same stream of information. In 1979, Charles Lord, Lee Ross and Mark Lepper ran a famous study where supporters and opponents of the death penalty read the same mixed set of research findings. Both sides rated the studies supporting their own view as more convincing, and both sides came out *more* polarized. Psychologists usually describe this as biased assimilation, and some of it surely is bias. But Jaynes's point is that even ideal reasoners can polarize, if they start with different beliefs about where evidence comes from.

## So is everything relative? No

A couple of things stop this from becoming "everyone's entitled to their own truth".

**First, trust in a source is itself a belief, and it can be tested.** Did the source's past claims hold up? You can keep score on sources the same way you keep score on yourself (the Brier score works fine for newspapers). Alice and Bob can't both be right about the outlet.

**Second, there's a famous theorem.** In 1976, Robert Aumann (who later won the Nobel prize in economics) proved something remarkable. Roughly: if two people share the same prior, reason correctly, and their current opinions are *common knowledge* (each knows the other's opinion, knows that the other knows theirs, and so on forever), then their opinions must be equal. They **cannot agree to disagree**. John Geanakoplos and Heraklis Polemarchakis showed in 1982 that if two such people simply take turns announcing their current beliefs to each other, they converge in a finite number of rounds.

In real life the conditions never fully hold. We don't share priors, we aren't perfect reasoners, and common knowledge is a very strong condition. But Robin Hanson and Tyler Cowen wrote a provocative paper asking: if honest truth-seekers shouldn't persistently disagree, why do we disagree so much? Their uncomfortable answer was that much of it comes from each of us quietly assuming that we're the more rational one.

The softer lesson I take from all this: **the fact that a smart, honest person disagrees with me is evidence.** It should move me, at least a little. If it moves me zero, then I'm implicitly assuming they're stupid or dishonest, and I should check whether I really believe that.

## What I try to do in arguments now

- **Argue about the source, not the conclusion.** When a disagreement goes nowhere, it's usually because we trust different things. "Why do you trust that outlet?" is a much better conversation than round five of the same fight.
- **Ask what they've seen that I haven't.** People mostly disagree because they have different evidence, not different brains.
- **Ask what would change each of our minds.** If either answer is "nothing", that's Cromwell's rule being broken, and you can stop early and save the evening.
- **Notice when my distrust is too convenient.** If I only ever distrust sources that say things I don't like... yeah.

This applies at home just as much as in politics. A lot of couple arguments are really "I trust my memory of what was said, you trust yours".

## Where Bayes runs out

Now, to be fair. Here's where this whole framework stops working, or at least gets wobbly.

**Limit 1: the hypothesis you never thought of.** Bayes spreads belief over the explanations *on your list*. Look at the bottom of the formula:

$$P(E) = \sum_i P(E \mid H_i)\,P(H_i) \;+\; P(E \mid H_{\text{other}})\,P(H_{\text{other}})$$

That last term, "something I haven't thought of", is the honest part, and you can't compute it. Doctors before germ theory could update perfectly between "bad air" and "imbalance of humours" and still be wrong forever. Statisticians call this **model misspecification**. What you can do: keep a slice of probability for "other", and watch for surprise. If the world keeps doing things that *all* your hypotheses called unlikely, stop shuffling belief between them. Go get new ideas.

**Limit 2: the prior has to come from somewhere.** Base rates and reference classes help a lot. But for genuinely new situations, two reasonable people can start in different places, and the math won't say who's right. The good news is that with enough shared evidence, priors wash out. The bad news is that life is short and evidence is often thin.

**Limit 3: nobody can really do the math.** A full Bayesian update over everything you believe is far beyond any brain or computer. That's why we needed MCMC and all those tricks, and even they're approximations. George Box said it best: all models are wrong, but some are useful.

## And yet, your brain is already doing it

Here's what I find wild. A big line of research in neuroscience, often called predictive processing (Andy Clark's 2013 paper is a great overview), says the brain is basically a prediction machine. It doesn't passively receive the world. It guesses what's coming, compares the guess with what the senses report, and updates on the error:

$$\text{new belief} = \text{old belief} + \text{gain} \times (\text{what happened} - \text{what I predicted})$$

That's the Kalman filter's update step! And the "gain" works like the precision weights from the apartment post: trust your senses more when they're sharp, trust your prior more when they're noisy. It's why you can understand a friend in a loud bar (strong prior about what they'd say), and why you sometimes hear your name when nobody said it. David Knill and Alexandre Pouget reviewed the evidence that perception combines cues in a roughly Bayesian way back in 2004.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 200" role="img" aria-label="A loop: predict, compare with the world, update, and back to predict" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="40" y="70" width="140" height="56" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="110" y="95" text-anchor="middle" font-size="14" font-weight="600">Predict</text><text x="110" y="113" text-anchor="middle" font-size="12" font-weight="400">what do I expect?</text>
<rect x="230" y="70" width="140" height="56" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="300" y="95" text-anchor="middle" font-size="14" font-weight="600">Compare</text><text x="300" y="113" text-anchor="middle" font-size="12" font-weight="400">what happened?</text>
<rect x="420" y="70" width="140" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="490" y="95" text-anchor="middle" font-size="14" font-weight="600">Update</text><text x="490" y="113" text-anchor="middle" font-size="12" font-weight="400">by the surprise</text>
<line x1="180" y1="98" x2="228" y2="98" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="370" y1="98" x2="418" y2="98" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<path d="M490 126 C490 185 110 185 110 130" style="fill:none;stroke:var(--muted);stroke-width:2"/>
<line x1="110" y1="134" x2="110" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="300" y="192" text-anchor="middle" font-size="12" font-weight="400">and again, for the rest of your life</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The loop your brain runs many times a second. This series was about running it on purpose.</figcaption>
</figure>

So this series was never about installing something foreign in your head. It was about doing deliberately, with a bit of care, what you already do automatically.

## What I actually keep

If you forget every equation, keep these:

1. **Base rates first.** How common is this to begin with?
2. **Ask the likelihood question.** Would I see this just as often if I were wrong?
3. **Add up small clues**, but count origins, not voices.
4. **Never 0, never 100.** Leave room to learn.
5. **Shrink extremes** from small samples toward normal.
6. **Ask how the evidence reached you**, and what the filter hid.
7. **Prefer explanations that stick their neck out.**
8. **Think in transitions, not states.** Change the arrows, not the day.
9. **When working backwards from effects, use a prior.** Don't fit the noise.
10. **Decide with costs**, not only with probabilities.
11. **Only seek information that could change what you do.** Explore more when your horizon is long.
12. **Keep score** on your own predictions, and on your sources.
13. **Stay surprisable.** When reality doesn't fit, that's the most valuable moment you'll get.

Number 13 is my favourite. Being wrong used to feel like losing. Now, on a good day, it feels like the system working. Not every day, I'm not a saint. But more often than before.

That's the series. If even one of these posts changed how you looked at one decision, I'm really happy. See you in the next one, whatever it turns out to be about.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/20_rational_polarization.py"><code>20_rational_polarization.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 5. Cambridge University Press.
2. Lord, C. G., Ross, L., and Lepper, M. R. (1979). Biased assimilation and attitude polarization. *Journal of Personality and Social Psychology*, 37(11), 2098-2109.
3. Aumann, R. J. (1976). Agreeing to disagree. *The Annals of Statistics*, 4(6), 1236-1239.
4. Geanakoplos, J. D., and Polemarchakis, H. M. (1982). We can't disagree forever. *Journal of Economic Theory*, 28(1), 192-200.
5. Cowen, T., and Hanson, R. (2004). Are disagreements honest? Working paper, George Mason University.
6. Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences*, 36(3), 181-204.
7. Knill, D. C., and Pouget, A. (2004). The Bayesian brain: The role of uncertainty in neural coding and computation. *Trends in Neurosciences*, 27(12), 712-719.
8. Box, G. E. P. (1976). Science and statistics. *Journal of the American Statistical Association*, 71(356), 791-799.
