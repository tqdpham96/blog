"""The automatic Occam's razor: a fair coin versus a coin with unknown bias.

Post: Marginal Likelihood, Bayes Factors and the Automatic Occam's Razor
https://tqdpham96.github.io/blog/general/2025/06/14/why-simple-explanations-win.html
"""
import numpy as np
from scipy import integrate, stats

from blogviz import BLUE, YELLOW, plt, save

n = 10


def evidence_fair(k):
    return stats.binom.pmf(k, n, 0.5)


def evidence_flexible(k):
    # integrate the binomial likelihood over a flat prior on the bias
    val, _ = integrate.quad(lambda t: stats.binom.pmf(k, n, t), 0, 1)
    return val          # equals 1 / (n + 1) for every k


for k in [6, 10]:
    f, g = evidence_fair(k), evidence_flexible(k)
    print(f"{k} heads: P(D|fair) = {f:.4f}, P(D|flexible) = {g:.4f}, Bayes factor fair:flexible = {f / g:.2f}")

# BIC approximation: ln P(D|M) ~ ln L_hat - (k/2) ln n
for k in [6, 10]:
    ll_fair = stats.binom.logpmf(k, n, 0.5)
    ll_flex = stats.binom.logpmf(k, n, k / n) - 0.5 * np.log(n)
    print(f"{k} heads, BIC-style log evidence: fair {ll_fair:.2f}, flexible {ll_flex:.2f}")

ks = np.arange(n + 1)
fig, ax = plt.subplots()
ax.bar(ks - 0.2, evidence_fair(ks), width=0.4, color=BLUE, label="fair coin (no knobs)")
ax.bar(ks + 0.2, [evidence_flexible(k) for k in ks], width=0.4, color=YELLOW, label="unknown bias (one knob)")
ax.set_xticks(ks)
ax.set_xlabel("number of heads in 10 flips")
ax.set_ylabel("probability before seeing the data")
ax.legend()
save(fig, "08_marginal_likelihoods.png")
