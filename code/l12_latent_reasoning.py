"""Thinking in tokens vs thinking in a continuous state, on a graph-search toy.

Post: Latent Reasoning, Continuous Chain-of-Thought and the Bottleneck of Words
https://tqdpham96.github.io/blog/general/2026/04/22/thinking-without-words.html

A written chain of thought commits to one node per step. A continuous "thought" can keep
several candidate nodes alive at once (a superposition), like a breadth-first search.
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save

rng = np.random.default_rng(0)
layers, width, noise, graphs = 7, 8, 1.0, 3000


def make_graph():
    edges = [[rng.choice(width, size=rng.integers(1, 4), replace=False) for _ in range(width)]
             for _ in range(layers - 1)]
    goal = rng.integers(width)
    good = [np.zeros(width, bool) for _ in range(layers)]       # can this node still reach the goal?
    good[-1][goal] = True
    for l in range(layers - 2, -1, -1):
        good[l] = np.array([good[l + 1][edges[l][v]].any() for v in range(width)])
    return edges, good


def search(edges, good, keep):
    """Keep at most 'keep' candidate nodes per step, ranked by a noisy sense of promise."""
    frontier = np.array([0])
    for l in range(layers - 1):
        kids = np.unique(np.concatenate([edges[l][v] for v in frontier]))
        score = good[l + 1][kids] + noise * rng.normal(size=kids.size)
        if keep == 1:      # written chain of thought: sample one next step and commit to it
            p = np.exp(2 * score)
            frontier = rng.choice(kids, size=1, p=p / p.sum())
        else:
            frontier = kids[np.argsort(-score)[:keep]]
    return good[-1][frontier].any()


solvable, res = 0, {k: 0 for k in [1, 2, 3, 4, width]}
for _ in range(graphs):
    edges, good = make_graph()
    if not good[0][0]:
        continue
    solvable += 1
    for k in res:
        res[k] += search(edges, good, k)
for k in res:
    label = "one written path" if k == 1 else ("full superposition (BFS)" if k == width else f"{k} paths in superposition")
    print(f"{label:>26}: solves {res[k] / solvable:.1%} of {solvable} solvable graphs")

# Information per step: one sampled token vs one hidden state
vocab, d, bits = 128_000, 4096, 16
print(f"one token carries at most log2({vocab:,}) = {np.log2(vocab):.1f} bits; "
      f"a {d}-dim hidden state in {bits}-bit floats has {d * bits:,} bits of room")

fig, ax = plt.subplots()
ks = list(res)
ax.bar([str(k) if k < width else "all" for k in ks], [res[k] / solvable for k in ks],
       color=[RED, YELLOW, YELLOW, GREEN, BLUE])
ax.set_xlabel("candidate paths kept alive per step")
ax.set_ylabel("graphs solved")
save(fig, "l12_latent_search.png")
