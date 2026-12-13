"""Two correct Bayesians, one news source, opposite conclusions.

Post: Rational Polarization, Aumann's Agreement Theorem and the Limits of Bayes
https://tqdpham96.github.io/blog/general/2026/11/18/same-news-opposite-conclusions.html
"""
import numpy as np

from blogviz import BLUE, YELLOW, plt, save


def update(prob, lr):
    odds = prob / (1 - prob) * lr
    return odds / (1 + odds)


reports = np.arange(7)
alice, bob = [0.5], [0.5]
for _ in reports[1:]:
    alice.append(update(alice[-1], 4))      # trusts the source
    bob.append(update(bob[-1], 0.5))        # thinks it has an agenda
for k, (a, b) in enumerate(zip(alice, bob)):
    print(f"after {k} reports: Alice {a:.1%}, Bob {b:.1%}")

fig, ax = plt.subplots()
ax.plot(reports, alice, "o-", color=BLUE, lw=2.5, label="Alice (LR = 4)")
ax.plot(reports, bob, "o-", color=YELLOW, lw=2.5, label="Bob (LR = 1/2)")
ax.set_ylim(0, 1)
ax.set_xlabel("number of reports from the same outlet")
ax.set_ylabel("belief that X is true")
ax.legend()
save(fig, "20_polarization.png")
