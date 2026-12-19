"""Why reflective prompt optimization can be so sample-efficient, and when fine-tuning pays for itself.

Post: Prompt Optimization vs Fine-Tuning vs RL for Agents (Change the words or change the brain)
https://tqdpham96.github.io/blog/general/2026/09/15/prompts-or-weights.html

1. A toy "skill" is a set of 20 hidden rules. A task tests 3 random rules and succeeds only if the
   agent's instructions cover all 3. Two learners:
   Both start from instructions that already cover 6 rules (what the base model gets right).
     scalar  - perturb the instructions (add/remove one rule at random), evaluate old and new on the
               same batch of 8 tasks, keep the change only if the batch score went up. Learns only
               from a number.
     reflect - after each failed task, read the trace; with probability r the reflection names one
               missing rule, which gets added. Learns from text.
2. Break-even between a long few-shot prompt and a fine-tuned model with a short prompt.
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

K, PER_TASK, INIT_KNOWN = 20, 3, 6


def accuracy(known):
    """Exact probability that a random task's 3 rules are all known."""
    from math import comb
    k = int(known.sum())
    return comb(k, PER_TASK) / comb(K, PER_TASK)


def run_scalar(budget, batch=8, seed=0):
    rng = np.random.default_rng(seed)
    known = np.zeros(K, bool)
    known[:INIT_KNOWN] = True
    used, curve = 0, []
    while used < budget:
        cand = known.copy()
        i = rng.integers(K)
        cand[i] = ~cand[i]
        tasks = [rng.choice(K, PER_TASK, replace=False) for _ in range(batch)]
        s_old = np.mean([known[t].all() for t in tasks])
        s_new = np.mean([cand[t].all() for t in tasks])
        used += 2 * batch
        if s_new > s_old:
            known = cand
        curve.append((used, accuracy(known)))
    return curve


def run_reflect(budget, r=0.5, seed=0):
    rng = np.random.default_rng(seed)
    known = np.zeros(K, bool)
    known[:INIT_KNOWN] = True
    curve = []
    for used in range(1, budget + 1):
        t = rng.choice(K, PER_TASK, replace=False)
        if not known[t].all() and rng.random() < r:
            missing = t[~known[t]]
            known[rng.choice(missing)] = True
        curve.append((used, accuracy(known)))
    return curve


def rollouts_to(curve, target):
    for used, acc in curve:
        if acc >= target:
            return used
    return None


def average_curve(fn, budget, grid, seeds=20, **kw):
    out = []
    for s in range(seeds):
        c = fn(budget, seed=s, **kw)
        xs, ys = zip(*c)
        out.append(np.interp(grid, xs, ys, left=0.0))
    return np.mean(out, 0)


# ---- break-even ------------------------------------------------------------------------------------
PRICE = 3.0 / 1e6            # dollars per input token, base model
FT_PRICE = 4.5 / 1e6         # fine-tuned models often cost more per token
LONG_PROMPT, SHORT_PROMPT = 12_000, 2_000
FT_FIXED = 2_000.0           # data, training, evaluation (dollars, illustrative)


def cost(calls, finetuned):
    if finetuned:
        return FT_FIXED + calls * SHORT_PROMPT * FT_PRICE
    return calls * LONG_PROMPT * PRICE


def break_even():
    return FT_FIXED / (LONG_PROMPT * PRICE - SHORT_PROMPT * FT_PRICE)


def lora_params(d, k, r):
    return r * (d + k), d * k


def main():
    for name, fn, kw in [("scalar reward", run_scalar, {}), ("reflection r=0.5", run_reflect, {}),
                         ("reflection r=0.2", run_reflect, {"r": 0.2})]:
        needs = [rollouts_to(fn(20000, seed=s, **kw), 0.9) for s in range(20)]
        needs = [n for n in needs if n is not None]
        print(f"{name:18s}: rollouts to reach 90% accuracy, median {np.median(needs):7.0f} "
              f"({len(needs)}/20 runs got there within 20,000)")
    print(f"\nBreak-even: fine-tuning pays off after {break_even():,.0f} calls")
    for n in [10_000, 100_000, 1_000_000]:
        print(f"  {n:>9,} calls: long prompt ${cost(n, False):9,.0f}   fine-tuned ${cost(n, True):9,.0f}")
    a, full = lora_params(4096, 4096, 16)
    print(f"\nLoRA rank 16 on a 4096x4096 matrix: {a:,} trainable vs {full:,} ({a / full:.2%})")

    grid = np.linspace(0, 6000, 200)
    fig, ax = plt.subplots()
    ax.plot(grid, average_curve(run_scalar, 6000, grid), color=RED, lw=2.5, label="scalar reward")
    ax.plot(grid, average_curve(run_reflect, 6000, grid), color=GREEN, lw=2.5, label="reflection, r = 0.5")
    ax.plot(grid, average_curve(run_reflect, 6000, grid, r=0.2), color=BLUE, lw=2.5, label="reflection, r = 0.2")
    ax.set_xlabel("rollouts")
    ax.set_ylabel("task success")
    ax.legend()
    save(fig, "a09_prompts_vs_weights.png")


if __name__ == "__main__":
    main()
