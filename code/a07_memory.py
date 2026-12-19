"""Agent memory strategies on a long, simulated conversation.

Post: MemGPT, Memory Hierarchies and What Agents Should Remember (An operating system for memory)
https://tqdpham96.github.io/blog/general/2026/06/23/an-os-for-memory.html

A user mentions 600 facts over 600 turns; 20% of them later get updated ("I moved to Hanoi").
At the end we ask about every fact and score whether the agent gives the CURRENT value.

  window      keep the last W turns verbatim, drop the rest
  summary     compact every C turns; each compaction keeps a given fact with probability s
  retrieval   store every fact; retrieve by relevance; optionally rank ties by recency
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save

TURNS, UPDATE_SHARE = 600, 0.2
W, C, KEEP = 120, 60, 0.85
R_RECALL = 0.92                        # chance the right memory is in the retrieved top-k


def simulate(seed=0):
    rng = np.random.default_rng(seed)
    told = np.arange(TURNS)                                   # fact i first stated at turn i
    updated = rng.random(TURNS) < UPDATE_SHARE
    update_time = np.where(updated, rng.integers(told + 1, TURNS + 60), -1)
    update_time = np.where(update_time >= TURNS, -1, update_time)
    updated = update_time >= 0
    last = np.where(updated, update_time, told)                # when the current value was stated
    age = TURNS - last
    res = {}
    # window: you need the latest statement inside the window
    res["window"] = (age <= W) * 0.95
    # summary: the current value must survive every compaction since it was said
    compactions = age // C
    res["summary"] = KEEP ** compactions * 0.95
    # retrieval by relevance only: if the fact was updated, old and new are equally relevant -> coin flip
    hit = rng.random(TURNS) < R_RECALL
    stale_ok = np.where(updated, rng.random(TURNS) < 0.5, True)
    res["retrieval"] = (hit & stale_ok).astype(float)
    # retrieval + recency in the score: the newer version wins the tie
    res["retrieval + recency"] = hit.astype(float)
    return age, updated, res


def generative_agents_score(hours_ago, importance, relevance, decay=0.995):
    """Park et al. (2023): recency + importance + relevance, each scaled to [0, 1]."""
    return decay ** hours_ago + importance / 10 + relevance


def act_r_activation(times_ago, d=0.5):
    """ACT-R base-level activation: ln(sum t^-d). Used often and recently = easy to recall."""
    return np.log(np.sum(np.asarray(times_ago, float) ** -d))


def by_age(age, score, bins):
    idx = np.digitize(age, bins)
    return [float(score[idx == i].mean()) for i in range(1, len(bins))]


def main():
    age, updated, res = simulate()
    print(f"{TURNS} facts, {updated.mean():.0%} updated later")
    for k, v in res.items():
        print(f"  {k:20s} overall {v.mean():.1%}   updated facts {v[updated].mean():.1%}")
    bins = np.linspace(0, TURNS + 1, 11)
    print("\nRecall by age (turns since the current value was said):")
    for k, v in res.items():
        print(f"  {k:20s}", " ".join(f"{x:4.0%}" for x in by_age(age, v, bins)))
    print("\nGenerative Agents score, same relevance 0.8:")
    for h, imp in [(1, 2), (48, 2), (48, 9), (500, 9)]:
        print(f"  {h:4d} hours ago, importance {imp}: {generative_agents_score(h, imp, 0.8):.2f}")
    print("\nACT-R activation:")
    for name, t in [("used once, 1 hour ago", [1]), ("used once, 100 hours ago", [100]),
                    ("used 5 times, last 100 hours ago", [100, 150, 200, 300, 400])]:
        print(f"  {name:34s} {act_r_activation(t):+.2f}")

    fig, ax = plt.subplots()
    mids = (bins[:-1] + bins[1:]) / 2
    for (k, v), c in zip(res.items(), [RED, YELLOW, BLUE, GREEN]):
        ax.plot(mids, by_age(age, v, bins), "o-", color=c, lw=2.5, label=k)
    ax.set_xlabel("turns since the fact (or its latest update) was mentioned")
    ax.set_ylabel("answered with the current value")
    ax.legend()
    save(fig, "a07_memory.png")


if __name__ == "__main__":
    main()
