"""Masked diffusion decoding on a toy language: unmasking several tokens per step breaks
dependencies, and which tokens you commit together matters as much as how many.

Post: Masked Diffusion Language Models and Parallel Decoding
https://tqdpham96.github.io/blog/general/2026/02/25/writing-the-whole-paragraph-at-once.html

The "language" is a Markov chain with some forbidden transitions, so we can compute the exact
conditional of any masked position (a perfect denoiser) and count invalid outputs.
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save

V, L = 4, 12
T = np.array([[0.05, 0.90, 0.05, 0.00],      # rows: current token, columns: next token
              [0.90, 0.05, 0.00, 0.05],
              [0.00, 0.05, 0.05, 0.90],
              [0.05, 0.00, 0.90, 0.05]])
start = np.full(V, 1 / V)
T_model = 0.999 * T + 0.001 / V             # the denoiser's view: never exactly zero, so it can
                                            # still answer after an impossible pair has been revealed


def marginals(seq):
    """Exact p(x_i | revealed tokens) for every position (forward-backward with evidence)."""
    ev = np.ones((L, V))
    for i, t in enumerate(seq):
        if t >= 0:
            ev[i] = np.eye(V)[t]
    fwd = np.zeros((L, V))
    fwd[0] = start * ev[0]
    for i in range(1, L):
        fwd[i] = (fwd[i - 1] @ T_model) * ev[i]
        fwd[i] /= fwd[i].sum()
    bwd = np.ones((L, V))
    for i in range(L - 2, -1, -1):
        bwd[i] = T_model @ (bwd[i + 1] * ev[i + 1])
        bwd[i] /= bwd[i].sum()
    m = fwd * bwd
    return m / m.sum(1, keepdims=True)


def generate(per_step, order, rng):
    seq = -np.ones(L, dtype=int)                 # -1 = [MASK]
    steps = 0
    while (seq < 0).any():
        steps += 1
        m = marginals(seq)
        masked = np.flatnonzero(seq < 0)
        k = min(per_step, masked.size)
        if order == "random":
            pick = rng.choice(masked, size=k, replace=False)
        else:                                    # most confident positions first (random tie-breaks)
            conf = m[masked].max(1) + 1e-9 * rng.random(masked.size)
            ranked = masked[np.argsort(-conf)]
            if order == "confident":
                pick = ranked[:k]
            else:                                # "spaced": skip neighbours of positions already picked
                pick = []
                for i in ranked:
                    if all(abs(i - j) > 1 for j in pick):
                        pick.append(i)
                    if len(pick) == k:
                        break
                pick = pick or [ranked[0]]
        for i in pick:                           # sampled independently, in parallel
            seq[i] = rng.choice(V, p=m[i])
    return seq, steps


def invalid(seq):
    return any(T[a, b] == 0 for a, b in zip(seq[:-1], seq[1:]))


rng = np.random.default_rng(0)
n = 3000
rates, used = {}, {}
for order in ["random", "confident", "spaced"]:
    rates[order], used[order] = [], []
    for per_step in [1, 2, 3, 4, 6, 12]:
        runs = [generate(per_step, order, rng) for _ in range(n)]
        bad = np.mean([invalid(s) for s, _ in runs])
        st = np.mean([k for _, k in runs])
        rates[order].append(bad)
        used[order].append(st)
        print(f"{order:>9} order, up to {per_step:>2} tokens per step ({st:4.1f} steps on average): {bad:.1%} invalid")

# Why: two masked neighbours each look fine on their own, but not together
m = marginals(-np.ones(L, dtype=int))
pair = np.outer(m[5], m[6])
joint_bad = sum(pair[a, b] for a in range(V) for b in range(V) if T[a, b] == 0)
print(f"sampling positions 5 and 6 independently from scratch: {joint_bad:.1%} chance of a forbidden pair")

fig, ax = plt.subplots()
ax.plot(used["random"], rates["random"], "o-", color=RED, lw=2, label="random positions")
ax.plot(used["confident"], rates["confident"], "o-", color=BLUE, lw=2, label="most confident first")
ax.plot(used["spaced"], rates["spaced"], "o-", color=GREEN, lw=2, label="confident, never two neighbours")
ax.set_xlabel("denoising steps for 12 tokens")
ax.set_ylabel("invalid sequences")
ax.legend()
save(fig, "l11_parallel_decoding.png")
