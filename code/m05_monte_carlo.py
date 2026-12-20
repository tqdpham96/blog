"""Monte Carlo integration: the 1/sqrt(N) law, grids vs random vs quasi-random points as dimension grows,
and importance sampling for a rare event.

Post: Monte Carlo Integration (When you can't calculate it, sample it)
https://tqdpham96.github.io/blog/general/2025/11/19/when-you-cant-calculate-it-sample-it.html
"""
import numpy as np
from scipy.stats import norm, qmc

from blogviz import BLUE, GREEN, MUTED, RED, plt, save


def pi_errors(Ns=(2 ** 7, 2 ** 10, 2 ** 13, 2 ** 16, 2 ** 20), reps=200, seed=0):
    """Root-mean-square error of the dart estimate 4 * (fraction inside the quarter circle), plain vs Sobol."""
    rng = np.random.default_rng(seed)
    mc, qm = [], []
    for N in Ns:
        r = min(reps, max(20, 20_000_000 // N))
        est = [4 * np.mean(np.sum(rng.random((N, 2)) ** 2, 1) < 1) for _ in range(r)]
        mc.append(np.sqrt(np.mean((np.array(est) - np.pi) ** 2)))
        m = int(np.log2(N))
        est = [4 * np.mean(np.sum(qmc.Sobol(2, scramble=True, seed=rng).random_base2(m) ** 2, 1) < 1)
               for _ in range(min(r, 50))]
        qm.append(np.sqrt(np.mean((np.array(est) - np.pi) ** 2)))
    return np.array(Ns), np.array(mc), np.array(qm)


def f_sin(x):
    """prod over dimensions of (pi/2) sin(pi x_i); integral over the unit cube is exactly 1."""
    return np.prod(np.pi / 2 * np.sin(np.pi * x), axis=1)


def grid_estimate(d, N):
    n = max(1, int(np.floor(N ** (1 / d) + 1e-9)))
    g = (np.arange(n) + 0.5) / n
    one = np.mean(np.pi / 2 * np.sin(np.pi * g))  # the grid integrand factorises, so do it per axis
    return one ** d, n ** d


def dimension_study(dims=(1, 2, 5, 10, 20), N=2 ** 16, reps=30, seed=1):
    rng = np.random.default_rng(seed)
    rows = []
    for d in dims:
        g, used = grid_estimate(d, N)
        mc = np.sqrt(np.mean([(np.mean(f_sin(rng.random((N, d)))) - 1) ** 2 for _ in range(reps)]))
        qm = np.sqrt(np.mean([(np.mean(f_sin(qmc.Sobol(d, scramble=True, seed=rng).random_base2(16))) - 1) ** 2
                              for _ in range(reps)]))
        rows.append((d, abs(g - 1), used, mc, qm))
    return rows


def tail_probability(N=100_000, a=4.0, reps=200, seed=2):
    """P(Z > a) for standard normal Z: plain sampling vs importance sampling from N(a, 1)."""
    rng = np.random.default_rng(seed)
    exact = norm.sf(a)
    plain = [np.mean(rng.normal(size=N) > a) for _ in range(reps)]
    imp = []
    for _ in range(reps):
        y = rng.normal(a, 1, N)
        w = np.exp(-a * y + a * a / 2)  # phi(y) / phi(y - a)
        imp.append(np.mean((y > a) * w))
    return exact, np.array(plain), np.array(imp)


def main():
    Ns, mc, qm = pi_errors()
    for N, e1, e2 in zip(Ns, mc, qm):
        print(f"pi, N={N:8d}: plain MC rms error {e1:.2e} (1.64/sqrt N = {1.642 / np.sqrt(N):.2e}), Sobol {e2:.2e}")
    for d, ge, used, me, qe in dimension_study():
        print(f"d={d:2d}: grid error {ge:.1e} using {used} points; MC {me:.1e}; Sobol {qe:.1e} (N = 65536)")
    exact, plain, imp = tail_probability()
    print(f"P(Z>4) = {exact:.3e}; plain MC mean {plain.mean():.2e}, rel. error {plain.std() / exact:.2f}, "
          f"{np.mean(plain == 0) * 100:.0f}% of runs saw zero hits")
    print(f"   importance sampling mean {imp.mean():.3e}, rel. error {imp.std() / exact:.4f}, "
          f"variance ratio {plain.var() / imp.var():.0f}x")

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].loglog(Ns, mc, "o-", color=BLUE, label="plain Monte Carlo")
    ax[0].loglog(Ns, qm, "o-", color=GREEN, label="Sobol (quasi-random)")
    ax[0].loglog(Ns, 1.642 / np.sqrt(Ns), "--", color=MUTED, label="1.64 / sqrt N")
    ax[0].set_xlabel("N")
    ax[0].legend()
    rows = dimension_study()
    ax[1].semilogy([r[0] for r in rows], [max(r[1], 1e-16) for r in rows], "o-", color=RED, label="grid")
    ax[1].semilogy([r[0] for r in rows], [r[3] for r in rows], "o-", color=BLUE, label="Monte Carlo")
    ax[1].semilogy([r[0] for r in rows], [r[4] for r in rows], "o-", color=GREEN, label="Sobol")
    ax[1].set_xlabel("dimension")
    ax[1].legend()
    save(fig, "m05_monte_carlo.png")


if __name__ == "__main__":
    main()
