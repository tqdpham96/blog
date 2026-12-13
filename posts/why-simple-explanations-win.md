[category]: <> (Probability)
[date]: <> (2025/06/14)
[title]: <> (Marginal Likelihood, Bayes Factors and the Automatic Occam's Razor (Why simple explanations win, with math))
[pandoc]: <> (--mathjax)

Everybody knows Occam's razor: prefer the simpler explanation. But *why*? "Because simple is elegant" isn't a reason. "Because nature is simple" is a big claim about the universe that I'm not sure anyone can back up.

Here's the thing that blew my mind when I first learned it: you don't need to assume the razor at all. It falls straight out of Bayes' theorem, for free. Simple explanations win, when they win, because of how probability works, not because of some aesthetic preference. I think this is one of the prettiest results in the whole subject.

## Comparing two whole stories

So far we've compared hypotheses like "sick" versus "healthy". Now let's compare entire *models*, whole explanations with their own moving parts. Call them $M_1$ and $M_2$.

To compare them, Bayes says: look at how well each one predicted the data you actually got.

$$\frac{P(M_1 \mid D)}{P(M_2 \mid D)} = \underbrace{\frac{P(D \mid M_1)}{P(D \mid M_2)}}_{\text{Bayes factor}} \times \frac{P(M_1)}{P(M_2)}$$

That middle ratio is called the **Bayes factor**. It's just our old friend the likelihood ratio, but for whole models.

The interesting part is what $P(D \mid M)$ means when the model has adjustable knobs, which we'll call $\theta$. You don't get to pick the best knob setting after seeing the data. You have to average over all the settings you thought were plausible beforehand:

$$P(D \mid M) = \int P(D \mid \theta, M)\,P(\theta \mid M)\,d\theta$$

This quantity is called the **marginal likelihood** or the **evidence** for the model. And that integral is where the razor lives.

## Why flexibility costs you

Here's the key intuition. A model is, in a sense, a bet about what data you'll see. Probabilities have to add up to 1 over all possible datasets. So a model that *could* explain a thousand different outcomes has to spread its bets thin, giving each outcome a small slice. A simple model that only explains a few outcomes can put big bets on those few.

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

David MacKay, whose book is where I first really got this, drew a picture very like this one. If the data lands where the simple model was betting, the simple model wins big. It predicted it! The flexible model "can explain it too", but it only bet a little on it, so it loses. If the data lands somewhere the simple model didn't expect at all, then the flexible model wins, because it was the only one that left room for it.

So Occam's razor isn't "simple always wins". It's "simple wins until the data really demands more".

## A coin example with real numbers

You flip a coin 10 times and get 6 heads. Two models:

- $M_1$: the coin is fair, exactly 50/50. No knobs.
- $M_2$: the coin has some unknown bias $\theta$, anything from 0 to 1, all equally likely beforehand. One knob.

Under $M_1$:

$$P(6 \text{ heads} \mid M_1) = \binom{10}{6}\frac{1}{2^{10}} = \frac{210}{1024} \approx 0.205$$

Under $M_2$, you average over every possible bias. With a flat prior there's a neat result: every head count from 0 to 10 comes out equally likely, so

$$P(6 \text{ heads} \mid M_2) = \int_0^1 \binom{10}{6}\theta^6(1-\theta)^4\,d\theta = \frac{1}{11} \approx 0.091$$

Here's every possible outcome under both models:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Bar chart of how likely each number of heads out of 10 is, under a fair coin and under a coin with unknown bias" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="20" x2="70" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="190" x2="70" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="194" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="124.6" x2="70" y2="124.6" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="128.6" text-anchor="end" font-size="11" font-weight="400">0.1</text>
<line x1="65" y1="59.2" x2="70" y2="59.2" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="63.2" text-anchor="end" font-size="11" font-weight="400">0.2</text>
<line x1="65" y1="26.5" x2="70" y2="26.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="30.5" text-anchor="end" font-size="11" font-weight="400">0.25</text>
<text x="0" y="0" transform="translate(26 105) rotate(-90)" text-anchor="middle" font-size="12">probability</text>
<line x1="70" y1="190" x2="550" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="78" y="189.4" width="17" height="0.6" rx="2" style="fill:var(--blue)"/><rect x="96" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="95" y="206" text-anchor="middle" font-size="11" font-weight="400">0</text><rect x="121" y="183.6" width="17" height="6.4" rx="2" style="fill:var(--blue)"/><rect x="139" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="138" y="206" text-anchor="middle" font-size="11" font-weight="400">1</text><rect x="164" y="161.3" width="17" height="28.7" rx="2" style="fill:var(--blue)"/><rect x="182" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="181" y="206" text-anchor="middle" font-size="11" font-weight="400">2</text><rect x="207" y="113.4" width="17" height="76.6" rx="2" style="fill:var(--blue)"/><rect x="225" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="224" y="206" text-anchor="middle" font-size="11" font-weight="400">3</text><rect x="250" y="55.9" width="17" height="134.1" rx="2" style="fill:var(--blue)"/><rect x="268" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="267" y="206" text-anchor="middle" font-size="11" font-weight="400">4</text><rect x="293" y="29.1" width="17" height="160.9" rx="2" style="fill:var(--blue)"/><rect x="311" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="310" y="206" text-anchor="middle" font-size="11" font-weight="400">5</text><rect x="336" y="55.9" width="17" height="134.1" rx="2" style="fill:var(--blue)"/><rect x="354" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="353" y="206" text-anchor="middle" font-size="11" font-weight="400">6</text><rect x="379" y="113.4" width="17" height="76.6" rx="2" style="fill:var(--blue)"/><rect x="397" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="396" y="206" text-anchor="middle" font-size="11" font-weight="400">7</text><rect x="422" y="161.3" width="17" height="28.7" rx="2" style="fill:var(--blue)"/><rect x="440" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="439" y="206" text-anchor="middle" font-size="11" font-weight="400">8</text><rect x="465" y="183.6" width="17" height="6.4" rx="2" style="fill:var(--blue)"/><rect x="483" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="482" y="206" text-anchor="middle" font-size="11" font-weight="400">9</text><rect x="508" y="189.4" width="17" height="0.6" rx="2" style="fill:var(--blue)"/><rect x="526" y="130.6" width="17" height="59.4" rx="2" style="fill:var(--yellow)"/><text x="525" y="206" text-anchor="middle" font-size="11" font-weight="400">10</text>
<text x="310" y="224" text-anchor="middle" font-size="12" font-weight="400">number of heads in 10 flips</text>
<rect x="333" y="30" width="41" height="160" rx="4" style="fill:none;stroke:var(--green);stroke-width:2" stroke-dasharray="5 4"/>
<text x="353" y="24" text-anchor="middle" font-size="12" font-weight="600">you got 6</text>
<line x1="90" y1="32" x2="112" y2="32" style="stroke:var(--blue);stroke-width:3"/><text x="118" y="36" text-anchor="start" font-size="12" font-weight="400">fair coin (no knobs)</text><line x1="90" y1="50" x2="112" y2="50" style="stroke:var(--yellow);stroke-width:3"/><text x="118" y="54" text-anchor="start" font-size="12" font-weight="400">unknown bias (one knob)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The flexible model gives every outcome the same modest 1/11. The fair coin bets more on the middle, and wins there. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/08_bayes_factor.py">See the code</a></figcaption>
</figure>

Bayes factor: $0.205 / 0.091 \approx 2.3$ in favour of the fair coin. Even though $M_2$ can fit 6 out of 10 *perfectly* by setting its knob to 0.6! Fitting after the fact is cheap. Predicting ahead of time is what counts.

Now suppose you got 10 heads out of 10. $M_1$ says $1/1024$, about 0.001. $M_2$ still says $1/11$. Now the flexible model wins by a factor of about 93. The razor didn't stop us from believing in a biased coin. It just made the data earn it.

## How big is a "big" Bayes factor?

Harold Jeffreys proposed a rough scale in the 1930s, and Robert Kass and Adrian Raftery updated it in a much-cited 1995 paper. Roughly:

| Bayes factor | Strength of evidence |
|---|---|
| 1 to 3 | barely worth mentioning |
| 3 to 20 | positive |
| 20 to 150 | strong |
| over 150 | very strong |

So our 2.3 for the fair coin is "barely worth mentioning". Which feels right: 6 heads out of 10 really doesn't tell you much either way. The 93 for 10 out of 10 is "strong".

## The Occam factor

MacKay has a lovely way to see the penalty explicitly. When the data is informative, the marginal likelihood is approximately:

$$P(D \mid M) \approx \underbrace{P(D \mid \hat\theta, M)}_{\text{best fit}} \times \underbrace{\frac{\sigma_{\theta \mid D}}{\sigma_{\theta}}}_{\text{Occam factor}}$$

The first part is how well the model fits at its best setting. The second part, the **Occam factor**, is the ratio of "how narrow the good settings are after seeing the data" to "how wide the range of settings was before". It's always less than 1. Every knob you add that has to be tuned precisely to fit the data multiplies in another penalty.

So a model with ten knobs, each of which needs tuning to a narrow range, pays ten penalties. It needs to fit the data *much* better to make up for it.

There's a cruder but very popular cousin of this, the Bayesian Information Criterion from Gideon Schwarz in 1978:

$$\ln P(D \mid M) \approx \ln P(D \mid \hat\theta, M) - \frac{k}{2}\ln n$$

where $k$ is the number of parameters and $n$ is the number of data points. Each parameter costs you about half a log of your sample size. More data means each extra knob has to pull more weight.

## Overfitting, explained

If you've done any machine learning, this is the Bayesian explanation of overfitting. A model with tons of parameters can fit your training data perfectly. Its "best fit" term is amazing. But its Occam factor is terrible, because it could have fit almost *any* data. The marginal likelihood knows this. Cross-validation, regularization and the rest are, in a sense, ways of approximating what the marginal likelihood computes directly.

## Out in the wild

This is where it gets really useful. A huge amount of bad reasoning in life is people being impressed by flexible models.

- **Conspiracy theories.** Evidence for the plot proves the plot. Missing evidence proves the cover-up. Contradictory evidence proves they're spreading disinformation. A theory that fits every possible world has spread itself so thin it predicts nothing. Its marginal likelihood for any specific observation is tiny.
- **Horoscopes.** "You sometimes doubt yourself but can be confident when it matters." Fits everyone. Which is exactly why it's worthless. Psychologists call this the Barnum effect.
- **Excuses.** One late arrival explained by traffic: fine. Ten late arrivals, each with its own special story (traffic, a sick cat, the train, a phone that died...). Each story fits, but you needed ten knobs. A simpler model, "this person is just always late", predicts the data much better with zero knobs.
- **Business plans** with fifteen assumptions, each tuned to make the spreadsheet work. Every assumption is an Occam penalty.
- **Explaining your own life.** "I failed that exam because of X, and passed this one because of Y, and that relationship ended because of Z..." Sometimes the simpler model, "I do well when I prepare and badly when I don't", fits better than a dozen custom stories.
- **Market commentary.** "Stocks fell today on fears about inflation." Yesterday they rose "on hopes about inflation". A story that explains both directions predicted neither.

## Habit

When an explanation feels satisfying, ask: *what would this theory have said if the opposite had happened?* If the answer is "it would explain that too", don't be impressed. Be suspicious. A good explanation sticks its neck out. It says "this, and not that", and then the world gets a chance to prove it wrong.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/08_bayes_factor.py"><code>08_bayes_factor.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*, chapter 28. Cambridge University Press.
2. Jefferys, W. H., and Berger, J. O. (1992). Ockham's razor and Bayesian analysis. *American Scientist*, 80(1), 64-72.
3. Kass, R. E., and Raftery, A. E. (1995). Bayes factors. *Journal of the American Statistical Association*, 90(430), 773-795.
4. Schwarz, G. (1978). Estimating the dimension of a model. *The Annals of Statistics*, 6(2), 461-464.
