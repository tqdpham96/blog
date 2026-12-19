"""Time horizons: fitting success against task length, and what a doubling time implies.

Post: Time Horizons, Logistic Success Curves and Long-Running Agents (How long can it work alone?)
https://tqdpham96.github.io/blog/general/2026/12/15/how-long-can-it-work-alone.html

1. Simulated tasks with human completion times from 1 minute to 32 hours. A simulated agent succeeds with
   P = sigmoid(b0 - b1 log2 t). We fit the logistic curve by maximum likelihood, as METR does, and read
   off the 50% and 80% time horizons.
2. A constant-hazard agent (fails at a fixed rate per minute of work) gives P = exp(-lambda t), whose
   50%/80% horizons have a fixed ratio ln 2 / ln 1.25 = 3.1.
3. A doubling time D turns into growth 2^(months / D); the uncertainty in D fans out fast.
"""
import numpy as np
from scipy.optimize import minimize

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save

TRUE_B0, TRUE_B1 = 7.0, 0.75       # true 50% horizon 2^(7/0.75) = 645 minutes, about 10.8 hours


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def simulate(n_tasks=400, seed=0):
    rng = np.random.default_rng(seed)
    t = 2 ** rng.uniform(0, np.log2(32 * 60), n_tasks)          # minutes
    y = rng.random(n_tasks) < sigmoid(TRUE_B0 - TRUE_B1 * np.log2(t))
    return t, y


def fit_logistic(t, y):
    x = np.log2(t)

    def nll(b):
        z = b[0] - b[1] * x
        return np.sum(np.logaddexp(0, -z) * y + np.logaddexp(0, z) * (1 - y))

    return minimize(nll, [1.0, 0.5]).x


def horizon(b0, b1, p):
    """Task length (minutes) at which the fitted success probability equals p."""
    return 2 ** ((b0 - np.log(p / (1 - p))) / b1)


def bootstrap(t, y, reps=300, seed=1):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(reps):
        i = rng.integers(0, len(t), len(t))
        b = fit_logistic(t[i], y[i])
        out.append(horizon(*b, 0.5))
    return np.percentile(out, [2.5, 97.5])


def hazard_horizon_ratio():
    return np.log(2) / np.log(1.25)


def growth(months, doubling):
    return 2 ** (months / doubling)


def main():
    t, y = simulate()
    b0, b1 = fit_logistic(t, y)
    h50, h80 = horizon(b0, b1, 0.5), horizon(b0, b1, 0.8)
    lo, hi = bootstrap(t, y)
    print(f"Fitted b0={b0:.2f}, b1={b1:.2f} (true {TRUE_B0}, {TRUE_B1})")
    print(f"50% horizon {h50 / 60:.1f} h (true {horizon(TRUE_B0, TRUE_B1, 0.5) / 60:.1f} h), "
          f"95% bootstrap interval {lo / 60:.1f}-{hi / 60:.1f} h")
    print(f"80% horizon {h80 / 60:.1f} h; ratio 50%/80% = {h50 / h80:.1f} (logistic: 2^(ln4/b1) = "
          f"{2 ** (np.log(4) / b1):.1f})")
    print(f"Constant hazard: ratio 50%/80% = {hazard_horizon_ratio():.1f}")
    print("\nGrowth over 12 months for different doubling times:")
    for d in [2.1, 3.6, 4.9, 7.0]:
        print(f"  doubling every {d} months: x{growth(12, d):.1f}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    grid = np.logspace(0, np.log10(32 * 60), 100)
    bins = np.logspace(0, np.log10(32 * 60), 9)
    idx = np.digitize(t, bins)
    ax[0].semilogx([np.sqrt(bins[i - 1] * bins[i]) for i in range(1, 9)],
                   [y[idx == i].mean() for i in range(1, 9)], "o", color=MUTED, label="binned tasks")
    ax[0].semilogx(grid, sigmoid(b0 - b1 * np.log2(grid)), color=BLUE, lw=2.5, label="logistic fit")
    ax[0].axvline(h50, color=RED, ls="--", label="50% horizon")
    ax[0].axvline(h80, color=GREEN, ls="--", label="80% horizon")
    ax[0].set_xlabel("human time for the task (minutes)")
    ax[0].set_ylabel("agent success")
    ax[0].legend(fontsize=8)
    m = np.linspace(0, 24, 100)
    for d, c in [(2.1, RED), (3.6, BLUE), (4.9, YELLOW), (7.0, MUTED)]:
        ax[1].semilogy(m, growth(m, d), color=c, lw=2.5, label=f"doubling {d} months")
    ax[1].set_xlabel("months from now")
    ax[1].set_ylabel("horizon relative to today")
    ax[1].legend(fontsize=8)
    save(fig, "a12_time_horizons.png")


if __name__ == "__main__":
    main()
