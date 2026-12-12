[category]: <> (Toolbox)
[date]: <> (2025/07/03)
[title]: <> (Why simple explanations win, with math)
[pandoc]: <> (--mathjax)

Everybody knows Occam's razor: prefer the simpler explanation. But why? "Because simple is elegant" isn't a reason. Turns out you don't need to assume the razor at all. It falls out of Bayes for free, and I think this is one of the prettiest results in the whole subject.

## Comparing two stories

To compare two models, $M_1$ and $M_2$, you look at how well each one predicted the data you actually got:

$$\mathrm{BF} = \frac{P(D \mid M_1)}{P(D \mid M_2)}, \qquad P(D \mid M) = \int P(D \mid \theta, M)\,P(\theta \mid M)\,d\theta$$

That ratio is called the Bayes factor. It's just our old friend the likelihood ratio, for whole models.

The integral is the important bit. A model with adjustable knobs ($\theta$) has to spread its bets over every setting of those knobs. And here's the thing: probabilities have to add up to 1. A model that *could* have explained a thousand different outcomes can only give each of them a small slice.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="A simple model puts its probability in a tall narrow peak; a flexible model spreads it thin and wide" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="40" y1="175" x2="560" y2="175" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="300" y="212" text-anchor="middle" font-size="12" font-weight="400">all the datasets you might have seen</text>
<path d="M40 175 C150 175 200 132 300 132 C400 132 450 175 560 175" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:2"/>
<path d="M205 175 C262 175 272 35 300 35 C328 35 338 175 395 175" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:2"/>
<text x="300" y="22" text-anchor="middle" font-size="13" font-weight="600">simple model</text>
<text x="105" y="135" text-anchor="middle" font-size="13" font-weight="600">flexible model</text>
<line x1="315" y1="45" x2="315" y2="175" style="stroke:var(--green);stroke-width:2" stroke-dasharray="5 4"/>
<text x="322" y="195" text-anchor="start" font-size="12" font-weight="400">data here: simple wins</text>
<line x1="500" y1="150" x2="500" y2="175" style="stroke:var(--red);stroke-width:2" stroke-dasharray="5 4"/>
<text x="500" y="195" text-anchor="middle" font-size="12" font-weight="400">data here: flexible wins</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Both curves have the same area. The flexible model pays for its flexibility everywhere.</figcaption>
</figure>

## A coin example

You flip a coin 10 times and get 6 heads. Two models:

- $M_1$: the coin is fair. No knobs.
- $M_2$: the coin has some unknown bias, anything from 0 to 1 equally likely. One knob.

$M_1$ gives this result a probability of $\binom{10}{6} / 2^{10} \approx 0.205$. $M_2$, averaged over all possible biases, gives every head-count from 0 to 10 the same probability: $1/11 \approx 0.091$.

Bayes factor: about 2.3 in favour of the fair coin. Even though $M_2$ can fit 6 out of 10 *perfectly* by setting the bias to 0.6! Fitting after the fact is cheap. Predicting ahead of time is what counts.

Now suppose you got 10 heads out of 10. $M_1$ says $1/1024$. $M_2$ still says $1/11$. Now the flexible model wins by a factor of about 93. So the razor isn't a rule that simple always wins. Simple wins *until the data really demands more*.

## Out in the wild

- **Conspiracy theories.** Evidence for the plot proves the plot. Missing evidence proves the cover-up. A theory that fits every possible world has spread itself so thin it predicts nothing.
- **Horoscopes.** "You sometimes doubt yourself but can be confident" fits everyone, which is exactly why it's worthless.
- **Excuses.** One late arrival explained by traffic: fine. Ten late arrivals, each with its own special story? A simpler model ("this person is just always late") predicts the data better.
- **Business plans** with fifteen assumptions tuned to make the spreadsheet work.

## Habit

When an explanation feels satisfying, ask: *what would this theory have said if the opposite had happened?* If the answer is "it would explain that too", don't be impressed. Be suspicious.

**References**

1. MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*, chapter 28. Cambridge University Press.
2. Jefferys, W. H., and Berger, J. O. (1992). Ockham's razor and Bayesian analysis. *American Scientist*, 80(1), 64-72.
