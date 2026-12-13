"""Beliefs are martingales: simulated belief paths with a Polya urn.

Start with one red and one blue ball. Draw one, put it back with another of
the same colour. The share of red balls is exactly the posterior mean of a
coin's bias under a flat prior, updated after each flip.

Post: Conservation of Expected Evidence and the Martingale Property of Beliefs
https://tqdpham96.github.io/blog/general/2025/01/09/you-cant-expect-to-be-convinced.html
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, Mulberry32, plt, save

u = Mulberry32(42)
N = 80


def belief_path():
    a = b = 1
    path = [0.5]
    for _ in range(N):
        if u() < a / (a + b):
            a += 1
        else:
            b += 1
        path.append(a / (a + b))
    return np.array(path)


paths = [belief_path() for _ in range(7)]
many = np.array([belief_path() for _ in range(3000)])
average = many.mean(axis=0)

# The investor example: 50% = 0.25 * 80% + 0.75 * x
x = (0.5 - 0.25 * 0.8) / 0.75
print(f"if the investor says no, belief must fall to {x:.0%}")
print(f"average belief after {N} steps over 3,000 futures: {average[-1]:.3f} (started at 0.5)")
print(f"spread of final beliefs: {many[:, -1].std():.3f}")

fig, ax = plt.subplots()
for p, c in zip(paths, [BLUE, RED, YELLOW, GREEN, BLUE, RED, GREEN]):
    ax.plot(p, color=c, lw=1.4)
ax.plot(average, color=MUTED, lw=3, ls="--", label="average of 3,000 paths")
ax.set_ylim(0, 1)
ax.set_xlabel("number of observations")
ax.set_ylabel("belief")
ax.legend()
save(fig, "04_polya_belief_paths.png")
