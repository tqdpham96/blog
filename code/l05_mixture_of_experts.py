"""Mixture of experts: why routers collapse onto a few experts, and two ways to stop it.

Post: Mixture of Experts, Top-k Routing and Load Balancing
https://tqdpham96.github.io/blog/general/2025/05/27/a-thousand-experts.html

A deliberately simple model of the rich-get-richer loop: experts that receive more tokens
get better, and a router that chases quality sends them even more tokens.
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save

E, K, C = 16, 2, 16            # experts, experts per token, token "topics"
steps, batch = 600, 512


def run(mode, seed=0):
    rng = np.random.default_rng(seed)
    z = rng.normal(scale=0.01, size=(C, E))          # router logits per topic
    skill = np.zeros((E, C))                          # how good each expert is at each topic
    general = np.zeros(E)                             # how good each expert is overall
    bias = np.zeros(E)                                # only used by the bias-balancing router
    loads = []
    for _ in range(steps):
        topics = rng.integers(C, size=batch)
        logits = z[topics] + rng.gumbel(size=(batch, E)) * 0.3
        chosen = np.argsort(-(logits + bias), axis=1)[:, :K]      # top-k selection
        load = np.bincount(chosen.ravel(), minlength=E) / (batch * K)
        loads.append(load)
        # experts improve on what they see: a general skill plus a topic-specific one
        general += 0.5 * load
        np.add.at(skill, (chosen.ravel(), np.repeat(topics, K)), 2.0 / batch)
        # router: push logits towards experts that did better than average (standardised)
        quality = general[chosen] + skill[chosen, topics[:, None]]
        adv = (quality - quality.mean()) / (quality.std() + 1e-9)
        np.add.at(z, (np.repeat(topics, K), chosen.ravel()), 0.5 * adv.ravel() * C / batch)
        if mode == "aux":     # Switch-style auxiliary loss: gradient of alpha * E * sum f_i P_i
            P = np.exp(z - z.max(1, keepdims=True))
            P /= P.sum(1, keepdims=True)
            z -= 0.4 * E * (load - 1 / E)[None, :] * P
        if mode == "bias":    # auxiliary-loss-free: nudge a selection-only bias against the load
            bias -= 0.02 * np.sign(load - 1 / E)
    return np.array(loads), skill


results = {}
for mode in ["none", "aux", "bias"]:
    loads, skill = run(mode)
    final = loads[-50:].mean(0)
    results[mode] = (loads, final)
    used = (final > 0.01).sum()
    print(f"{mode:>4}: max expert load {final.max():.1%} (fair share {1 / E:.1%}), "
          f"experts with >1% of tokens: {used}/{E}, entropy {-(final[final > 0] * np.log2(final[final > 0])).sum():.2f} bits (max 4)")
    print("      final loads:", " ".join(f"{v:.2f}" for v in np.sort(final)[::-1]))

# Total vs active parameters of some public MoE models (billions), from their papers / model cards
models = [("Mixtral 8x7B", 46.7, 12.9), ("DeepSeek-V3", 671, 37), ("Llama 4 Maverick", 400, 17), ("Qwen3-235B-A22B", 235, 22)]
for name, total, active in models:
    print(f"{name:>16}: {total:6.1f}B total, {active:5.1f}B active per token ({active / total:.0%})")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for mode, c in [("none", RED), ("aux", BLUE), ("bias", GREEN)]:
    axes[0].bar(np.arange(E) + {"none": -0.27, "aux": 0, "bias": 0.27}[mode], np.sort(results[mode][1])[::-1],
                width=0.27, color=c, label=mode)
    loads = results[mode][0]
    axes[1].plot(loads.max(1), color=c, lw=2, label=mode)
axes[0].set_xlabel("experts, busiest first")
axes[0].set_ylabel("share of tokens")
axes[0].legend()
axes[1].set_xlabel("training step")
axes[1].set_ylabel("busiest expert's share")
save(fig, "l05_moe_load.png")
