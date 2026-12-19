"""When do more agents help? Voting with correlated errors, and parallel speed-up with coordination costs.

Post: Multi-Agent Systems, Voting and Error Propagation (Too many cooks)
https://tqdpham96.github.io/blog/general/2026/08/04/too-many-cooks.html

1. n agents vote on an answer. Each is right with probability p_q on question q, and p_q varies across
   questions: p_q ~ Beta(m k, (1-m) k), mean m. Given q the votes are independent, but across questions
   they are correlated (hard questions fool everyone). Small k = strongly correlated agents.
2. Amdahl's law with a coordination cost: time(n) = (1-f) + f/n + c (n-1). The best team size is about
   sqrt(f / c).
"""
import math

import numpy as np
from scipy.stats import beta as beta_dist
from scipy.stats import binom

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save

MEAN = 0.65


def majority_accuracy(n, k=None, mean=MEAN, grid=4000):
    """P(strict majority right) for odd n. k=None means fully independent agents (Condorcet)."""
    need = n // 2 + 1
    if k is None:
        return float(binom.sf(need - 1, n, mean))
    p = (np.arange(grid) + 0.5) / grid
    w = beta_dist.pdf(p, mean * k, (1 - mean) * k)
    w /= w.sum()
    return float(np.sum(w * binom.sf(need - 1, n, p)))


def ceiling(k, mean=MEAN):
    """With infinitely many agents, the majority is right exactly on questions with p_q > 1/2."""
    return float(beta_dist.sf(0.5, mean * k, (1 - mean) * k))


def intra_class_correlation(k):
    """Correlation between two agents' correctness on the same question: 1 / (k + 1)."""
    return 1 / (k + 1)


def speedup(n, f=0.9, c=0.01):
    return 1 / ((1 - f) + f / n + c * (n - 1))


def chain_success(n, p=0.95, verify=0.0):
    """n sub-results all must be right; a central checker catches a wrong one with prob `verify`
    and gets it redone (once)."""
    p_eff = p + (1 - p) * verify * p
    return p_eff ** n


def main():
    print(f"Majority vote, each agent right {MEAN:.0%} on average")
    for k, name in [(None, "independent"), (20, "k=20"), (5, "k=5"), (2, "k=2")]:
        accs = "  ".join(f"n={n}: {majority_accuracy(n, k):.1%}" for n in [1, 3, 5, 9, 25])
        extra = "" if k is None else f"   ceiling {ceiling(k):.1%}, corr {intra_class_correlation(k):.2f}"
        print(f"  {name:12s} {accs}{extra}")

    print("\nSpeed-up with coordination overhead (f = 0.9 parallel)")
    for c in [0.0, 0.002, 0.01, 0.03]:
        best = max(range(1, 101), key=lambda n: speedup(n, c=c))
        s = "  ".join(f"n={n}: {speedup(n, c=c):.2f}x" for n in [1, 3, 5, 10, 20])
        print(f"  c={c:<5}  {s}   best n={best} (sqrt(f/c) = {math.sqrt(0.9 / c) if c else float('inf'):.1f})")

    print("\nCombining 8 sub-results, each right 95%:")
    for v in [0.0, 0.5, 0.8]:
        print(f"  checker catches {v:.0%} of errors: all 8 right {chain_success(8, verify=v):.1%}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    ns = np.arange(1, 52, 2)
    for k, c, lab in [(None, GREEN, "independent"), (20, BLUE, "k=20"), (5, YELLOW, "k=5"), (2, RED, "k=2")]:
        ax[0].plot(ns, [majority_accuracy(n, k) for n in ns], color=c, lw=2.5, label=lab)
    ax[0].set_xlabel("agents voting")
    ax[0].set_ylabel("majority right")
    ax[0].legend()
    nn = np.arange(1, 41)
    for cc, col in [(0.0, GREEN), (0.002, BLUE), (0.01, YELLOW), (0.03, RED)]:
        ax[1].plot(nn, speedup(nn, c=cc), color=col, lw=2.5, label=f"c = {cc}")
    ax[1].set_xlabel("agents in parallel")
    ax[1].set_ylabel("speed-up")
    ax[1].legend()
    save(fig, "a08_multi_agent.png")


if __name__ == "__main__":
    main()
