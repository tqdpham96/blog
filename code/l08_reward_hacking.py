"""Goodhart's law with numbers: best-of-n selection on a noisy proxy reward.

Post: Reward Overoptimization, Goodhart's Law and Specification Gaming
https://tqdpham96.github.io/blog/general/2025/10/21/when-the-model-learns-to-cheat.html
"""
import numpy as np

from blogviz import BLUE, RED, YELLOW, plt, save

rng = np.random.default_rng(7)
ns = [1, 2, 4, 8, 16, 32, 64, 128, 256, 1024, 4096]
trials = 4000


def best_of_n(n, noise):
    """Draw n candidates with true quality ~ N(0,1); keep the one the proxy likes most."""
    true = rng.normal(size=(trials, n))
    if noise == "gaussian":
        err = rng.normal(size=(trials, n))
    else:                                  # heavy-tailed: Student-t with 1.5 degrees of freedom
        err = rng.standard_t(1.5, size=(trials, n))
    proxy = true + err
    pick = proxy.argmax(1)
    rows = np.arange(trials)
    return true[rows, pick].mean(), proxy[rows, pick].mean()


res = {}
for noise in ["gaussian", "heavy"]:
    res[noise] = [best_of_n(n, noise) for n in ns]
    for n, (t, p) in zip(ns, res[noise]):
        if n in (1, 4, 16, 64, 256, 4096):
            print(f"{noise:>8} noise, best of {n:>4}: proxy says {p:+7.2f}, true quality {t:+.2f}")
oracle = [rng.normal(size=(trials, n)).max(1).mean() for n in ns]
print("no noise at all, best of 4096:", f"{oracle[-1]:+.2f}")

# KL divergence of best-of-n from the base policy (Stiennon et al. 2020 / Beirami et al. 2024)
for n in [4, 16, 64, 256, 4096]:
    print(f"best-of-{n:>4} is about {np.log(n) - (n - 1) / n:.2f} nats away from the base model")

# Gao, Schulman & Hilton (2022) functional forms, with illustrative coefficients
d = np.linspace(0, 6, 200)                   # d = sqrt(KL)
gold_bon = d * (1.0 - 0.15 * d)
gold_rl = d * (1.0 - 0.35 * np.log(np.maximum(d, 1e-9)))
print(f"illustrative best-of-n gold reward peaks at d = {1 / (2 * 0.15):.2f} (KL = {(1 / 0.3) ** 2:.1f} nats)")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
axes[0].semilogx(ns, oracle, "o-", color=BLUE, lw=2, label="choose on the truth")
axes[0].semilogx(ns, [t for t, _ in res["gaussian"]], "o-", color=YELLOW, lw=2, label="proxy, light-tailed noise")
axes[0].semilogx(ns, [t for t, _ in res["heavy"]], "o-", color=RED, lw=2, label="proxy, heavy-tailed noise")
axes[0].set_xlabel("n (candidates)")
axes[0].set_ylabel("true quality of the winner")
axes[0].legend(fontsize=8)
axes[1].plot(d, gold_bon, color=BLUE, lw=2, label="best-of-n (illustrative)")
axes[1].plot(d, gold_rl, color=RED, lw=2, label="RL (illustrative)")
axes[1].set_xlabel("sqrt(KL from the base model)")
axes[1].set_ylabel("gold reward")
axes[1].legend(fontsize=8)
save(fig, "l08_goodhart.png")
