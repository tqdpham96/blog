"""Rotary position embeddings: relative positions, long-range decay, and why long contexts break.

Post: Rotary Position Embeddings, Long-Context Extrapolation and Attention Sinks
https://tqdpham96.github.io/blog/general/2025/04/24/reading-a-whole-book.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save

d, base, train_len = 128, 10000, 4096
theta = base ** (-np.arange(0, d, 2) / d)            # one frequency per pair of dimensions


def rotate(v, pos, th=theta):
    """Apply RoPE: rotate each 2-d pair of v by angle pos * theta_i."""
    pairs = v[0::2] + 1j * v[1::2]
    out = pairs * np.exp(1j * pos * th)
    res = np.empty_like(v)
    res[0::2], res[1::2] = out.real, out.imag
    return res


rng = np.random.default_rng(0)
q, k = rng.normal(size=d), rng.normal(size=d)
# 1. The score only depends on the distance m - n
s1 = rotate(q, 100) @ rotate(k, 90)
s2 = rotate(q, 5010) @ rotate(k, 5000)
print(f"score at (100, 90) = {s1:.6f}, at (5010, 5000) = {s2:.6f}  -> same, distance 10 in both")

# 2. Long-range decay: for q = k = all-ones the score is sum_i cos(r * theta_i)
dist = np.arange(0, 20001)
score = np.array([2 * np.cos(r * theta).sum() for r in dist]) / d
for r in [0, 10, 100, 1000, 10000]:
    print(f"distance {r:>5}: normalised score {score[r]:+.3f}")

# 3. Which pairs ever complete a full turn inside the training window?
wavelength = 2 * np.pi / theta
unseen = (wavelength > train_len).sum()
print(f"wavelengths range from {wavelength.min():.1f} to {wavelength.max():,.0f} tokens; "
      f"{unseen} of {d // 2} pairs never complete a full turn within {train_len} tokens")

# 4. Stretching to 4x the context: position interpolation vs NTK-aware base change
scale = 4
theta_pi = theta / scale                              # squeeze positions: every frequency slowed by 4
base_ntk = base * scale ** (d / (d - 2))               # change the base: high frequencies barely move
theta_ntk = base_ntk ** (-np.arange(0, d, 2) / d)
for name, th in [("original", theta), ("interpolation", theta_pi), ("NTK-aware", theta_ntk)]:
    print(f"{name:>13}: fastest pair period {2 * np.pi / th[0]:6.1f} tokens, "
          f"slowest {2 * np.pi / th[-1]:>10,.0f} tokens")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
axes[0].plot(dist[:2000], score[:2000], color=BLUE, lw=1.2)
axes[0].set_xlabel("relative distance m - n")
axes[0].set_ylabel("score (q = k)")
axes[1].semilogy(wavelength, "o", color=RED, ms=3, label="original")
axes[1].semilogy(2 * np.pi / theta_ntk, "o", color=GREEN, ms=3, label="NTK-aware, 4x")
axes[1].axhline(train_len, color=BLUE, ls="--", label="training length")
axes[1].set_xlabel("dimension pair i")
axes[1].set_ylabel("wavelength (tokens)")
axes[1].legend(fontsize=8)
save(fig, "l04_rope.png")
