"""Design patterns in numbers: retries, reflection, and acting in code.

Post: ReAct, CodeAct, Reflexion and Plan-and-Execute (Think, act, look, repeat)
https://tqdpham96.github.io/blog/general/2026/05/19/think-act-observe.html

1. Retrying a task r times. If every task had the same success rate p, success would be 1-(1-p)^r.
   Real tasks differ: some are easy, some are nearly impossible for this agent. With p ~ Beta(a, b)
   the curve flattens. Reflection with informative feedback raises p after each failure.
2. ReAct makes one LLM call per tool call; CodeAct can bundle several calls in one code action.
   Because every LLM call re-reads the context, fewer turns also means far fewer tokens.
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save

A_, B_ = 0.6, 0.6          # Beta(0.6, 0.6): mean 0.5, many tasks near 0 or 1


def independent(r, p=0.5):
    return 1 - (1 - p) ** r


def heterogeneous(r, a=A_, b=B_, n=200000, seed=0):
    p = np.random.default_rng(seed).beta(a, b, n)
    return float(np.mean(1 - (1 - p) ** r))


def reflective(r, eta, a=A_, b=B_, n=200000, seed=0):
    """After each failure, p <- p + eta (1 - p): feedback that actually tells you something."""
    p = np.random.default_rng(seed).beta(a, b, n)
    fail_all = np.ones(n)
    for _ in range(r):
        fail_all *= 1 - p
        p = p + eta * (1 - p) * (p > 0.02)   # hopeless tasks stay hopeless
    return float(np.mean(1 - fail_all))


def turns_and_tokens(k, per_action=1, c0=6000, per_call_tokens=600):
    """k tool calls bundled per_action at a time. Each LLM turn re-reads the context, which grows by
    per_call_tokens per tool call (call + result)."""
    turns = int(np.ceil(k / per_action))
    tokens, ctx = 0, c0
    for t in range(turns):
        tokens += ctx
        ctx += per_call_tokens * min(per_action, k - t * per_action)
    return turns, tokens


def main():
    print("Success within r attempts (mean single-attempt success 0.5 in every case):")
    print("  r   independent  heterogeneous  reflect(0.2)  reflect(0.5)")
    for r in [1, 2, 3, 5, 10]:
        print(f"  {r:2d}  {independent(r):10.1%}  {heterogeneous(r):12.1%}  {reflective(r, 0.2):11.1%}"
              f"  {reflective(r, 0.5):11.1%}")
    print("\nReAct (1 tool call per turn) vs CodeAct (up to 5 per turn):")
    for k in [3, 10, 30]:
        t1, x1 = turns_and_tokens(k, 1)
        t5, x5 = turns_and_tokens(k, 5)
        print(f"  {k:2d} tool calls: ReAct {t1:2d} turns, {x1 / 1e3:6.0f}k tokens | CodeAct {t5:2d} turns, "
              f"{x5 / 1e3:5.0f}k tokens")

    rs = np.arange(1, 11)
    fig, ax = plt.subplots()
    ax.plot(rs, independent(rs), color=MUTED, ls="--", lw=2, label="every task p = 0.5")
    ax.plot(rs, [heterogeneous(r) for r in rs], color=RED, lw=2.5, label="tasks differ, blind retry")
    ax.plot(rs, [reflective(r, 0.2) for r in rs], color=YELLOW, lw=2.5, label="reflection, weak feedback")
    ax.plot(rs, [reflective(r, 0.5) for r in rs], color=GREEN, lw=2.5, label="reflection, strong feedback")
    ax.set_xlabel("attempts")
    ax.set_ylabel("task solved")
    ax.legend()
    save(fig, "a06_patterns.png")


if __name__ == "__main__":
    main()
