"""The context window as a budget: attention dilution, quadratic token bills, caching and compaction.

Post: Context Engineering, Attention Dilution and the KV Cache (The context window is a budget)
https://tqdpham96.github.io/blog/general/2026/02/03/the-context-window-is-a-budget.html

1. One relevant token competes in a softmax with n-1 distractors whose scores are N(0, 1).
   Its attention weight is about 1 / (1 + (n-1) exp(1/2 - margin)). We check it by simulation.
2. An agent that appends observations re-reads the whole history every step, so the total
   number of input tokens grows like T^2. Prompt caching and compaction change the bill.
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save

# ---- 1. attention dilution ---------------------------------------------------------------


def weight_formula(n, margin, sigma=1.0):
    return 1 / (1 + (n - 1) * np.exp(sigma ** 2 / 2 - margin))


def weight_sim(n, margin, sigma=1.0, reps=200, seed=0):
    rng = np.random.default_rng(seed)
    w = []
    for _ in range(reps):
        s = rng.normal(0, sigma, n - 1)
        w.append(np.exp(margin) / (np.exp(margin) + np.exp(s).sum()))
    return float(np.mean(w))


# ---- 2. token bill of an agent loop --------------------------------------------------------
PRICE_IN, PRICE_CACHE_READ, PRICE_CACHE_WRITE = 3.0, 0.30, 3.75   # dollars per million input tokens
C0, DC, STEPS = 8_000, 2_500, 120                                  # prefix, tokens added per step, steps


def loop_cost(steps=STEPS, c0=C0, dc=DC, cache=False, compact_at=None, summary=6_000):
    """Cumulative input cost per step. With caching, the old prefix is read from cache and only the
    newly appended tokens are written. With compaction, the history is replaced by a summary when the
    context exceeds compact_at tokens (the compaction call itself costs one full read)."""
    ctx, total, out = c0, 0.0, []
    for _ in range(steps):
        if compact_at and ctx > compact_at:
            total += ctx * PRICE_IN / 1e6          # one uncached pass to write the summary
            ctx = c0 + summary
            total += ctx * PRICE_CACHE_WRITE / 1e6 if cache else 0
        if cache:
            total += (ctx - dc) * PRICE_CACHE_READ / 1e6 + dc * PRICE_CACHE_WRITE / 1e6
        else:
            total += ctx * PRICE_IN / 1e6
        out.append(total)
        ctx += dc
    return np.array(out)


def kv_cache_bytes(tokens, layers=80, kv_heads=8, head_dim=128, bytes_per=2):
    """Keys and values for every layer and KV head: 2 * L * H_kv * d * bytes per token."""
    return 2 * layers * kv_heads * head_dim * bytes_per * tokens


def main():
    print("Attention weight on the one relevant token (formula vs simulation)")
    for margin in [5, 8, 11]:
        for n in [100, 10_000, 1_000_000]:
            sim = weight_sim(n, margin, reps=50 if n > 10_000 else 200)
            print(f"  margin {margin:2d}, n={n:>9,}: formula {weight_formula(n, margin):.3f}, sim {sim:.3f}")

    t = np.arange(1, STEPS + 1)
    naive_tokens = (C0 + DC * (t - 1)).sum()
    print(f"\n{STEPS} steps, prefix {C0:,}, +{DC:,} per step: {naive_tokens / 1e6:.1f}M input tokens "
          f"(= T*c0 + dc*T(T-1)/2 = {(STEPS * C0 + DC * STEPS * (STEPS - 1) / 2) / 1e6:.1f}M)")
    plain = loop_cost()
    cached = loop_cost(cache=True)
    compact = loop_cost(cache=True, compact_at=100_000)
    for name, c in [("no cache", plain), ("cache", cached), ("cache + compaction at 100k", compact)]:
        print(f"  {name:28s} ${c[-1]:7.2f}")
    print(f"\nKV cache, 80 layers, 8 KV heads of 128 dims, fp16: {kv_cache_bytes(1) / 1e6:.2f} MB per token, "
          f"{kv_cache_bytes(100_000) / 1e9:.0f} GB for 100k tokens")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    n = np.logspace(1, 6, 60)
    for margin, c in [(5, RED), (8, YELLOW), (11, GREEN)]:
        ax[0].semilogx(n, weight_formula(n, margin), color=c, lw=2.5, label=f"margin {margin}")
    ax[0].set_xlabel("tokens in context")
    ax[0].set_ylabel("attention on the relevant token")
    ax[0].legend()
    for c, col, lab in [(plain, RED, "no cache"), (cached, BLUE, "prompt cache"),
                        (compact, GREEN, "cache + compaction")]:
        ax[1].plot(t, c, color=col, lw=2.5, label=lab)
    ax[1].set_xlabel("agent step")
    ax[1].set_ylabel("cumulative input cost ($)")
    ax[1].legend()
    save(fig, "a02_context_budget.png")


if __name__ == "__main__":
    main()
