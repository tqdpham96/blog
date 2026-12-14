"""Chinchilla scaling law: compute-optimal sizes, and what changes once you pay for inference.

Post: Scaling Laws, Compute-Optimal Training and Inference-Time Scaling
https://tqdpham96.github.io/blog/general/2025/01/22/scaling-laws.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save

# Parametric loss L(N, D) = E + A / N^alpha + B / D^beta.
# Hoffmann et al. (2022) fitted this form; we use the corrected fit from Besiroglu et al. (2024),
# which agrees with Chinchilla's other two methods (about 20 tokens per parameter).
E, A, B, alpha, beta = 1.8172, 482.01, 2085.43, 0.3478, 0.3658


def loss(N, D):
    return E + A / N ** alpha + B / D ** beta


def optimal_split(C):
    """Minimise L(N, D) subject to C = 6 N D (closed form from Lagrange multipliers)."""
    G = (alpha * A / (beta * B)) ** (1 / (alpha + beta))
    N = G * (C / 6) ** (beta / (alpha + beta))
    return N, C / (6 * N)


print(f"exponents: N_opt ~ C^{beta / (alpha + beta):.2f}, D_opt ~ C^{alpha / (alpha + beta):.2f}")
for C in [1e21, 1e22, 1e23, 1e24, 1e25]:
    N, D = optimal_split(C)
    print(f"C = {C:.0e} FLOPs: N* = {N / 1e9:7.1f}B params, D* = {D / 1e9:8.0f}B tokens, "
          f"tokens/param = {D / N:5.1f}, loss = {loss(N, D):.3f}")

# Chinchilla itself: 70B params on 1.4T tokens
print(f"Chinchilla (70B, 1.4T): loss {loss(70e9, 1.4e12):.3f}; Gopher (280B, 300B): loss {loss(280e9, 300e9):.3f}")


# Once the model is served, inference costs about 2N FLOPs per token.
def cheapest_model(target_loss, inference_tokens):
    """Smallest total compute (train 6ND + serve 2N*I) that reaches target_loss."""
    best = None
    for N in np.logspace(9, 12, 3000):
        gap = target_loss - E - A / N ** alpha
        if gap <= 0:
            continue
        D = (B / gap) ** (1 / beta)
        total = 6 * N * D + 2 * N * inference_tokens
        if best is None or total < best[0]:
            best = (total, N, D)
    return best


target = loss(*optimal_split(1e24))
for I in [0, 1e12, 1e13, 1e14]:
    total, N, D = cheapest_model(target, I)
    print(f"serve {I:.0e} tokens: best N = {N / 1e9:5.1f}B, D = {D / 1e12:5.1f}T tokens, tokens/param = {D / N:6.0f}")

# Figure 1: isoFLOP curves
fig, ax = plt.subplots()
for C, c in [(1e21, BLUE), (1e22, GREEN), (1e23, YELLOW), (1e24, RED)]:
    Ns = np.logspace(8, 12, 300)
    ax.plot(Ns, loss(Ns, C / (6 * Ns)), color=c, lw=2.5, label=f"C = {C:.0e}")
    N, D = optimal_split(C)
    ax.plot(N, loss(N, D), "o", color=c)
ax.set_xscale("log")
ax.set_ylim(1.9, 3.4)
ax.set_xlabel("parameters N")
ax.set_ylabel("predicted loss")
ax.legend()
save(fig, "l01_isoflop.png")

# Figure 2: inference changes the best model size
Is = np.logspace(10, 14.5, 30)
fig, ax = plt.subplots()
ax.plot(Is, [cheapest_model(target, I)[1] for I in Is], color=RED, lw=2.5)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("tokens served over the model's life")
ax.set_ylabel("cheapest model size N")
save(fig, "l01_inference_tradeoff.png")
