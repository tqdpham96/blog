"""Superposition and sparse autoencoders: more features than dimensions, and getting them back.

Post: Superposition, Sparse Autoencoders and Mechanistic Interpretability
https://tqdpham96.github.io/blog/general/2026/06/17/opening-the-black-box.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save

rng = np.random.default_rng(0)

# 1. Nearly orthogonal directions: how many fit in d dimensions?
d = 64
for n in [64, 256, 1024, 4096]:
    U = rng.normal(size=(n, d))
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    G = np.abs(U @ U.T)
    np.fill_diagonal(G, 0)
    print(f"{n:>5} random directions in {d} dims: typical |cos| {np.median(G[np.triu_indices(n, 1)]):.3f}, worst {G.max():.3f}")

# 2. Data built from sparse features in superposition: 128 features squeezed into 32 dimensions
n_feat, dim, p_on = 128, 32, 0.03
F = rng.normal(size=(n_feat, dim))
F /= np.linalg.norm(F, axis=1, keepdims=True)


def sample(n):
    on = rng.random((n, n_feat)) < p_on
    return (on * rng.uniform(0.5, 1.5, size=(n, n_feat))) @ F


def train_sae(lam, m=256, steps=4000, batch=512, lr=3e-3):
    """f = ReLU(W_e x + b_e), x_hat = W_d f + b_d; loss = |x - x_hat|^2 + lam * |f|_1 (Adam)."""
    r = np.random.default_rng(1)
    We = r.normal(scale=0.1, size=(m, dim))
    Wd = We.T.copy()
    be, bd = np.zeros(m), np.zeros(dim)
    params = [We, Wd, be, bd]
    mom = [np.zeros_like(p) for p in params]
    vel = [np.zeros_like(p) for p in params]
    for t in range(1, steps + 1):
        x = sample(batch)
        pre = x @ We.T + be
        f = np.maximum(pre, 0)
        xh = f @ Wd.T + bd
        err = xh - x
        g_xh = 2 * err / batch
        g_Wd = g_xh.T @ f
        g_bd = g_xh.sum(0)
        g_f = g_xh @ Wd + lam * np.sign(f) / batch
        g_pre = g_f * (pre > 0)
        grads = [g_pre.T @ x, g_Wd, g_pre.sum(0), g_bd]
        for i, (p, g) in enumerate(zip(params, grads)):
            mom[i] = 0.9 * mom[i] + 0.1 * g
            vel[i] = 0.999 * vel[i] + 0.001 * g * g
            p -= lr * (mom[i] / (1 - 0.9 ** t)) / (np.sqrt(vel[i] / (1 - 0.999 ** t)) + 1e-8)
        Wd /= np.maximum(np.linalg.norm(Wd, axis=0, keepdims=True), 1)   # keep decoder columns <= unit norm
    x = sample(4000)
    f = np.maximum(x @ We.T + be, 0)
    xh = f @ Wd.T + bd
    r2 = 1 - ((xh - x) ** 2).sum() / ((x - x.mean(0)) ** 2).sum()
    cols = Wd / (np.linalg.norm(Wd, axis=0, keepdims=True) + 1e-9)
    recovered = ((F @ cols).max(1) > 0.9).mean()
    dead = (f.max(0) == 0).mean()
    return recovered, (f > 0).sum(1).mean(), r2, dead


print(f"true data: {n_feat} features in {dim} dims, on average {n_feat * p_on:.1f} active per example")
results = []
for lam in [0.01, 0.03, 0.1, 0.3, 1.0]:
    rec, l0, r2, dead = train_sae(lam)
    results.append((lam, rec, l0, r2))
    print(f"L1 = {lam:<5}: recovered {rec:.0%} of true features, {l0:5.1f} latents active per input, "
          f"R^2 {r2:.3f}, dead latents {dead:.0%}")

fig, ax = plt.subplots()
lams = [r[0] for r in results]
ax.semilogx(lams, [r[1] for r in results], "o-", color=GREEN, lw=2, label="true features recovered")
ax.semilogx(lams, [r[3] for r in results], "o-", color=BLUE, lw=2, label="reconstruction R^2")
ax.semilogx(lams, [min(r[2] / 40, 1) for r in results], "o--", color=RED, lw=2, label="active latents / 40")
ax.set_xlabel("sparsity penalty")
ax.legend(fontsize=8)
save(fig, "l13_sae.png")
