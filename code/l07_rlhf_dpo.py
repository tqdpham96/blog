"""KL-regularised RL in closed form, a Bradley-Terry reward model, and DPO reaching the same policy.

Post: KL-Regularized RL, RLHF and Direct Preference Optimization
https://tqdpham96.github.io/blog/general/2025/08/19/teaching-a-model-manners.html

A toy "model" that chooses among 8 possible responses to one prompt.
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, plt, save

rng = np.random.default_rng(1)
names = ["rude", "wrong", "vague", "ok", "good", "great", "flattering", "long-winded"]
true_r = np.array([-2.0, -1.5, -0.5, 0.3, 1.0, 1.6, 1.2, 0.4])   # what humans actually prefer
ref = np.array([0.10, 0.15, 0.25, 0.20, 0.12, 0.05, 0.03, 0.10])  # the pretrained model's habits


def kl(p, q):
    return float(np.sum(p * np.log(p / q)))


def optimal_policy(r, beta):
    """argmax E_pi[r] - beta KL(pi || ref)  =  ref * exp(r / beta) / Z."""
    w = ref * np.exp(r / beta)
    return w / w.sum()


# 1. Collect preferences: pairs sampled from ref, labelled by Bradley-Terry with the true reward
pairs = []
for _ in range(4000):
    a, b = rng.choice(8, size=2, replace=False, p=ref / ref.sum())
    pa = 1 / (1 + np.exp(-(true_r[a] - true_r[b])))
    pairs.append((a, b) if rng.random() < pa else (b, a))       # (winner, loser)
W = np.array(pairs)

# 2. Fit a reward model by maximum likelihood (gradient ascent on log sigma(r_w - r_l))
r_hat = np.zeros(8)
for _ in range(3000):
    m = 1 / (1 + np.exp(-(r_hat[W[:, 0]] - r_hat[W[:, 1]])))
    g = np.zeros(8)
    np.add.at(g, W[:, 0], 1 - m)
    np.add.at(g, W[:, 1], -(1 - m))
    r_hat += 0.5 * g / len(W)
r_hat -= r_hat.mean() - true_r.mean()
print("true reward  :", np.round(true_r, 2))
print("fitted reward:", np.round(r_hat, 2))

# 3. DPO: optimise the policy directly on the same pairs, no reward model
beta = 0.5
logits = np.log(ref).copy()
for _ in range(6000):
    logp = logits - np.log(np.exp(logits).sum())
    h = beta * ((logp[W[:, 0]] - np.log(ref[W[:, 0]])) - (logp[W[:, 1]] - np.log(ref[W[:, 1]])))
    s = 1 / (1 + np.exp(h))                                       # = 1 - sigma(h)
    g = np.zeros(8)
    np.add.at(g, W[:, 0], beta * s)
    np.add.at(g, W[:, 1], -beta * s)
    logits += 2.0 * g / len(W)                                    # softmax shift-invariance handles the rest
pi_dpo = np.exp(logits - logits.max())
pi_dpo /= pi_dpo.sum()
pi_rlhf = optimal_policy(r_hat, beta)
print(f"beta = {beta}: RLHF policy (reward model + KL-RL):", np.round(pi_rlhf, 3))
print(f"beta = {beta}: DPO policy (no reward model)     :", np.round(pi_dpo, 3))
print(f"KL between them: {kl(pi_rlhf, pi_dpo):.4f} nats")

# 4. The reward-KL frontier as beta varies
for b in [5, 2, 1, 0.5, 0.25, 0.1]:
    p = optimal_policy(true_r, b)
    print(f"beta {b:>4}: expected reward {p @ true_r:+.2f}, KL from ref {kl(p, ref):.2f} nats, "
          f"top response '{names[p.argmax()]}' with {p.max():.0%}")
print(f"reference model: expected reward {ref @ true_r:+.2f}")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
betas = np.logspace(-1.3, 1.3, 60)
axes[0].plot([kl(optimal_policy(true_r, b), ref) for b in betas],
             [optimal_policy(true_r, b) @ true_r for b in betas], color=BLUE, lw=2.5)
axes[0].set_xlabel("KL from the reference model (nats)")
axes[0].set_ylabel("expected true reward")
x = np.arange(8)
axes[1].bar(x - 0.27, ref, 0.27, color=MUTED, label="reference")
axes[1].bar(x, pi_rlhf, 0.27, color=BLUE, label="RLHF")
axes[1].bar(x + 0.27, pi_dpo, 0.27, color=GREEN, label="DPO")
axes[1].set_xticks(x, names, rotation=40, fontsize=8)
axes[1].legend(fontsize=8)
save(fig, "l07_rlhf_dpo.png")
