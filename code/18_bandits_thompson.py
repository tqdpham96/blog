"""Greedy vs epsilon-greedy vs Thompson sampling on a three-armed bandit.

Post: Multi-Armed Bandits and Thompson Sampling
https://tqdpham96.github.io/blog/general/2026/07/02/new-place-or-the-usual.html
"""
import numpy as np
from scipy import stats

from blogviz import BLUE, RED, YELLOW, Mulberry32, gamma_sampler, plt, randn, save

# The cafes: the usual Beta(9, 3) versus the new one Beta(2, 1).
usual, new = stats.beta(9, 3), stats.beta(2, 1)
p_new_better = np.mean(new.rvs(200_000, random_state=1) > usual.rvs(200_000, random_state=2))
print(f"usual mean {usual.mean():.2f}, new mean {new.mean():.2f}, P(new is better) = {p_new_better:.2f}")
print("-> Thompson sampling picks the new cafe about that often tonight")

# Simulation: arms pay off 50%, 60%, 70%; 500 rounds; 300 runs.
probs = [0.5, 0.6, 0.7]
ROUNDS, RUNS = 500, 300
u = Mulberry32(18)
z = randn(u)
gamma = gamma_sampler(u, z)


def beta_draw(a, b):
    x, y = gamma(a), gamma(b)
    return x / (x + y)


best_counts = {s: np.zeros(ROUNDS) for s in ["greedy", "eps", "ts"]}
for _ in range(RUNS):
    for strategy in ["greedy", "eps", "ts"]:
        a, b = [1, 1, 1], [1, 1, 1]
        for t in range(ROUNDS):
            if strategy == "ts":
                draws = [beta_draw(a[i], b[i]) for i in range(3)]
                k = draws.index(max(draws))
            else:
                means = [a[i] / (a[i] + b[i]) for i in range(3)]
                if strategy == "eps" and u() < 0.1:
                    k = int(u() * 3)
                else:
                    top = max(means)
                    ties = [i for i, m in enumerate(means) if m == top]
                    k = ties[int(u() * len(ties))]
            if k == 2:
                best_counts[strategy][t] += 1
            if u() < probs[k]:
                a[k] += 1
            else:
                b[k] += 1


def smooth(counts):
    out = []
    for i in range(ROUNDS):
        lo, hi = max(0, i - 10), min(ROUNDS - 1, i + 10)
        out.append(counts[lo:hi + 1].sum() / ((hi - lo + 1) * RUNS))
    return np.array(out)


labels = {"ts": ("Thompson sampling", BLUE), "eps": ("10% random exploring", YELLOW), "greedy": ("always pick best average", RED)}
fig, ax = plt.subplots()
for s, (lab, c) in labels.items():
    curve = smooth(best_counts[s])
    print(f"{lab:<26} picks the best option {curve[-1]:.0%} of the time by round {ROUNDS}")
    ax.plot(curve, color=c, lw=2.5, label=lab)
ax.axhline(1 / 3, color="0.6", ls="--", lw=1)
ax.set_ylim(0, 1)
ax.set_xlabel("round")
ax.set_ylabel("picked the best option")
ax.legend(loc="lower right")
save(fig, "18_bandit_strategies.png")
