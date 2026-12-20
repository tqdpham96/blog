"""SVD and PCA: compress a photo with a few rank-one pieces, find the main patterns in handwritten digits,
and fill in a ratings table from a low-rank guess.

Post: SVD and PCA (Every matrix is a few simple ones added up)
https://tqdpham96.github.io/blog/general/2025/04/16/every-matrix-is-a-few-simple-ones.html

Needs scikit-image (for its bundled public-domain 'camera' photo) and scikit-learn (for its bundled digits).
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save


def photo():
    from skimage import data
    return data.camera().astype(float) / 255


def rank_k(M, k):
    U, s, Vt = np.linalg.svd(M, full_matrices=False)
    return (U[:, :k] * s[:k]) @ Vt[:k]


def compression_table(img, ks=(1, 5, 20, 50, 100)):
    U, s, Vt = np.linalg.svd(img, full_matrices=False)
    m, n = img.shape
    total = np.sum(s ** 2)
    rows = []
    for k in ks:
        approx = (U[:, :k] * s[:k]) @ Vt[:k]
        rel = np.linalg.norm(img - approx) / np.linalg.norm(img)
        rows.append((k, k * (m + n + 1) / (m * n), rel, np.sum(s[:k] ** 2) / total))
    return s, rows


def digits_pca():
    from sklearn.datasets import load_digits
    d = load_digits()
    X = d.data - d.data.mean(0)
    U, s, Vt = np.linalg.svd(X, full_matrices=False)
    var = s ** 2 / np.sum(s ** 2)
    Z = X @ Vt[:2].T
    return d.target, Z, var, Vt


def ratings_completion(n_users=200, n_items=100, rank=3, observed=0.2, seed=0, iters=200):
    """Hidden ratings = users' tastes x items' traits (rank 3). See 20%, fill the rest by iterative SVD."""
    rng = np.random.default_rng(seed)
    R = rng.normal(size=(n_users, rank)) @ rng.normal(size=(rank, n_items))
    mask = rng.random(R.shape) < observed
    guess = np.where(mask, R, 0.0)
    for _ in range(iters):
        low = rank_k(guess, rank)
        guess = np.where(mask, R, low)
    err_missing = np.sqrt(np.mean((low - R)[~mask] ** 2)) / R.std()
    mean_fill = np.sqrt(np.mean((R[~mask] - R[mask].mean()) ** 2)) / R.std()
    return err_missing, mean_fill


def main():
    img = photo()
    s, rows = compression_table(img)
    print(f"photo {img.shape}, top singular values: {np.round(s[:5], 1)}")
    for k, store, rel, energy in rows:
        print(f"  rank {k:3d}: storage {store * 100:5.1f}% of original, relative error {rel * 100:4.1f}%, "
              f"energy kept {energy * 100:5.2f}%")
    y, Z, var, _ = digits_pca()
    print("digits: variance explained by first 2 / 10 / 20 components:",
          f"{var[:2].sum():.2f} / {var[:10].sum():.2f} / {var[:20].sum():.2f}")
    e, base = ratings_completion()
    print(f"ratings: seeing 20% of entries, error on unseen entries {e:.3f} (vs {base:.2f} guessing the average)")

    fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
    for a, k in zip(ax[:2], (5, 50)):
        a.imshow(rank_k(img, k), cmap="gray")
        a.set_title(f"rank {k}")
        a.axis("off")
    colors = plt.cm.tab10(y)
    ax[2].scatter(Z[:, 0], Z[:, 1], c=colors, s=4)
    ax[2].set_title("digits, first two components")
    save(fig, "m02_svd_pca.png")


if __name__ == "__main__":
    main()
