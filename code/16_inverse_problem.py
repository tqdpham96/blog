"""Deconvolution: a naive inverse explodes, a prior (Tikhonov / ridge) fixes it.

Post: Inverse Problems, Ill-Posedness and Regularization as a Prior
https://tqdpham96.github.io/blog/general/2026/04/09/working-backwards.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, Mulberry32, plt, randn, save

n = 80
x = np.linspace(0, 1, n)
truth = (((x > 0.18) & (x < 0.36)) * 1.0
         + 1.4 * np.exp(-((x - 0.56) / 0.018) ** 2)
         + 0.8 * np.exp(-((x - 0.78) / 0.06) ** 2))

# Blur: each measurement is a Gaussian-weighted average of its neighbours.
i, j = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
A = np.exp(-0.5 * ((i - j) / 3.2) ** 2)
A /= A.sum(axis=1, keepdims=True)

u = Mulberry32(16)
z = randn(u)
y = A @ truth + 0.01 * np.array([z() for _ in range(n)])

s = np.linalg.svd(A, compute_uv=False)
print(f"singular values range from {s.max():.2f} down to {s.min():.1e} (condition number {s.max() / s.min():.1e})")

naive = np.linalg.solve(A, y)


def ridge(lam):
    """MAP estimate under a Gaussian prior: (A^T A + lam I)^-1 A^T y."""
    return np.linalg.solve(A.T @ A + lam * np.eye(n), A.T @ y)


rmse = lambda v: np.sqrt(np.mean((v - truth) ** 2))  # noqa: E731
print(f"naive inverse: largest value {abs(naive).max():.1e}, error {rmse(naive):.1e}")
lams = [1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2]
for lam in lams:
    print(f"lambda {lam:<7} error {rmse(ridge(lam)):.3f}")
best = min(lams, key=lambda l: rmse(ridge(l)))
print(f"best lambda: {best}")

fig, axes = plt.subplots(2, 2, figsize=(9, 4.8), sharex=True)
panels = [(truth, GREEN, "1. the truth (hidden)"), (y, BLUE, "2. what you measure: blurred + noise"),
          (naive, RED, "3. naive inverse: noise blows up"), (ridge(best), YELLOW, "4. with a prior (regularized)")]
for ax, (v, c, title) in zip(axes.flat, panels):
    ax.plot(x, v, color=c, lw=2)
    ax.set_ylim(-0.6, 1.9)
    ax.set_title(title, fontsize=10)
save(fig, "16_deconvolution.png")
