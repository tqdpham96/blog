"""A small finite element solver: piecewise-linear elements on triangles for the Poisson equation
-(u_xx + u_yy) = f with u = 0 on the boundary. Convergence on a square with a known answer, and a solve on
an L-shaped room.

Post: PDEs and the Finite Element Method (Cutting the world into triangles)
https://tqdpham96.github.io/blog/general/2026/02/18/cutting-the-world-into-triangles.html
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from blogviz import BLUE, GREEN, RED, plt, save


def square_mesh(n, L_shape=False):
    """Grid of (n+1)^2 nodes on [0,1]^2 cut into 2 n^2 triangles. With L_shape, drop the top-right quarter."""
    xs = np.linspace(0, 1, n + 1)
    X, Y = np.meshgrid(xs, xs)
    pts = np.c_[X.ravel(), Y.ravel()]
    idx = lambda i, j: j * (n + 1) + i
    tris = []
    for j in range(n):
        for i in range(n):
            if L_shape and i >= n // 2 and j >= n // 2:
                continue
            a, b, c, d = idx(i, j), idx(i + 1, j), idx(i, j + 1), idx(i + 1, j + 1)
            tris += [(a, b, d), (a, d, c)]
    tris = np.array(tris)
    used = np.unique(tris)
    remap = -np.ones(len(pts), int)
    remap[used] = np.arange(len(used))
    pts, tris = pts[used], remap[tris]
    # boundary = nodes on edges that belong to exactly one triangle
    edges = np.sort(np.r_[tris[:, [0, 1]], tris[:, [1, 2]], tris[:, [2, 0]]], axis=1)
    uniq, counts = np.unique(edges, axis=0, return_counts=True)
    boundary = np.unique(uniq[counts == 1])
    return pts, tris, boundary


def assemble(pts, tris, f):
    """Stiffness matrix K_ij = integral grad(phi_i) . grad(phi_j) and load b_i = integral f phi_i."""
    rows, cols, vals = [], [], []
    b = np.zeros(len(pts))
    for t in tris:
        P = pts[t]
        M = np.c_[np.ones(3), P]                   # rows (1, x, y)
        area = abs(np.linalg.det(M)) / 2
        G = np.linalg.inv(M)[1:]                    # gradients of the three hat functions (2 x 3)
        Ke = area * G.T @ G
        rows += list(np.repeat(t, 3))
        cols += list(np.tile(t, 3))
        vals += list(Ke.ravel())
        mid = (P[[0, 1, 2]] + P[[1, 2, 0]]) / 2     # edge-midpoint quadrature, exact for quadratics
        fm = f(mid[:, 0], mid[:, 1])
        b[t] += area / 3 * np.array([fm[0] + fm[2], fm[0] + fm[1], fm[1] + fm[2]]) / 2
    K = sp.csr_matrix((vals, (rows, cols)), shape=(len(pts), len(pts)))
    return K, b


def solve(pts, tris, boundary, f):
    K, b = assemble(pts, tris, f)
    free = np.setdiff1d(np.arange(len(pts)), boundary)
    u = np.zeros(len(pts))
    u[free] = spla.spsolve(K[free][:, free].tocsc(), b[free])
    return u, K


def errors(pts, tris, u, exact, grad_exact):
    """L2 and H1-seminorm errors, by 3-point quadrature on each triangle."""
    e0 = e1 = 0.0
    bary = np.array([[2 / 3, 1 / 6, 1 / 6], [1 / 6, 2 / 3, 1 / 6], [1 / 6, 1 / 6, 2 / 3]])
    for t in tris:
        P = pts[t]
        M = np.c_[np.ones(3), P]
        area = abs(np.linalg.det(M)) / 2
        G = np.linalg.inv(M)[1:]
        gu = G @ u[t]
        for w in bary:
            x, y = w @ P
            e0 += area / 3 * (w @ u[t] - exact(x, y)) ** 2
            e1 += area / 3 * np.sum((gu - grad_exact(x, y)) ** 2)
    return np.sqrt(e0), np.sqrt(e1)


EXACT = lambda x, y: np.sin(np.pi * x) * np.sin(np.pi * y)
GRAD = lambda x, y: np.pi * np.array([np.cos(np.pi * x) * np.sin(np.pi * y), np.sin(np.pi * x) * np.cos(np.pi * y)])
SOURCE = lambda x, y: 2 * np.pi ** 2 * np.sin(np.pi * x) * np.sin(np.pi * y)


def convergence(ns=(4, 8, 16, 32, 64)):
    rows = []
    for n in ns:
        pts, tris, bd = square_mesh(n)
        u, K = solve(pts, tris, bd, SOURCE)
        e0, e1 = errors(pts, tris, u, EXACT, GRAD)
        rows.append((1 / n, len(pts), K.nnz, e0, e1))
    return rows


def l_room(n=24):
    pts, tris, bd = square_mesh(n, L_shape=True)
    u, _ = solve(pts, tris, bd, lambda x, y: np.ones_like(x))
    return pts, tris, u


def main():
    rows = convergence()
    for h, nodes, nnz, e0, e1 in rows:
        print(f"h=1/{round(1 / h):3d}: {nodes:5d} nodes, {nnz:6d} nonzeros ({nnz / nodes:.1f} per row), "
              f"L2 error {e0:.2e}, gradient error {e1:.2e}")
    r = np.array(rows)
    print("observed orders: L2 %.2f, gradient %.2f" % tuple(np.median(np.diff(np.log(r[:, 3:]), axis=0).T /
                                                                      np.diff(np.log(r[:, 0])), axis=1)))
    pts, tris, u = l_room()
    print(f"L-shaped room: {len(pts)} nodes, {len(tris)} triangles, max u = {u.max():.4f}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].tripcolor(pts[:, 0], pts[:, 1], tris, u, shading="gouraud", cmap="viridis")
    ax[0].triplot(pts[:, 0], pts[:, 1], tris, color="w", lw=0.2)
    ax[0].set_aspect("equal")
    ax[1].loglog(r[:, 0], r[:, 3], "o-", color=BLUE, label="L2 error")
    ax[1].loglog(r[:, 0], r[:, 4], "o-", color=RED, label="gradient error")
    ax[1].set_xlabel("mesh size h")
    ax[1].legend()
    save(fig, "m06_fem.png")


if __name__ == "__main__":
    main()
