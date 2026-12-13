"""Productive, okay and slump weeks as a Markov chain.

Post: Markov Chains, Transition Matrices and Stationary Distributions
https://tqdpham96.github.io/blog/general/2025/12/19/where-you-end-up.html
"""
import numpy as np

from blogviz import GREEN, MUTED, RED, plt, save

states = ["productive", "okay", "slump"]
P = np.array([[0.6, 0.3, 0.1],
              [0.3, 0.5, 0.2],
              [0.1, 0.4, 0.5]])


def stationary(P):
    """Left eigenvector of P with eigenvalue 1, normalised to sum to 1."""
    vals, vecs = np.linalg.eig(P.T)
    v = np.real(vecs[:, np.argmin(abs(vals - 1))])
    return v / v.sum()


pi = stationary(P)
lam2 = sorted(abs(np.linalg.eigvals(P)))[-2]
print("long run:", {s: f"{p:.0%}" for s, p in zip(states, pi)})
print(f"|lambda_2| = {lam2:.2f}  (memory of the start shrinks by this factor each week)")

# Change one transition: recover from a slump faster.
P2 = P.copy()
P2[2] = [0.1, 0.6, 0.3]
print("after the tweak:", {s: f"{p:.0%}" for s, p in zip(states, stationary(P2))})

# Convergence from two different starts.
weeks = np.arange(13)
fig, ax = plt.subplots()
for start, c, lab in [([1, 0, 0], GREEN, "start productive"), ([0, 0, 1], RED, "start in a slump")]:
    dist, slump = np.array(start, float), []
    for _ in weeks:
        slump.append(dist[2])
        dist = dist @ P
    ax.plot(weeks, slump, "o-", color=c, lw=2.5, label=lab)
ax.axhline(pi[2], color=MUTED, ls="--", label=f"long run: {pi[2]:.0%}")
ax.set_ylim(0, 1)
ax.set_xlabel("weeks from now")
ax.set_ylabel("chance of a slump week")
ax.legend()
save(fig, "13_markov_convergence.png")
