"""Explaining away and Berkson's paradox.

Post: Bayesian Networks, Colliders and Explaining Away
https://tqdpham96.github.io/blog/general/2025/07/24/two-reasons-your-friend-is-late.html
"""
import itertools

import numpy as np

from blogviz import BLUE, GREEN, Mulberry32, plt, save

# --- Explaining away, by brute-force enumeration of the tiny network ---
p_traffic = p_nap = 0.2
joint = {}
for traffic, nap in itertools.product([0, 1], repeat=2):
    prob = (p_traffic if traffic else 1 - p_traffic) * (p_nap if nap else 1 - p_nap)
    late = int(traffic or nap)
    joint[(traffic, nap, late)] = prob


def p(query, given):
    num = sum(v for k, v in joint.items() if query(*k) and given(*k))
    den = sum(v for k, v in joint.items() if given(*k))
    return num / den


print(f"P(nap)                 = {p_nap:.2f}")
print(f"P(nap | late)          = {p(lambda t, n, l: n, lambda t, n, l: l):.2f}")
print(f"P(nap | late, traffic) = {p(lambda t, n, l: n, lambda t, n, l: l and t):.2f}")
print(f"P(nap | late, no jam)  = {p(lambda t, n, l: n, lambda t, n, l: l and not t):.2f}")

# --- Berkson's paradox: a filter manufactures a negative correlation ---
u = Mulberry32(91)
pts = np.array([(u(), u()) for _ in range(320)])
selected = pts[pts.sum(axis=1) > 1.15]
print(f"correlation, everyone:  {np.corrcoef(pts.T)[0, 1]:.2f}")
print(f"correlation, selected:  {np.corrcoef(selected.T)[0, 1]:.2f}")

fig, ax = plt.subplots(figsize=(5.5, 5))
ax.scatter(*pts.T, s=8, color="0.75")
ax.scatter(*selected.T, s=14, color=BLUE, label="people you would date")
slope, intercept = np.polyfit(selected[:, 0], selected[:, 1], 1)
xs = np.linspace(0.25, 1, 2)
ax.plot(xs, slope * xs + intercept, color=GREEN, lw=2.5)
ax.set_xlabel("how attractive")
ax.set_ylabel("how kind")
ax.legend(loc="lower left")
save(fig, "09_berkson.png")
