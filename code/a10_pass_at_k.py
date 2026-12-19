"""pass@k, pass^k and error bars for agent benchmarks.

Post: pass@k, pass^k and Agent Benchmarks (Once is luck, eight times is skill)
https://tqdpham96.github.io/blog/general/2026/10/20/once-is-luck.html

Two agents with the same average success (60%) but different consistency:
  steady  - per-task success p ~ Beta(6, 4): most tasks around 60%
  erratic - per-task success p ~ Beta(0.6, 0.4): tasks are mostly "always" or "never"
pass@k = 1 - E[(1-p)^k] (at least one of k tries works), pass^k = E[p^k] (all k tries work).
"""
from math import comb

import numpy as np
from scipy.special import beta as B
from scipy.stats import norm

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

AGENTS = {"steady": (6.0, 4.0), "erratic": (0.6, 0.4)}


def pass_at_k(k, a, b):
    return 1 - B(a, b + k) / B(a, b)


def pass_hat_k(k, a, b):
    return B(a + k, b) / B(a, b)


def estimators(n, c, k):
    """Unbiased estimates from n trials with c successes on one task."""
    at = 1.0 if n - c < k else 1 - comb(n - c, k) / comb(n, k)
    hat = comb(c, k) / comb(n, k)
    return at, hat


def check_estimators(a, b, tasks=2000, n=16, k=4, seed=0):
    rng = np.random.default_rng(seed)
    p = rng.beta(a, b, tasks)
    c = rng.binomial(n, p)
    est = np.array([estimators(n, ci, k) for ci in c])
    return est.mean(0), (pass_at_k(k, a, b), pass_hat_k(k, a, b))


def ci_half_width(p, n_tasks, z=1.96):
    return z * np.sqrt(p * (1 - p) / n_tasks)


def paired_half_width(p, n_tasks, rho, z=1.96):
    """Half-width for the difference between two agents on the same tasks, correlation rho."""
    return z * np.sqrt(2 * p * (1 - p) * (1 - rho) / n_tasks)


def design_effect(cluster_size, icc):
    return 1 + (cluster_size - 1) * icc


def main():
    print("Same pass@1, different consistency:")
    for name, (a, b) in AGENTS.items():
        row = "  ".join(f"k={k}: @{pass_at_k(k, a, b):.0%} ^{pass_hat_k(k, a, b):.0%}" for k in [1, 2, 4, 8])
        print(f"  {name:8s} {row}")
    print("\nUnbiased estimators (n=16 trials per task, k=4), average over 2000 tasks vs exact:")
    for name, (a, b) in AGENTS.items():
        est, exact = check_estimators(a, b)
        print(f"  {name:8s} pass@4 {est[0]:.3f} (exact {exact[0]:.3f})   pass^4 {est[1]:.3f} (exact {exact[1]:.3f})")
    print("\n95% interval half-width at 60% success:")
    for n in [50, 100, 500, 2000]:
        print(f"  {n:5d} tasks: one agent +-{ci_half_width(0.6, n):.1%}, "
              f"difference of two (unpaired) +-{np.sqrt(2) * ci_half_width(0.6, n):.1%}, "
              f"paired with rho=0.6 +-{paired_half_width(0.6, n, 0.6):.1%}")
    deff = design_effect(25, 0.2)
    print(f"\n500 tasks in clusters of 25 with ICC 0.2: design effect {deff:.1f}, effective tasks {500 / deff:.0f}, "
          f"half-width +-{ci_half_width(0.6, 500 / deff):.1%}")
    z = norm.ppf(0.975)
    print(f"(z for 95% = {z:.2f})")

    ks = np.arange(1, 17)
    fig, ax = plt.subplots()
    for (name, (a, b)), c in zip(AGENTS.items(), [BLUE, RED]):
        ax.plot(ks, pass_at_k(ks, a, b), color=c, lw=2.5, label=f"{name}: pass@k")
        ax.plot(ks, pass_hat_k(ks, a, b), color=c, lw=2.5, ls="--", label=f"{name}: pass^k")
    ax.set_xlabel("k (attempts)")
    ax.set_ylabel("probability")
    ax.legend()
    save(fig, "a10_pass_at_k.png")


if __name__ == "__main__":
    main()
