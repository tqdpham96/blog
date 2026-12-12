[category]: <> (Mindset)
[date]: <> (2026/11/30)
[title]: <> (Where Bayes runs out, and what I keep anyway)
[pandoc]: <> (--mathjax)

Twenty posts. I started this series with a medical test and a square of 1,000 people, and somehow we ended up at restaurants, court cases, cafés and arguments about the news. Thanks for sticking around.

For the last one, I want to be fair and talk about where all of this stops working. Then I'll list what I actually use.

## Limit 1: the hypothesis you never thought of

Bayes' rule spreads your belief over the explanations *on your list*. Look at the bottom of the formula:

$$P(E) = \sum_i P(E \mid H_i)\,P(H_i) \;+\; P(E \mid H_{\text{other}})\,P(H_{\text{other}})$$

That last term, "something I haven't thought of", is the honest part. You can't compute it. You can't know what an idea you haven't had would predict. Doctors before germ theory could update perfectly between "bad air" and "imbalance of humours" and still be wrong forever.

What you can do: keep a slice of probability for "other", and watch for surprise. If the world keeps doing things that *all* your hypotheses called unlikely, don't keep shuffling belief between them. Go get new ideas.

## Limit 2: the prior has to come from somewhere

Outside views and base rates help a lot. But for truly new situations, two reasonable people can start in different places, and the math won't tell you who's right. The good news is that with enough shared evidence, priors wash out. The bad news is that life is short and evidence is often thin.

## Limit 3: nobody can really do the math

A proper Bayesian update over everything you believe is far beyond any brain or computer. What we do is approximate. George Box said it best: all models are wrong; the question is whether they're useful.

## And yet, your brain is already doing it

Here's what I find wild. A big line of research in neuroscience says the brain is basically a prediction machine. It doesn't passively receive the world. It guesses what's coming, compares the guess with what the senses report, and updates on the error.

$$\text{new belief} = \text{old belief} + \text{gain} \times (\text{what happened} - \text{what I predicted})$$

That "gain" works like the precision weights from the apartment post: trust the senses more when they're sharp, trust the prior more when they're noisy. It's why you can understand a friend in a loud bar (strong prior about what they'd say), and why you sometimes hear your name when nobody said it.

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
<figcaption style="font-size:.85rem;color:var(--muted)">The loop your brain runs many times a second. The series was about running it on purpose.</figcaption>
</figure>

So this series was never about installing something foreign in your head. It was about doing deliberately, with a bit of care, what you already do automatically.

## What I actually keep

If you forget every equation, keep these:

1. **Base rates first.** How common is this to begin with?
2. **Ask the likelihood question.** Would I see this just as often if I were wrong?
3. **Add up small clues**, but count origins, not voices.
4. **Shrink extremes** from small samples toward normal.
5. **Ask how the evidence reached you**, and what the filter hid.
6. **Decide with costs**, not only with probabilities.
7. **Only seek information that could change what you do.**
8. **Keep score** on your own predictions.
9. **Never 0, never 100.**
10. **Stay surprisable.** When reality doesn't fit, that's the most valuable moment you'll get.

Number 10 is my favourite. Being wrong used to feel like losing. Now, on a good day, it feels like the system working. Not every day, I'm not a saint. But more often than before.

That's the series. If one of these posts changed how you looked at even one decision, I'm happy. See you in the next one, whatever it turns out to be about.

**References**

1. Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences*, 36(3), 181-204.
2. Knill, D. C., and Pouget, A. (2004). The Bayesian brain: The role of uncertainty in neural coding and computation. *Trends in Neurosciences*, 27(12), 712-719.
3. Box, G. E. P. (1976). Science and statistics. *Journal of the American Statistical Association*, 71(356), 791-799.
4. McGrayne, S. B. (2011). *The Theory That Would Not Die*. Yale University Press.
