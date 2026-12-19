"""Why long agent runs fail: per-step reliability compounds, and what error recovery buys back.

Post: LLM Agents as Partially Observable Decision Processes (Tools in a loop)
https://tqdpham96.github.io/blog/general/2026/01/13/tools-in-a-loop.html

An agent that takes n steps, each correct with probability p, finishes cleanly with probability p**n.
If a wrong step is noticed with probability d and retried, the effective per-step success becomes
p / (1 - (1 - p) d), at the price of more attempts per step. We check the formula by simulation.
"""
import math

import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save


def chain_success(p, n):
    return p ** n


def half_life(p):
    """Number of steps after which the chance of a clean run drops to 50%."""
    return math.log(0.5) / math.log(p)


def p_effective(p, d):
    """Per-step success when a wrong step is caught with prob d and redone (any number of times)."""
    return p / (1 - (1 - p) * d)


def attempts_per_step(p, d):
    return 1 / (1 - (1 - p) * d)


def simulate(p, d, n, runs=20000, seed=0):
    """Monte Carlo of the retry model. Returns (success rate, mean attempts per run)."""
    rng = np.random.default_rng(seed)
    ok, tries = 0, 0
    for _ in range(runs):
        alive, t = True, 0
        for _ in range(n):
            while True:
                t += 1
                if rng.random() < p:
                    break                     # step done right
                if rng.random() < d:
                    continue                  # mistake noticed, try again
                alive = False                 # silent mistake: the run is ruined
                break
            if not alive:
                break
        ok += alive
        tries += t
    return ok / runs, tries / runs


def main():
    print("Clean-run probability p**n")
    for p in [0.9, 0.95, 0.99, 0.999]:
        row = "  ".join(f"n={n}: {chain_success(p, n):6.1%}" for n in [10, 50, 100])
        print(f"  p={p:<6} {row}   half-life {half_life(p):6.1f} steps")

    p, d, n = 0.95, 0.8, 50
    pe = p_effective(p, d)
    sim, tries = simulate(p, d, n)
    print(f"\np={p}, detect d={d}: effective per-step {pe:.4f}")
    print(f"  50 steps: no recovery {p ** n:.1%}, with recovery {pe ** n:.1%} (simulated {sim:.1%})")
    print(f"  attempts per step {attempts_per_step(p, d):.3f}, simulated attempts per run {tries:.1f}")
    for dd in [0.0, 0.5, 0.8, 0.9, 0.99]:
        print(f"  d={dd:<4}: half-life {half_life(p_effective(p, dd)):7.1f} steps")

    n_grid = np.arange(1, 201)
    fig, ax = plt.subplots()
    for pp, c in [(0.9, RED), (0.95, YELLOW), (0.99, BLUE), (0.999, GREEN)]:
        ax.plot(n_grid, pp ** n_grid, color=c, lw=2.5, label=f"p = {pp}")
    ax.plot(n_grid, p_effective(0.95, 0.8) ** n_grid, color=YELLOW, lw=2, ls="--",
            label="p = 0.95, 80% of mistakes caught")
    ax.axhline(0.5, color=MUTED, lw=1, ls=":")
    ax.set_xlabel("number of steps n")
    ax.set_ylabel("probability of a clean run")
    ax.legend()
    save(fig, "a01_compounding_reliability.png")


if __name__ == "__main__":
    main()
