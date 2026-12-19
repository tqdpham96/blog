"""Two framework ideas in numbers.

Post: LangGraph State Machines vs DSPy Programs (Two ways to stop writing prompts by hand)
https://tqdpham96.github.io/blog/general/2026/04/21/graphs-and-signatures.html

1. A LangGraph-style graph (plan -> act -> check, with retry and replan edges) is a Markov chain with
   absorbing states. The fundamental matrix N = (I - Q)^-1 gives expected visits and absorption odds.
2. A DSPy-style optimizer tries K candidate programs and keeps the one with the best score on a dev set
   of n examples. With noisy scores the winner looks better than it is (the winner's curse).
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

# ---- 1. the graph as an absorbing Markov chain -----------------------------------------------------
STATES = ["plan", "act", "check"]
ABSORB = ["done", "fail"]
# rows: from plan, act, check; columns: plan, act, check | done, fail
P = np.array([
    #  plan  act  check  done  fail
    [0.00, 1.00, 0.00, 0.00, 0.00],   # plan always hands over to act
    [0.00, 0.00, 0.95, 0.00, 0.05],   # act crashes 5% of the time
    [0.10, 0.30, 0.00, 0.60, 0.00],   # check: done 60%, retry act 30%, replan 10%
])


def absorbing_stats(P):
    Q, R = P[:, :3], P[:, 3:]
    N = np.linalg.inv(np.eye(3) - Q)          # expected visits to each transient state
    return N, N @ R                           # absorption probabilities


def simulate_with_budget(P, budget, runs=20000, seed=0):
    """Same chain but the run is stopped after `budget` node visits (a recursion limit)."""
    rng = np.random.default_rng(seed)
    done = 0
    for _ in range(runs):
        s = 0
        for _ in range(budget):
            s = rng.choice(5, p=P[s])
            if s == 3:
                done += 1
                break
            if s == 4:
                break
    return done / runs


# ---- 2. the winner's curse of prompt optimization ---------------------------------------------------

def winners_curse(K, n_dev, true_mean=0.70, true_sd=0.03, reps=4000, seed=1):
    rng = np.random.default_rng(seed)
    true = np.clip(rng.normal(true_mean, true_sd, (reps, K)), 0.01, 0.99)
    dev = rng.binomial(n_dev, true) / n_dev
    best = dev.argmax(1)
    picked_dev = dev[np.arange(reps), best]
    picked_true = true[np.arange(reps), best]
    oracle = true.max(1)
    return picked_dev.mean(), picked_true.mean(), oracle.mean()


def main():
    N, B = absorbing_stats(P)
    print("Expected visits starting from plan:", {s: round(float(v), 2) for s, v in zip(STATES, N[0])})
    print(f"Expected node visits per run: {N[0].sum():.2f}")
    print(f"P(done) = {B[0, 0]:.3f}, P(fail) = {B[0, 1]:.3f}")
    for budget in [3, 6, 10, 25]:
        print(f"  with a limit of {budget:2d} node visits: P(done) = {simulate_with_budget(P, budget):.3f}")

    print("\nWinner's curse: K candidates, dev set of n, true accuracies ~ N(0.70, 0.03)")
    for n in [50, 300]:
        for K in [1, 5, 20, 100]:
            d, t, o = winners_curse(K, n)
            print(f"  n={n:3d} K={K:3d}: winner's dev score {d:.3f}, its true score {t:.3f}, best possible {o:.3f}")

    Ks = [1, 2, 5, 10, 20, 50, 100]
    fig, ax = plt.subplots()
    for n, c in [(50, RED), (300, BLUE)]:
        r = [winners_curse(K, n) for K in Ks]
        ax.semilogx(Ks, [x[0] for x in r], "o--", color=c, label=f"dev score of winner, n={n}")
        ax.semilogx(Ks, [x[1] for x in r], "o-", color=c, lw=2.5, label=f"true score of winner, n={n}")
    ax.semilogx(Ks, [winners_curse(K, 300)[2] for K in Ks], color=GREEN, lw=1.5, label="best candidate")
    ax.axhline(0.70, color=MUTED, ls=":")
    ax.set_xlabel("candidates tried K")
    ax.set_ylabel("accuracy")
    ax.legend(fontsize=8)
    save(fig, "a05_graphs_and_optimizers.png")


if __name__ == "__main__":
    main()
