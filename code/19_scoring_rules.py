"""Proper scoring rules, the Brier score and its Murphy decomposition.

Post: Proper Scoring Rules, Calibration and the Brier Score
https://tqdpham96.github.io/blog/general/2026/08/26/keep-score-on-yourself.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save


def brier(f, o):
    f, o = np.asarray(f, float), np.asarray(o, float)
    return np.mean((f - o) ** 2)


# Ten predictions at 90%, six came true.
outcomes = [1] * 6 + [0] * 4
print(f"said 90%: Brier {brier([0.9] * 10, outcomes):.2f}")
print(f"said 60%: Brier {brier([0.6] * 10, outcomes):.2f}")
print(f"said 50%: Brier {brier([0.5] * 10, outcomes):.2f}")

# Properness: if you believe 70%, which report minimises the expected penalty?
p = 0.7
f = np.linspace(0.01, 0.99, 981)
expected = {
    "Brier (proper)": p * (1 - f) ** 2 + (1 - p) * f ** 2,
    "log score (proper)": -(p * np.log(f) + (1 - p) * np.log(1 - f)),
    "absolute error (not proper)": p * (1 - f) + (1 - p) * f,
}
for name, e in expected.items():
    print(f"{name:<28} best report = {f[e.argmin()]:.2f}")


def murphy(forecasts, outcomes):
    """Brier = reliability - resolution + uncertainty (grouping identical forecasts)."""
    forecasts, outcomes = np.asarray(forecasts), np.asarray(outcomes)
    base = outcomes.mean()
    rel = res = 0.0
    for v in np.unique(forecasts):
        m = forecasts == v
        rel += m.sum() * (v - outcomes[m].mean()) ** 2
        res += m.sum() * (outcomes[m].mean() - base) ** 2
    n = len(outcomes)
    return rel / n, res / n, base * (1 - base)


# A simulated overconfident forecaster: says 0.1 or 0.9, truth is 0.3 or 0.7.
rng = np.random.default_rng(3)
truth = rng.choice([0.3, 0.7], 2000)
said = np.where(truth > 0.5, 0.9, 0.1)
o = (rng.random(2000) < truth).astype(int)
rel, res, unc = murphy(said, o)
print(f"overconfident forecaster: Brier {brier(said, o):.3f} = {rel:.3f} - {res:.3f} + {unc:.3f}")

fig, ax = plt.subplots()
for (name, e), c, ls in zip(expected.items(), [BLUE, GREEN, RED], ["-", "-", "--"]):
    ax.plot(f, (e - e.min()) / (e.max() - e.min()), color=c, ls=ls, lw=2.5, label=name)
ax.axvline(p, color="0.6", ls="--", lw=1)
ax.set_xlabel("the probability you report (you believe 70%)")
ax.set_ylabel("expected penalty (scaled)")
ax.legend()
save(fig, "19_proper_scoring.png")
