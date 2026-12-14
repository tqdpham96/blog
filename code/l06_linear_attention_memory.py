"""Fixed-size memory: how many key-value pairs can a linear-attention state hold?
Additive (plain linear attention) vs the delta rule, plus KV-cache size vs a recurrent state.

Post: State Space Models, Linear Attention and Hybrid Architectures
https://tqdpham96.github.io/blog/general/2025/07/08/do-you-need-to-remember-everything.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save

rng = np.random.default_rng(0)
d, vocab = 64, 4096                      # key/value width, number of possible values
values = rng.normal(size=(vocab, d)) / np.sqrt(d)


def recall(n_pairs, rule, trials=20):
    """Write n (key, value) pairs into a d x d state, then ask for every key.

    Returns (accuracy over all pairs, accuracy on the oldest quarter, accuracy on the newest quarter)."""
    acc, old, new = 0, 0, 0
    for _ in range(trials):
        keys = rng.normal(size=(n_pairs, d))
        keys /= np.linalg.norm(keys, axis=1, keepdims=True)
        ids = rng.integers(vocab, size=n_pairs)
        S = np.zeros((d, d))
        for k, v in zip(keys, values[ids]):
            if rule == "additive":                     # S <- S + v k^T
                S += np.outer(v, k)
            else:                                      # delta rule: S <- S + (v - S k) k^T
                S += np.outer(v - S @ k, k)
        out = keys @ S.T                               # read: S k for every key
        guess = np.argmax(out @ values.T / (np.linalg.norm(values, axis=1) + 1e-9), axis=1)
        hit = guess == ids
        q = max(1, n_pairs // 4)
        acc, old, new = acc + hit.mean(), old + hit[:q].mean(), new + hit[-q:].mean()
    return acc / trials, old / trials, new / trials


ns = [8, 16, 32, 48, 64, 96, 128, 192, 256]
full = {rule: [recall(n, rule) for n in ns] for rule in ["additive", "delta"]}
res = {rule: [r[0] for r in full[rule]] for rule in full}
for i, n in enumerate(ns):
    a, dl = full["additive"][i], full["delta"][i]
    print(f"{n:>3} pairs in a {d}x{d} state: additive {a[0]:.0%} (oldest {a[1]:.0%}, newest {a[2]:.0%}), "
          f"delta rule {dl[0]:.0%} (oldest {dl[1]:.0%}, newest {dl[2]:.0%}); full attention 100%")

# KV cache for a Llama-3-70B-like model (80 layers, 8 KV heads of width 128, 16-bit) vs a fixed state
layers, kv_heads, head_dim, bytes_per = 80, 8, 128, 2
per_token = 2 * layers * kv_heads * head_dim * bytes_per
for ctx in [8_192, 131_072, 1_000_000]:
    print(f"context {ctx:>9,}: KV cache {per_token * ctx / 2 ** 30:7.1f} GiB per sequence")
state = layers * 64 * 128 * 128 * bytes_per          # e.g. 64 heads, each with a 128 x 128 state
print(f"a recurrent layer stack with 128x128 states in 64 heads: {state / 2 ** 20:.0f} MiB, at any length")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
axes[0].plot(ns, res["additive"], "o-", color=RED, lw=2, label="additive (linear attention)")
axes[0].plot(ns, res["delta"], "o-", color=GREEN, lw=2, label="delta rule")
axes[0].axhline(1, color=BLUE, ls="--", label="full attention")
axes[0].axvline(d, color="grey", ls=":")
axes[0].set_xlabel("key-value pairs stored")
axes[0].set_ylabel("recall accuracy")
axes[0].legend(fontsize=8)
ctx = np.logspace(3, 6.3, 50)
axes[1].loglog(ctx, per_token * ctx / 2 ** 30, color=BLUE, lw=2.5, label="KV cache")
axes[1].loglog(ctx, np.full_like(ctx, state / 2 ** 30), color=GREEN, lw=2.5, label="recurrent state")
axes[1].set_xlabel("context length (tokens)")
axes[1].set_ylabel("memory per sequence (GiB)")
axes[1].legend(fontsize=8)
save(fig, "l06_memory.png")
