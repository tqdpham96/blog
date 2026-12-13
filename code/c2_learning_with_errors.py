"""Learning With Errors: noise as a feature, and why a bad basis hides a lattice.

Post: Lattices, Learning With Errors and Post-Quantum Key Exchange
https://tqdpham96.github.io/blog/general/2025/03/18/learning-with-errors.html
"""
import random
import statistics

import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save
from toycrypto import ToyLWE

q = 3329
rng = random.Random(7)

# 1. Decryption noise with small, ML-KEM-like errors
lwe = ToyLWE(seed=1)
noise = []
for _ in range(3000):
    bit = rng.getrandbits(1)
    ct = lwe.encrypt(bit)
    assert lwe.decrypt(ct) == bit
    noise.append(lwe.noise(ct, bit))
print(f"q = {q}, safe window |noise| < q/4 = {q // 4}")
print(f"observed noise: sd {statistics.pstdev(noise):.1f}, largest {max(map(abs, noise))}, failures 0 of 3000")

# 2. Make the errors wider and watch decryption start failing
sigmas = [5, 20, 40, 60, 80, 100, 120, 150]
fail = []
for sg in sigmas:
    toy = ToyLWE(seed=2, sigma=sg)
    bad = 0
    for _ in range(600):
        bit = rng.getrandbits(1)
        bad += toy.decrypt(toy.encrypt(bit)) != bit
    fail.append(bad / 600)
    print(f"error sd {sg:>3}: decryption failure rate {bad / 600:.1%}")

# 3. Two bases for the same lattice: good (short, orthogonal-ish) vs bad (long, skewed)
good = np.array([[3, 1], [1, 3]])
bad = np.array([[3, 1], [16, 8]])            # = U @ good with U = [[1, 0], [5, 1]], det(U) = 1
print("same lattice?", round(abs(np.linalg.det(good))), round(abs(np.linalg.det(bad))))
target = np.array([11.4, 7.3])


def babai(basis, t):
    coeffs = np.rint(np.linalg.solve(basis.T, t))
    return coeffs @ basis


for name, basis in [("good", good), ("bad", bad)]:
    v = babai(basis, target)
    print(f"Babai rounding with the {name} basis -> {v}, distance {np.linalg.norm(v - target):.2f}")

# ML-KEM parameter sets (FIPS 203): n = 256, q = 3329
for name, k in [("ML-KEM-512", 2), ("ML-KEM-768", 3), ("ML-KEM-1024", 4)]:
    print(f"{name}: module rank k = {k}, lattice dimension n*k = {256 * k}")

# Figure 1: noise histogram vs the decryption window
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
ax = axes[0]
ax.hist(noise, bins=31, color=BLUE, alpha=0.7)
ax.axvline(q // 4, color=RED, ls="--")
ax.axvline(-(q // 4), color=RED, ls="--")
ax.set_xlim(-900, 900)
ax.set_title("small noise: far inside the window", fontsize=10)
ax.set_xlabel("noise left after decryption")
ax = axes[1]
ax.plot(sigmas, fail, "o-", color=RED, lw=2.5)
ax.set_xlabel("width of each error term (sd)")
ax.set_ylabel("decryption failure rate")
ax.set_title("too much noise: the message is lost", fontsize=10)
save(fig, "c2_lwe_noise.png")

# Figure 2: one lattice, two bases
pts = np.array([i * good[0] + j * good[1] for i in range(-6, 8) for j in range(-6, 8)])
fig, ax = plt.subplots(figsize=(6, 5))
ax.scatter(pts[:, 0], pts[:, 1], s=12, color=MUTED)
for v, c in [(good[0], GREEN), (good[1], GREEN), (bad[0], RED), (bad[1], RED)]:
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=c, lw=2))
ax.plot(*target, "*", color=YELLOW, ms=14)
ax.set_xlim(-4, 20)
ax.set_ylim(-4, 14)
ax.set_aspect("equal")
ax.set_title("green: good basis, red: bad basis, star: target", fontsize=10)
save(fig, "c2_two_bases.png")
