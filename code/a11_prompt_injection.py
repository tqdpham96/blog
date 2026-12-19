"""Prompt injection risk as a probability that compounds, and why stacked detectors help less than you think.

Post: Prompt Injection, the Lethal Trifecta and Defending Agents (Never let the email give orders)
https://tqdpham96.github.io/blog/general/2026/11/17/the-lethal-trifecta.html

1. An agent reads N untrusted documents. A fraction m of them carry an injection, and each injection
   succeeds with probability q unless a detector (catch rate delta) stops it.
   P(at least one success) = 1 - (1 - m q (1 - delta))^N.
2. Three detection layers, each missing 10% of attacks on average. If misses were independent the stack
   would miss 0.1%. Attacks that fool one model-based filter tend to fool the others: let the miss rate
   of an attack be r ~ Beta with mean 0.1; the stack misses E[r^3].
3. An adaptive attacker who can try T variants against a fixed defence: 1 - E[(1 - r)^T].
"""
import numpy as np
from scipy.special import beta as B

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save

M, Q = 0.01, 0.3          # 1% of documents are malicious; an undefended injection works 30% of the time


def compromise(n_docs, delta, m=M, q=Q):
    return 1 - (1 - m * q * (1 - delta)) ** n_docs


def stack_miss(layers, mean=0.1, kappa=None):
    if kappa is None:
        return mean ** layers
    a, b = mean * kappa, (1 - mean) * kappa
    return B(a + layers, b) / B(a, b)


def adaptive(T, mean=0.1, kappa=2.0):
    a, b = mean * kappa, (1 - mean) * kappa
    return 1 - B(a, b + T) / B(a, b)


def main():
    print(f"{M:.0%} of documents malicious, undefended success {Q:.0%}")
    for delta in [0.0, 0.9, 0.99]:
        row = "  ".join(f"N={n}: {compromise(n, delta):.1%}" for n in [10, 100, 1000, 10000])
        print(f"  detector catches {delta:.0%}: {row}")
    print("\nThree layers, each missing 10% on average:")
    for k, name in [(None, "independent"), (20, "kappa 20"), (2, "kappa 2"), (0.5, "kappa 0.5")]:
        print(f"  {name:12s}: stack misses {stack_miss(3, kappa=k):.2%}")
    print("\nAdaptive attacker against a single 10%-miss filter (kappa 2):")
    for T in [1, 10, 100, 1000]:
        print(f"  {T:5d} tries: {adaptive(T):.0%}")

    n = np.logspace(0, 4.3, 100)
    fig, ax = plt.subplots()
    for d, c in [(0.0, RED), (0.9, YELLOW), (0.99, BLUE)]:
        ax.semilogx(n, compromise(n, d), color=c, lw=2.5, label=f"detector catches {d:.0%}")
    ax.semilogx(n, 0 * n, color=GREEN, lw=2.5, label="trifecta broken by design")
    ax.set_xlabel("untrusted documents read")
    ax.set_ylabel("P(at least one successful injection)")
    ax.legend()
    save(fig, "a11_prompt_injection.png")


if __name__ == "__main__":
    main()
