"""The economics of inference: memory-bound decoding, speculative sampling (exact!), and quantisation error.

Post: Speculative Decoding, Quantization and the Economics of Inference
https://tqdpham96.github.io/blog/general/2026/12/09/why-answering-fast-is-hard.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save

rng = np.random.default_rng(0)

# 1. Decoding one token at batch size 1 reads every weight once: time ~ bytes / memory bandwidth
bandwidth = 3.35e12                                   # bytes/s, roughly one H100 SXM
for params, bits in [(8e9, 16), (70e9, 16), (70e9, 8), (70e9, 4), (405e9, 8)]:
    t = params * bits / 8 / bandwidth
    print(f"{params / 1e9:>4.0f}B params at {bits:>2}-bit: >= {t * 1e3:6.1f} ms per token ({1 / t:6.1f} tokens/s) on one GPU's bandwidth")

# 2. Speculative sampling: draft from q, accept with min(1, p/q), else resample from (p - q)+
V = 6
p = np.array([0.30, 0.25, 0.20, 0.12, 0.08, 0.05])       # big model
q = np.array([0.40, 0.15, 0.25, 0.05, 0.10, 0.05])       # small draft model


def speculative_step():
    x = rng.choice(V, p=q)
    if rng.random() < min(1, p[x] / q[x]):
        return x, True
    resid = np.maximum(p - q, 0)
    return rng.choice(V, p=resid / resid.sum()), False


draws = [speculative_step() for _ in range(200_000)]
freq = np.bincount([x for x, _ in draws], minlength=V) / len(draws)
alpha = np.minimum(p, q).sum()
print("target p        :", p)
print("speculative out :", np.round(freq, 3), "(should match p)")
print(f"acceptance rate: measured {np.mean([a for _, a in draws]):.3f}, theory sum(min(p,q)) = {alpha:.3f} = 1 - TV(p, q)")


def tokens_per_pass(a, gamma):
    """Expected tokens produced per big-model pass when drafting gamma tokens (i.i.d. acceptance a)."""
    return (1 - a ** (gamma + 1)) / (1 - a)


def speedup(a, gamma, c):
    """Wall-clock speedup; c = cost of one draft step relative to one big-model step."""
    return tokens_per_pass(a, gamma) / (gamma * c + 1)


for a in [0.6, 0.8, 0.9]:
    best = max(range(1, 16), key=lambda g: speedup(a, g, 0.05))
    print(f"acceptance {a:.1f}: best draft length {best:>2}, {tokens_per_pass(a, best):.2f} tokens per pass, "
          f"speedup {speedup(a, best, 0.05):.2f}x (draft costs 5% of the big model)")

# 3. Quantisation: round weights to 4 bits, per-tensor vs per-group scales, with a few outliers
w = rng.normal(scale=0.02, size=(1024, 1024))
w[rng.random(w.shape) < 0.001] *= 25                     # rare large weights, as in real models


def quantise(x, bits, group):
    flat = x.reshape(-1, group)
    scale = np.abs(flat).max(1, keepdims=True) / (2 ** (bits - 1) - 1)
    return (np.round(flat / scale) * scale).reshape(x.shape)


for bits in [8, 4]:
    for group, name in [(w.size, "one scale for the whole matrix"), (128, "one scale per 128 weights")]:
        err = np.linalg.norm(quantise(w, bits, group) - w) / np.linalg.norm(w)
        print(f"{bits}-bit, {name:>31}: relative error {err:.2%}")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
gs = np.arange(1, 13)
for a, c in [(0.6, RED), (0.8, YELLOW), (0.9, GREEN)]:
    axes[0].plot(gs, [speedup(a, g, 0.05) for g in gs], "o-", color=c, lw=2, label=f"acceptance {a}")
axes[0].set_xlabel("draft length gamma")
axes[0].set_ylabel("speedup")
axes[0].legend(fontsize=8)
x = np.arange(V)
axes[1].bar(x - 0.2, p, 0.4, color=BLUE, label="big model p")
axes[1].bar(x + 0.2, freq, 0.4, color=GREEN, label="speculative output")
axes[1].legend(fontsize=8)
save(fig, "l15_speculative.png")
