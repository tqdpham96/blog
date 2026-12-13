"""Elliptic curves: the group law, scrambled multiples, and the discrete log.

Post: Elliptic Curves, Group Laws and the Discrete Logarithm
https://tqdpham96.github.io/blog/general/2025/01/14/elliptic-curves.html
"""
import random

import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save
from toycrypto import TOY, TOY_G, TOY_N, Curve, baby_step_giant_step

# 1. Chord and tangent over the real numbers: y^2 = x^3 - x + 1
P, Q = (-1, 1), (0, 1)
# the line y = 1 meets the curve where x^3 - x = 0, so the third point is (1, 1)
print("P + Q on y^2 = x^3 - x + 1:", (1, -1))

# 2. The same rule over a finite field: y^2 = x^3 + 2x + 3 over F_97
E97 = Curve(2, 3, 97)
pts = E97.points()
print(f"points on the curve over F_97: {len(pts)} + the point at infinity = {len(pts) + 1}")
print(f"Hasse bound: |#E - 98| <= 2*sqrt(97) = {2 * 97 ** 0.5:.1f}")
G97 = max(pts, key=E97.order)
print(f"generator {G97} has order {E97.order(G97)}")
multiples = [E97.mul(k, G97) for k in range(1, 13)]
print("first multiples kG:", multiples[:6])

# 3. ECDH on a toy curve with prime group order 9,851
rng = random.Random(2025)
a, b = rng.randrange(1, TOY_N), rng.randrange(1, TOY_N)
A, B = TOY.mul(a, TOY_G), TOY.mul(b, TOY_G)
assert TOY.mul(a, B) == TOY.mul(b, A)
print(f"ECDH: both sides get {TOY.mul(a, B)}")

# 4. The discrete log: brute force vs baby-step giant-step
secret = rng.randrange(1, TOY_N)
target = TOY.mul(secret, TOY_G)
found, steps = baby_step_giant_step(TOY, TOY_G, target, TOY_N)
print(f"BSGS recovered k = {found} (true {secret}) in {steps} group operations; brute force needs up to {TOY_N}")
for bits in [160, 256, 384]:
    print(f"{bits}-bit curve: Pollard rho needs about 2^{bits // 2} = {2 ** (bits // 2):.2e} operations")

# Equivalent security (NIST SP 800-57 Part 1, Table 2)
security = [80, 112, 128, 192, 256]
rsa_bits = [1024, 2048, 3072, 7680, 15360]
ecc_bits = [160, 224, 256, 384, 512]

# Figure 1: the chord and the finite-field scatter
fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
ax = axes[0]
x = np.linspace(-1.3247, 2, 600)
y2 = x ** 3 - x + 1
ax.plot(x, np.sqrt(np.clip(y2, 0, None)), color=BLUE, lw=2)
ax.plot(x, -np.sqrt(np.clip(y2, 0, None)), color=BLUE, lw=2)
ax.axhline(1, color=MUTED, ls="--")
ax.plot([1, 1], [1, -1], color=MUTED, ls=":")
for (px, py), lab, c in [((-1, 1), "P", RED), ((0, 1), "Q", RED), ((1, 1), "R", YELLOW), ((1, -1), "P+Q", GREEN)]:
    ax.plot(px, py, "o", color=c, ms=8)
    ax.annotate(lab, (px, py), textcoords="offset points", xytext=(6, 6))
ax.set_title("over the real numbers", fontsize=10)
ax = axes[1]
ax.scatter(*zip(*pts), s=10, color=BLUE, alpha=0.5)
xs, ys = zip(*multiples)
ax.plot(xs, ys, "-o", color=RED, lw=1, ms=4)
ax.set_title("over F_97: G, 2G, 3G, ... jump around", fontsize=10)
save(fig, "c1_elliptic_curves.png")

# Figure 2: key sizes for the same security
fig, ax = plt.subplots()
ax.plot(security, rsa_bits, "o-", color=RED, lw=2.5, label="RSA modulus")
ax.plot(security, ecc_bits, "o-", color=BLUE, lw=2.5, label="elliptic curve")
ax.set_yscale("log")
ax.set_xlabel("security level (bits)")
ax.set_ylabel("key size (bits, log scale)")
ax.legend()
save(fig, "c1_key_sizes.png")
