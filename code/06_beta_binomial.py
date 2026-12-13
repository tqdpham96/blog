"""Conjugate updating with the Beta-Binomial model.

Post: Conjugate Priors and the Beta-Binomial Model
https://tqdpham96.github.io/blog/general/2025/03/30/five-stars-from-three-people.html
"""
import numpy as np
from scipy import stats

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save


def update(alpha, beta, good, bad):
    """Beta(alpha, beta) prior + data -> Beta posterior. Just add the counts."""
    return alpha + good, beta + bad


# Two restaurants, flat prior Beta(1, 1).
A = update(1, 1, 3, 0)            # 3 happy out of 3
B = update(1, 1, 1840, 160)       # 1,840 happy out of 2,000
for name, (a, b) in [("Place A", A), ("Place B", B)]:
    d = stats.beta(a, b)
    print(f"{name}: Beta{(a, b)}  mean {d.mean():.3f}  sd {d.std():.3f}  10th percentile {d.ppf(0.1):.3f}")

# A more informed prior: restaurants are usually ~80% happy, worth 10 reviews.
A_informed = update(8, 2, 3, 0)
print(f"Place A with prior Beta(8, 2): mean {stats.beta(*A_informed).mean():.3f}")

# Laplace's rule of succession: (k + 1) / (n + 2)
for k, n in [(2, 2), (0, 3), (0, 1)]:
    print(f"{k} of {n} -> {(k + 1) / (n + 2):.0%}")

# Figure 1: the two posteriors (each scaled to its own peak).
x = np.linspace(0.0005, 0.9995, 4000)
fig, ax = plt.subplots()
for (a, b), c, lab in [(A, YELLOW, "Place A: 3 of 3"), (B, BLUE, "Place B: 1,840 of 2,000")]:
    pdf = stats.beta(a, b).pdf(x)
    ax.fill_between(x, pdf / pdf.max(), color=c, alpha=0.35, label=lab)
ax.set_xlabel("share of happy customers")
ax.set_yticks([])
ax.legend()
save(fig, "06_two_restaurants.png")

# Figure 2: the curve narrowing as evidence arrives.
steps = [(1, 1, "start"), (2, 1, "1 good"), (3, 2, "2 good, 1 bad"),
         (9, 5, "8 good, 4 bad"), (31, 17, "30 good, 16 bad")]
fig, axes = plt.subplots(1, 5, figsize=(11, 2.6), sharey=True)
for ax, (a, b, lab), c in zip(axes, steps, [BLUE, BLUE, RED, YELLOW, GREEN]):
    pdf = stats.beta(a, b).pdf(x)
    ax.fill_between(x, pdf / pdf.max(), color=c, alpha=0.4)
    ax.set_title(f"Beta({a}, {b})\n{lab}", fontsize=9)
    ax.set_yticks([])
save(fig, "06_sequential_updates.png")
