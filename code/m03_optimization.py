"""Gradient descent and friends on a long, narrow valley: plain GD, momentum, Nesterov, Adam, Newton,
and stochastic gradient descent on a least-squares problem.

Post: Gradient Descent and Convex Optimization (Rolling downhill, carefully)
https://tqdpham96.github.io/blog/general/2025/06/18/rolling-downhill-carefully.html

The valley is f(x) = 1/2 x^T H x with H's eigenvalues 1 and kappa (the condition number), rotated 30 degrees.
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save


def valley(kappa, angle=np.pi / 6):
    c, s = np.cos(angle), np.sin(angle)
    R = np.array([[c, -s], [s, c]])
    return R @ np.diag([1.0, kappa]) @ R.T


def run(method, H, x0, steps, lr=None, beta=0.8):
    L, mu = np.linalg.eigvalsh(H)[[-1, 0]]
    x = np.array(x0, float)
    v = np.zeros_like(x)
    m_, s_ = np.zeros_like(x), np.zeros_like(x)
    path = [x.copy()]
    for t in range(1, steps + 1):
        g = H @ x
        if method == "gd":
            x = x - (lr or 1 / L) * g
        elif method == "gd_best":
            x = x - 2 / (L + mu) * g
        elif method == "momentum":  # heavy ball with optimal constants for quadratics
            a = 4 / (np.sqrt(L) + np.sqrt(mu)) ** 2
            b = ((np.sqrt(L) - np.sqrt(mu)) / (np.sqrt(L) + np.sqrt(mu))) ** 2
            v = b * v - a * g
            x = x + v
        elif method == "hb":  # heavy ball with hand-picked constants
            v = beta * v - (lr or 1 / L) * g
            x = x + v
        elif method == "nesterov":
            q = np.sqrt(mu / L)
            y = x + (1 - q) / (1 + q) * v
            x_new = y - (1 / L) * (H @ y)
            v = x_new - x
            x = x_new
        elif method == "adam":
            b1, b2, eps = 0.9, 0.999, 1e-8
            m_ = b1 * m_ + (1 - b1) * g
            s_ = b2 * s_ + (1 - b2) * g * g
            mh, sh = m_ / (1 - b1 ** t), s_ / (1 - b2 ** t)
            x = x - (lr or 0.05) * mh / (np.sqrt(sh) + eps)
        elif method == "newton":
            x = x - np.linalg.solve(H, g)
        path.append(x.copy())
    return np.array(path)


def f(H, P):
    return 0.5 * np.einsum("ni,ij,nj->n", P, H, P)


def steps_to(H, method, tol=1e-6, x0=(-4.0, 2.0), max_steps=20000, **kw):
    P = run(method, H, x0, max_steps, **kw)
    vals = f(H, P) / f(H, P[:1])[0]
    hit = np.nonzero(vals < tol)[0]
    return int(hit[0]) if hit.size else None


def sgd_least_squares(n=2000, d=20, epochs=30, batch=20, seed=0):
    """Linear regression by SGD: constant step vs decaying step. Returns excess loss per epoch."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, d))
    w_true = rng.normal(size=d)
    y = X @ w_true + rng.normal(0, 0.5, n)
    w_star = np.linalg.lstsq(X, y, rcond=None)[0]
    best = np.mean((X @ w_star - y) ** 2)
    out = {}
    for name, sched in [("constant", lambda e: 0.05), ("decaying", lambda e: 0.05 / (1 + e))]:
        w = np.zeros(d)
        hist = [np.mean((X @ w - y) ** 2) - best]
        for e in range(epochs):
            idx = rng.permutation(n)
            for i in range(0, n, batch):
                b = idx[i:i + batch]
                g = 2 * X[b].T @ (X[b] @ w - y[b]) / len(b)
                w -= sched(e) * g
            hist.append(np.mean((X @ w - y) ** 2) - best)
        out[name] = np.array(hist)
    return out


def main():
    for kappa in [10, 100, 1000]:
        H = valley(kappa)
        row = {m_: steps_to(H, m_) for m_ in ["gd", "gd_best", "momentum", "nesterov", "newton"]}
        print(f"kappa={kappa:5d}: steps to reduce f by 1e6:", row)
        print(f"   theory: GD ~ kappa/2 ln(1e6) = {kappa / 2 * np.log(1e6):.0f}, "
              f"momentum ~ sqrt(kappa)/2 ln(1e6) = {np.sqrt(kappa) / 2 * np.log(1e6):.0f}")
    H = valley(100)
    print("Adam (lr 0.05) on kappa=100:", steps_to(H, "adam"), "steps to 1e-6 (it slows down near the bottom)")
    s = sgd_least_squares()
    print("SGD excess loss after 30 epochs: constant step %.2e, decaying step %.2e" % (s["constant"][-1], s["decaying"][-1]))

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    H = valley(20)
    t = np.linspace(-5, 5, 200)
    Xg, Yg = np.meshgrid(t, t)
    Z = 0.5 * (H[0, 0] * Xg ** 2 + 2 * H[0, 1] * Xg * Yg + H[1, 1] * Yg ** 2)
    ax[0].contour(Xg, Yg, Z, levels=np.geomspace(0.1, 200, 10), colors=MUTED, linewidths=0.6)
    for m_, col, kw in [("gd", BLUE, {"lr": 0.09}), ("hb", RED, {"lr": 0.02, "beta": 0.7}), ("newton", GREEN, {})]:
        P = run(m_, H, (-4, 2), 30, **kw)
        ax[0].plot(P[:, 0], P[:, 1], "o-", color=col, ms=2, label=m_)
    ax[0].legend()
    H = valley(100)
    for m_, col in [("gd", BLUE), ("momentum", RED), ("nesterov", YELLOW), ("adam", GREEN)]:
        P = run(m_, H, (-4, 2), 600)
        ax[1].semilogy(f(H, P) / f(H, P[:1]), color=col, label=m_)
    ax[1].set_xlabel("step")
    ax[1].legend()
    save(fig, "m03_optimization.png")


if __name__ == "__main__":
    main()
