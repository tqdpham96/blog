"""Graph Laplacians: heat spreading on a network, spectral clustering of Zachary's karate club,
and PageRank by power iteration.

Post: Graph Laplacians and Spectral Methods (How things spread on a network)
https://tqdpham96.github.io/blog/general/2026/09/16/how-things-spread-on-a-network.html

Needs networkx (for the karate club data set and a layout).
"""
import networkx as nx
import numpy as np
from scipy.linalg import expm

from blogviz import BLUE, GREEN, MUTED, RED, plt, save


def karate():
    G = nx.karate_club_graph()
    A = nx.to_numpy_array(G, weight=None)
    faction = np.array([G.nodes[i]["club"] == "Officer" for i in G.nodes]).astype(int)
    return G, A, faction


def laplacian(A, normalized=False):
    d = A.sum(1)
    L = np.diag(d) - A
    if normalized:
        Dm = np.diag(1 / np.sqrt(d))
        L = Dm @ L @ Dm
    return L


def fiedler(A):
    w, V = np.linalg.eigh(laplacian(A))
    return w, V[:, 1]


def spectral_split(A, normalized=True):
    """Sign of the second eigenvector of the (normalized) Laplacian."""
    w, V = np.linalg.eigh(laplacian(A, normalized))
    v = V[:, 1]
    if normalized:
        v = v / np.sqrt(A.sum(1))
    return (v > 0).astype(int), v, w


def heat(A, source, times):
    L = laplacian(A)
    u0 = np.zeros(len(A))
    u0[source] = 1.0
    return [expm(-t * L) @ u0 for t in times]


def pagerank(A_dir, alpha=0.85, iters=100):
    """A_dir[i, j] = 1 if page i links to page j. Returns ranks and the error after each iteration."""
    n = len(A_dir)
    out = A_dir.sum(1)
    M = np.where(out[:, None] > 0, A_dir / np.maximum(out[:, None], 1), 1 / n)  # dangling pages link everywhere
    r = np.ones(n) / n
    hist = []
    for _ in range(iters):
        r = alpha * r @ M + (1 - alpha) / n
        hist.append(r.copy())
    hist = np.array(hist)
    return r, np.abs(hist - r).sum(1)


TOY_WEB = {0: [1, 2], 1: [2], 2: [0], 3: [2], 4: [2, 3, 5], 5: [4, 6], 6: [2, 7], 7: [6]}


def toy_web():
    n = len(TOY_WEB)
    A = np.zeros((n, n))
    for i, js in TOY_WEB.items():
        A[i, js] = 1
    return A


def main():
    G, A, faction = karate()
    w, v = fiedler(A)
    print(f"karate club: {len(A)} members, {int(A.sum() / 2)} friendships")
    print("smallest Laplacian eigenvalues:", np.round(w[:4], 3), "(one zero = one connected piece)")
    for norm_ in [False, True]:
        lab, vv, _ = spectral_split(A, norm_)
        acc = max(np.mean(lab == faction), np.mean(lab != faction))
        print(f"{'normalized' if norm_ else 'plain'} Laplacian split: {acc * 34:.0f}/34 members on the side they "
              f"actually joined; group sizes {np.bincount(lab)}")
        wrong = np.nonzero((lab != faction) if np.mean(lab == faction) > 0.5 else (lab == faction))[0]
        print("   misplaced members:", wrong.tolist())
    cut = sum(A[i, j] for i in range(34) for j in range(34) if faction[i] == 0 and faction[j] == 1)
    print(f"friendships across the real split: {cut:.0f} of {A.sum() / 2:.0f}")
    hs = heat(A, 0, [0.1, 0.5, 2.0, 50.0])
    for t, u in zip([0.1, 0.5, 2.0, 50.0], hs):
        print(f"heat from member 0 at t={t:4}: kept {u[0]:.2f}, share reaching the other faction {u[faction == 1].sum():.2f}")
    r, err = pagerank(toy_web())
    print("toy web PageRank:", np.round(r, 3), " error after 10/20/40 steps:", [f"{err[k]:.1e}" for k in (9, 19, 39)])

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    pos = nx.spring_layout(G, seed=3)
    lab, vv, _ = spectral_split(A)
    nx.draw(G, pos, ax=ax[0], node_color=[BLUE if l_ else RED for l_ in lab], node_size=80, edge_color=MUTED)
    ax[1].plot(np.sort(vv), "o", color=GREEN)
    ax[1].axhline(0, color=MUTED)
    save(fig, "m08_graph_laplacian.png")


if __name__ == "__main__":
    main()
