"""Tool calling by the numbers: valid JSON with and without constrained decoding, and how choosing
the right tool gets harder as the toolbox grows.

Post: Function Calling, Constrained Decoding and the Model Context Protocol (Teaching a model to press buttons)
https://tqdpham96.github.io/blog/general/2026/03/24/teaching-a-model-to-press-buttons.html

Tool choice is modelled as a noisy argmax (a Thurstone model): the right tool's match score is
N(margin, 1), every other tool's is N(0, 1), except that a fraction of tools are near-duplicates of the
right one, with mean margin - 0.5. With "tool search", a retriever first shortlists 5 tools (and can
miss the right one), and the model picks among those.
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, plt, save

MARGIN, CONFUSABLE, GAP = 4.0, 0.03, 0.5


def valid_json_rate(per_token_valid, length):
    return per_token_valid ** length


def choose_accuracy(n_tools, margin=MARGIN, confusable=CONFUSABLE, gap=GAP, reps=20000, seed=0):
    rng = np.random.default_rng(seed)
    right = rng.normal(margin, 1, reps)
    if n_tools == 1:
        return 1.0
    others = rng.normal(0, 1, (reps, n_tools - 1))
    near = rng.random((reps, n_tools - 1)) < confusable
    others += near * (margin - gap)
    return float(np.mean(right > others.max(1)))


def with_tool_search(n_tools, shortlist=5, recall_at_5=None, **kw):
    """Retriever recall falls slowly with the size of the catalogue (an assumption, roughly log-linear)."""
    if recall_at_5 is None:
        recall_at_5 = 1.0 if n_tools <= shortlist else max(0.0, 1.0 - 0.02 * np.log2(n_tools / shortlist))
    return recall_at_5 * choose_accuracy(min(n_tools, shortlist), **kw)


def definition_tokens(n_tools, per_tool=150):
    return n_tools * per_tool


def main():
    print("Chance that a 60-token tool call is valid JSON without constraints:")
    for p in [0.99, 0.995, 0.999]:
        print(f"  per-token validity {p}: {valid_json_rate(p, 60):.1%}   (with constrained decoding: 100%)")

    ns = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
    print("\nPicking the right tool (margin 4, 3% near-duplicates):")
    for n in ns:
        print(f"  {n:5d} tools: all in context {choose_accuracy(n):6.1%}  tool search {with_tool_search(n):6.1%}"
              f"  definitions {definition_tokens(n):>9,} tokens")

    fig, ax = plt.subplots()
    grid = np.unique(np.logspace(0, 3, 25).astype(int))
    ax.semilogx(grid, [choose_accuracy(n) for n in grid], color=RED, lw=2.5, label="all tools in context")
    ax.semilogx(grid, [with_tool_search(n) for n in grid], color=GREEN, lw=2.5, label="search, then choose among 5")
    ax.set_xlabel("number of tools available")
    ax.set_ylabel("right tool chosen")
    ax.legend()
    save(fig, "a04_tool_selection.png")


if __name__ == "__main__":
    main()
