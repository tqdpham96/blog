"""Decision thresholds, asymmetric losses and the value of information.

Post: Bayesian Decision Theory, Loss Functions and the Value of Information
https://tqdpham96.github.io/blog/general/2026/05/21/probably-right-is-not-the-goal.html
"""
import numpy as np
from scipy import stats

from blogviz import BLUE, RED, YELLOW, plt, save

# 1. Precaution threshold: act when p > C / L.
cost, loss, p_rain = 1, 10, 0.2
print(f"umbrella: threshold {cost / loss:.0%}, forecast {p_rain:.0%} -> {'carry it' if p_rain > cost / loss else 'skip it'}")

# 2. Asymmetric loss -> plan for a quantile q* = c_under / (c_under + c_over).
c_late, c_early = 19, 1
q = c_late / (c_late + c_early)
travel = stats.lognorm(s=0.25, scale=40)          # median 40 minutes
print(f"airport: plan for the {q:.0%} quantile = {travel.ppf(q):.0f} min (median {travel.median():.0f} min)")

# 3. Value of perfect information for the side project.
p_works, gain, loss_ = 0.4, 100, -50
decide_now = max(p_works * gain + (1 - p_works) * loss_, 0)
decide_after = p_works * max(gain, 0) + (1 - p_works) * max(loss_, 0)
print(f"decide now: {decide_now:+.0f}, decide after a perfect test: {decide_after:+.0f}, VOI = {decide_after - decide_now:.0f}")

# 4. A Monte Carlo check of the same VOI.
rng = np.random.default_rng(0)
works = rng.random(100_000) < p_works
print(f"simulated VOI: {np.mean(np.where(works, gain, 0)) - max(np.mean(np.where(works, gain, loss_)), 0):.1f}")

t = np.linspace(15, 85, 400)
fig, ax = plt.subplots()
ax.fill_between(t, travel.pdf(t), color=BLUE, alpha=0.3)
ax.axvline(travel.median(), color=YELLOW, lw=2.5, label=f"median: {travel.median():.0f} min")
ax.axvline(travel.ppf(q), color=RED, lw=2.5, label=f"95th percentile: {travel.ppf(q):.0f} min")
ax.set_xlabel("minutes to get to the airport")
ax.set_yticks([])
ax.legend()
save(fig, "17_airport_quantile.png")
