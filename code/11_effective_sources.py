"""How much are correlated sources worth? The effective number of sources.

Post: Conditional Dependence and Double-Counted Evidence
https://tqdpham96.github.io/blog/general/2025/10/06/ten-people-told-me.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save


def n_eff(n, rho):
    """n sources with pairwise correlation rho are worth this many independent ones."""
    return n / (1 + (n - 1) * rho)


print(f"three independent recommendations, LR 4 each: {4 ** 3}")
print(f"one source repeated twice:                     {4 * 1 * 1}")
for rho in [0.1, 0.3, 0.6]:
    print(f"rho = {rho}: 20 sources ~ {n_eff(20, rho):.1f} independent ones (limit {1 / rho:.1f})")

n = np.linspace(1, 20, 200)
fig, ax = plt.subplots()
for rho, c in [(0, BLUE), (0.1, GREEN), (0.3, YELLOW), (0.6, RED)]:
    ax.plot(n, n_eff(n, rho), color=c, lw=2.5, label=f"{rho:.0%} overlap")
ax.set_xlabel("number of sources you heard from")
ax.set_ylabel("worth this many independent sources")
ax.legend()
save(fig, "11_effective_sources.png")
