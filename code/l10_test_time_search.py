"""Spending compute at test time: majority vote, best-of-N with an outcome verifier,
and beam search guided by a process reward model, all on the same budget.

Post: Process Reward Models, Best-of-N and Test-Time Search
https://tqdpham96.github.io/blog/general/2026/01/14/grading-the-steps.html
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, YELLOW, plt, save

rng = np.random.default_rng(0)
L, n_problems, noise = 6, 1500, 0.8          # steps per solution, problems, verifier noise
Ns = [1, 2, 4, 8, 16, 32, 64, 128]
wrong_p = np.array([0.55, 0.2, 0.15, 0.1])  # wrong answers cluster: there is a "popular" mistake
step_ok = rng.beta(5, 1.6, size=n_problems)  # per-step reliability varies by problem difficulty


def sample_paths(p, n):
    """n independent solutions: which steps are right, and the final answer (0 = correct)."""
    steps = rng.random((n, L)) < p
    ok = steps.all(1)
    ans = np.where(ok, 0, 1 + rng.choice(4, size=n, p=wrong_p))
    return steps, ans


def run(N):
    acc = {"pass@N (oracle)": 0, "majority vote": 0, "best-of-N, outcome verifier": 0,
           "beam search, process verifier": 0}
    for p in step_ok:
        steps, ans = sample_paths(p, N)
        acc["pass@N (oracle)"] += (ans == 0).any()
        counts = np.bincount(ans, minlength=5)
        acc["majority vote"] += counts[0] > counts[1:].max()
        orm = (ans == 0) + noise * rng.normal(size=N)
        acc["best-of-N, outcome verifier"] += ans[orm.argmax()] == 0
        # Beam search: B beams, each proposes N / B next steps; keep the B best by PRM score.
        B = max(1, int(round(np.sqrt(N))))
        beams = np.ones(B, dtype=bool)                       # "all steps so far are correct"
        for _ in range(L):
            kids = np.repeat(beams, max(1, N // B)) & (rng.random(B * max(1, N // B)) < p)
            score = kids + noise * rng.normal(size=kids.size)
            beams = kids[np.argsort(-score)[:B]]
        final = beams + noise * rng.normal(size=B)
        acc["beam search, process verifier"] += beams[final.argmax()]
    return {k: v / n_problems for k, v in acc.items()}


table = {N: run(N) for N in Ns}
for N in Ns:
    print(f"N = {N:>3}: " + ", ".join(f"{k} {v:.3f}" for k, v in table[N].items()))
print(f"average single-sample accuracy: {(step_ok ** L).mean():.3f}")

fig, ax = plt.subplots()
for key, c in zip(table[1], [MUTED, YELLOW, BLUE, GREEN]):
    ax.semilogx(Ns, [table[N][key] for N in Ns], "o-", color=c, lw=2, label=key)
ax.set_xlabel("budget N (samples, or step expansions / L)")
ax.set_ylabel("accuracy")
ax.legend(fontsize=8)
save(fig, "l10_search.png")
