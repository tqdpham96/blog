"""Random-walk Metropolis on a two-peaked posterior.

Post: Markov Chain Monte Carlo and the Metropolis-Hastings Algorithm
https://tqdpham96.github.io/blog/general/2026/03/04/walking-in-the-fog.html
"""
import math

import numpy as np

from blogviz import BLUE, RED, Mulberry32, plt, randn, save


def normal_pdf(x, m, s):
    return math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))


def target(x):
    """Unnormalised is fine: Metropolis only ever uses ratios."""
    return 0.35 * normal_pdf(x, -2, 0.7) + 0.65 * normal_pdf(x, 2, 1.0)


def metropolis(step, n, seed):
    u = Mulberry32(seed)
    z = randn(u)
    x, accepted, xs = 0.0, 0, []
    for _ in range(n):
        proposal = x + step * z()
        if u() < target(proposal) / target(x):      # accept with prob min(1, ratio)
            x = proposal
            accepted += 1
        xs.append(x)
    return np.array(xs), accepted / n


good, acc_good = metropolis(1.8, 20000, 11)
tiny, acc_tiny = metropolis(0.08, 20000, 12)
print(f"step 1.8:  acceptance {acc_good:.0%}")
print(f"step 0.08: acceptance {acc_tiny:.0%}")
kept = good[1000:]
print(f"share of time near the right peak (x > 0): {np.mean(kept > 0):.3f} (true value about 0.65)")
print(f"posterior mean estimate: {kept.mean():.2f} (true value {0.35 * -2 + 0.65 * 2:.2f})")

fig, axes = plt.subplots(2, 1, figsize=(8, 4.5), sharex=True)
axes[0].plot(good[:400], color=BLUE, lw=1)
axes[0].set_title("step size 1.8: explores both peaks", fontsize=10)
axes[1].plot(tiny[:400], color=RED, lw=1.4)
axes[1].set_title("step size 0.08: creeps along, barely moves", fontsize=10)
axes[1].set_xlabel("step number")
save(fig, "15_metropolis_traces.png")

xs = np.linspace(-5.5, 5.5, 400)
fig, ax = plt.subplots()
ax.hist(kept, bins=44, range=(-5.5, 5.5), density=True, color=BLUE, alpha=0.5, label="where the walker spent its time")
ax.plot(xs, [target(x) for x in xs], color=RED, lw=2.5, label="true posterior shape")
ax.set_xlabel("value of the unknown parameter")
ax.legend()
save(fig, "15_metropolis_histogram.png")
