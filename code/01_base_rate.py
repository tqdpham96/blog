"""Base-rate neglect and the positive predictive value.

Post: Base-Rate Neglect and the Anatomy of the Posterior
https://tqdpham96.github.io/blog/general/2024/10/17/the-test-said-positive.html
"""
import numpy as np

from blogviz import BLUE, RED, plt, save


def posterior(prior, sens, spec):
    """P(sick | positive test) by Bayes' theorem."""
    return sens * prior / (sens * prior + (1 - spec) * (1 - prior))


# The puzzle: 1% prevalence, 90% sensitivity, 9% false positives.
p1 = posterior(0.01, 0.90, 0.91)
print(f"after one positive test:  {p1:.3f}")
p2 = posterior(p1, 0.90, 0.91)          # yesterday's posterior is today's prior
p3 = posterior(p2, 0.90, 0.91)
print(f"after two positive tests: {p2:.3f}")
print(f"after three:              {p3:.3f}")

# Counting 1,000 people instead.
sick, healthy = 10, 990
tp, fp = 0.9 * sick, 0.09 * healthy
print(f"1,000 people: {tp:.0f} true positives, {fp:.0f} false alarms, share sick = {tp / (tp + fp):.1%}")

# The taxi problem: 15% Blue cabs, witness right 80% of the time.
print(f"taxi: P(Blue | witness says Blue) = {posterior(0.15, 0.8, 0.8):.2f}")

# How the answer depends on prevalence.
prev = np.logspace(-3, np.log10(0.5), 300)
fig, ax = plt.subplots()
ax.plot(prev, posterior(prev, 0.90, 0.91), color=RED, lw=2.5, label="okay test (90% / 91%)")
ax.plot(prev, posterior(prev, 0.99, 0.99), color=BLUE, lw=2.5, label="great test (99% / 99%)")
ax.axvline(0.01, color="0.6", ls="--", lw=1)
ax.set_xscale("log")
ax.set_xlabel("how common the disease is (log scale)")
ax.set_ylabel("chance you are sick after a positive test")
ax.set_ylim(0, 1)
ax.legend()
save(fig, "01_ppv_vs_prevalence.png")
