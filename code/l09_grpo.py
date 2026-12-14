"""GRPO on a toy "reasoning" task with a verifiable reward, and what RL does to pass@k.

Post: RL with Verifiable Rewards, GRPO and the Rise of Reasoning Models
https://tqdpham96.github.io/blog/general/2025/12/03/teaching-a-model-to-think-longer.html

Each problem needs a chain of L correct steps (A choices per step). The reward is 1 only if every
step is right, like checking a final answer. The "pretrained" model has some knowledge of every
problem; RL can only adjust shared habits on top of it.
"""
from math import comb

import numpy as np

from blogviz import BLUE, MUTED, RED, plt, save

rng = np.random.default_rng(0)
P, L, A, G = 60, 4, 4, 8                   # problems, steps, actions per step, group size
common = rng.random(P) < 0.7               # 70% of problems follow the "usual" pattern (action 0 at each step)
answers = np.where(common[:, None], 0, rng.integers(1, A, size=(P, L)))
know = rng.normal(scale=0.6, size=(P, L, A))
know[np.arange(P)[:, None], np.arange(L)[None, :], answers] += 0.9     # partial knowledge of the right step


def probs(theta):
    z = know + theta[None]                 # theta: shared, learnable habits (L x A)
    z = np.exp(z - z.max(-1, keepdims=True))
    return z / z.sum(-1, keepdims=True)


def train(advantage, steps=400, lr=0.5, seed=1):
    r = np.random.default_rng(seed)
    theta, curve = np.zeros((L, A)), []
    for _ in range(steps):
        pr = probs(theta)
        batch = r.choice(P, size=16)
        grad = np.zeros((L, A))
        rewards = []
        for p in batch:
            acts = np.array([[r.choice(A, p=pr[p, j]) for j in range(L)] for _ in range(G)])
            rew = (acts == answers[p]).all(1).astype(float)
            rewards.append(rew.mean())
            adv = advantage(rew)
            for g in range(G):
                onehot = np.eye(A)[acts[g]]                  # d log pi / d theta = onehot - pi
                grad += adv[g] * (onehot - pr[p])
        theta += lr * grad / (len(batch) * G)
        curve.append(np.mean(rewards))
    return theta, np.array(curve)


grpo = lambda r: (r - r.mean()) / (r.std() + 1e-6)          # group-relative advantage  # noqa: E731
plain = lambda r: r                                          # REINFORCE without a baseline  # noqa: E731
theta_grpo, curve_grpo = train(grpo)
theta_plain, curve_plain = train(plain)


def pass_at_k(theta, ks):
    """Exact pass@k averaged over problems: 1 - (1 - p_solve)^k."""
    pr = probs(theta)
    p_solve = pr[np.arange(P)[:, None], np.arange(L)[None, :], answers].prod(1)
    return p_solve, {k: float(np.mean(1 - (1 - p_solve) ** k)) for k in ks}


ks = [1, 2, 4, 8, 16, 32, 64, 128, 256, 1024]
ps_base, base = pass_at_k(np.zeros((L, A)), ks)
ps_rl, rl = pass_at_k(theta_grpo, ks)
for k in ks:
    print(f"pass@{k:<4}: base {base[k]:.3f}   after GRPO {rl[k]:.3f}")
print(f"usual-pattern problems: solve rate {ps_base[common].mean():.3f} -> {ps_rl[common].mean():.3f}")
print(f"unusual problems      : solve rate {ps_base[~common].mean():.4f} -> {ps_rl[~common].mean():.5f}")
print(f"training reward, last 50 steps: GRPO {curve_grpo[-50:].mean():.3f}, no baseline {curve_plain[-50:].mean():.3f}")

# The unbiased pass@k estimator from n samples with c correct (Chen et al. 2021)
n, c = 20, 3
print(f"estimator check: n={n}, c={c}: pass@5 = {1 - comb(n - c, 5) / comb(n, 5):.3f}")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
axes[0].semilogx(ks, [base[k] for k in ks], "o-", color=MUTED, lw=2, label="base model")
axes[0].semilogx(ks, [rl[k] for k in ks], "o-", color=RED, lw=2, label="after GRPO")
axes[0].set_xlabel("k (samples per problem)")
axes[0].set_ylabel("pass@k")
axes[0].legend()
w = 10
axes[1].plot(np.convolve(curve_grpo, np.ones(w) / w, "valid"), color=RED, lw=2, label="GRPO")
axes[1].plot(np.convolve(curve_plain, np.ones(w) / w, "valid"), color=BLUE, lw=2, label="no baseline")
axes[1].set_xlabel("training step")
axes[1].set_ylabel("average reward")
axes[1].legend()
save(fig, "l09_grpo.png")
