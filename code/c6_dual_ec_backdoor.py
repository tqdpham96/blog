"""A toy Dual_EC_DRBG and its trapdoor, plus a back-of-envelope escrow risk model.

Post: Exceptional Access, Dual_EC_DRBG and the New Crypto Wars
https://tqdpham96.github.io/blog/general/2025/11/28/crypto-wars.html
"""
import random

import numpy as np

from blogviz import BLUE, RED, YELLOW, plt, save
from toycrypto import TOY, TOY_G, TOY_N

rng = random.Random(1)

# The designer picks Q, then secretly picks e and publishes P = e * Q
Q = TOY_G
e = rng.randrange(2, TOY_N)
P = TOY.mul(e, Q)


class DualEC:
    """Simplified Dual_EC: no output truncation, which makes the attack instant."""

    def __init__(self, seed):
        self.s = seed

    def next(self):
        r = TOY.mul(self.s, P)[0]          # r = x(s * P)
        out = TOY.mul(r, Q)[0]             # output = x(r * Q)
        self.s = TOY.mul(r, P)[0]          # new state = x(r * P)
        return out


victim = DualEC(seed=rng.randrange(1, TOY_N))
outputs = [victim.next() for _ in range(6)]
print("victim's random outputs:", outputs)

# The attacker knows e. From ONE output o = x(rQ): lift to the point rQ, multiply by e -> rP
o = outputs[0]
R = TOY.lift_x(o)[0]                       # either sign works: x(e * (-R)) = x(e * R)
state = TOY.mul(e, R)[0]                   # = x(r * P) = the victim's next state
attacker = DualEC(seed=state)
predicted = [attacker.next() for _ in range(5)]
print("attacker predicts the rest:", predicted, "correct:", predicted == outputs[1:])


# A crude model: each of N access points has a small chance p per year of being compromised
def p_any_breach(p, n_points, years):
    return 1 - (1 - p) ** (n_points * years)


for n_pts in [1, 10, 100]:
    print(f"{n_pts:>3} access points, 0.5%/year each: {p_any_breach(0.005, n_pts, 10):.0%} chance of a breach within 10 years")

t = np.arange(0, 21)
fig, ax = plt.subplots()
for n_pts, c in [(1, BLUE), (10, YELLOW), (100, RED)]:
    ax.plot(t, p_any_breach(0.005, n_pts, t), color=c, lw=2.5, label=f"{n_pts} places holding keys")
ax.set_xlabel("years")
ax.set_ylabel("chance of at least one breach")
ax.set_title("illustrative: 0.5% chance per place per year", fontsize=10)
ax.legend()
save(fig, "c6_escrow_risk.png")
