"""Weight of evidence in decibans, and the logistic curve.

Post: Log-Odds, Weight of Evidence and Cromwell's Rule
https://tqdpham96.github.io/blog/general/2024/12/21/evidence-adds-up.html
"""
import math

import numpy as np

from blogviz import BLUE, RED, plt, save


def decibans(lr):
    return 10 * math.log10(lr)


def prob_from_db(db):
    return 1 / (1 + 10 ** (-db / 10))


for lr in [1.25, 2, 3, 10, 100, 1000]:
    print(f"LR {lr:>7}: {decibans(lr):5.1f} decibans")

# Start at 1:100 against, add five independent clues with LR = 3 each.
start = decibans(1 / 100)
total = start + 5 * decibans(3)
print(f"start {start:.0f} db, after five clues {total:.1f} db -> p = {prob_from_db(total):.2f}")

# Each 10 decibans adds roughly one more nine.
for db in [0, 10, 20, 30, 40]:
    print(f"{db:>3} db -> {prob_from_db(db):.4%}")

d = np.linspace(-35, 35, 400)
fig, ax = plt.subplots()
ax.plot(d, prob_from_db(d), color=BLUE, lw=2.5)
for db in [0, 10, 20, 30]:
    ax.plot(db, prob_from_db(db), "o", color=RED)
ax.axhline(0, color="0.6", ls="--", lw=1)
ax.axhline(1, color="0.6", ls="--", lw=1)
ax.set_xlabel("total evidence (decibans)")
ax.set_ylabel("probability")
ax.set_title("0% and 100% are never reached (Cromwell's rule)")
save(fig, "03_logistic_decibans.png")
