"""Precision weighting and a one-dimensional Kalman filter.

Post: Gaussian Conjugacy, Precision Weighting and the Kalman Filter
https://tqdpham96.github.io/blog/general/2025/11/12/whose-number-do-you-trust.html
"""
import numpy as np

from blogviz import BLUE, MUTED, RED, Mulberry32, plt, randn, save


def fuse(m1, s1, m2, s2):
    """Combine two Gaussian beliefs: weight by precision 1 / sigma^2."""
    p1, p2 = 1 / s1 ** 2, 1 / s2 ** 2
    return (m1 * p1 + m2 * p2) / (p1 + p2), (p1 + p2) ** -0.5


m, s = fuse(300, 30, 340, 15)
print(f"apartment: you 300 +- 30, appraiser 340 +- 15 -> {m:.0f} +- {s:.1f}")

# --- Kalman filter on 70 days of noisy bathroom-scale readings ---
u = Mulberry32(2024)
z = randn(u)
N, drift, q_sd, r_sd = 70, -0.04, 0.08, 0.9
w, truth, obs = 82.0, [], []
for _ in range(N):
    w += drift + q_sd * z()
    truth.append(w)
    obs.append(w + r_sd * z())
truth, obs = np.array(truth), np.array(obs)

Q, R = q_sd ** 2 + 0.0016, r_sd ** 2
x, P = obs[0], 1.0
est, sd = [], []
for i, y in enumerate(obs):
    if i > 0:                     # predict
        x += drift
        P += Q
    K = P / (P + R)               # update
    x += K * (y - x)
    P *= 1 - K
    est.append(x)
    sd.append(P ** 0.5)
est, sd = np.array(est), np.array(sd)

rmse = lambda a: np.sqrt(np.mean((a - truth) ** 2))  # noqa: E731
print(f"error of raw readings:   {rmse(obs):.2f} kg")
print(f"error of Kalman estimate: {rmse(est):.2f} kg")
print(f"steady-state Kalman gain: {K:.3f}")

t = np.arange(N)
fig, ax = plt.subplots()
ax.fill_between(t, est - 2 * sd, est + 2 * sd, color=BLUE, alpha=0.15)
ax.scatter(t, obs, s=12, color=RED, alpha=0.7, label="daily scale reading")
ax.plot(t, truth, color=MUTED, ls="--", lw=2, label="true weight (hidden)")
ax.plot(t, est, color=BLUE, lw=2.5, label="Kalman estimate")
ax.set_xlabel("day")
ax.set_ylabel("kg")
ax.legend()
save(fig, "12_kalman_weight.png")
