"""Does the model know that it doesn't know? Naive entropy vs semantic entropy as error detectors,
plus why binary grading rewards guessing.

Post: Calibration, Semantic Entropy and Hallucination
https://tqdpham96.github.io/blog/general/2026/09/15/does-the-model-know.html
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

rng = np.random.default_rng(0)
n_q, n_samples, n_wrong = 3000, 10, 4


def entropy(counts):
    p = counts[counts > 0] / counts.sum()
    return float(-(p * np.log(p)).sum())


naive, semantic, error = [], [], []
for _ in range(n_q):
    c = rng.beta(1.2, 1.0)                           # how much the model really knows this answer
    meanings = np.concatenate([[c], (1 - c) * rng.dirichlet(np.ones(n_wrong))])
    styles = rng.integers(1, 7)                      # how many ways it tends to phrase things (1-6)
    m = rng.choice(n_wrong + 1, size=n_samples, p=meanings)        # meaning 0 = correct
    s = rng.integers(styles, size=n_samples)                        # surface wording
    strings = m * 10 + s
    _, string_counts = np.unique(strings, return_counts=True)
    meaning_counts = np.bincount(m, minlength=n_wrong + 1)
    naive.append(entropy(string_counts))
    semantic.append(entropy(meaning_counts))
    error.append(meaning_counts.argmax() != 0)       # the answer we would give = most common meaning
naive, semantic, error = map(np.array, (naive, semantic, error))


def auroc(score, label):
    """Probability that a random error gets a higher score than a random correct answer."""
    order = np.argsort(score)
    ranks = np.empty(len(score))
    ranks[order] = np.arange(1, len(score) + 1)
    pos = label.sum()
    return (ranks[label].sum() - pos * (pos + 1) / 2) / (pos * (len(label) - pos))


print(f"error rate if it always answers: {error.mean():.1%}")
print(f"AUROC for spotting errors: naive (string) entropy {auroc(naive, error):.3f}, "
      f"semantic entropy {auroc(semantic, error):.3f}  (0.5 = useless, 1 = perfect)")

# Abstain when semantic entropy is high: pick the threshold on half the data, test on the other half
cal, test = np.arange(n_q) < n_q // 2, np.arange(n_q) >= n_q // 2
for target in [0.90, 0.95]:
    best = None
    for th in np.unique(semantic[cal]):
        keep = cal & (semantic <= th)
        if keep.sum() and 1 - error[keep].mean() >= target:
            best = th
    keep = test & (semantic <= best)
    print(f"target {target:.0%} accuracy: answer when semantic entropy <= {best:.2f} -> "
          f"answers {keep.sum() / test.sum():.0%} of test questions, accuracy {1 - error[keep].mean():.1%}")

# Grading: +1 right, -penalty wrong, 0 for "I don't know". Answer only if confidence p beats the break-even.
for t in [0.0, 0.5, 0.75, 0.9]:
    penalty = t / (1 - t)
    print(f"wrong answers cost {penalty:4.1f} points: answering pays off only when confidence > {t:.0%}")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for score, c, lab in [(naive, RED, "naive entropy"), (semantic, GREEN, "semantic entropy")]:
    th = np.unique(score)[::-1]
    tpr = [(score[error] >= x).mean() for x in th]
    fpr = [(score[~error] >= x).mean() for x in th]
    axes[0].plot([0] + fpr, [0] + tpr, color=c, lw=2.5, label=f"{lab} (AUROC {auroc(score, error):.2f})")
axes[0].plot([0, 1], [0, 1], color=MUTED, ls="--")
axes[0].set_xlabel("false alarms")
axes[0].set_ylabel("errors caught")
axes[0].legend(fontsize=8)
p = np.linspace(0, 1, 100)
for t, c in [(0.0, RED), (0.75, BLUE)]:
    pen = t / (1 - t)
    axes[1].plot(p, np.maximum(p - (1 - p) * pen, 0), color=c, lw=2.5, label=f"penalty {pen:.0f} per wrong answer")
axes[1].set_xlabel("model's confidence")
axes[1].set_ylabel("expected score of best action")
axes[1].legend(fontsize=8)
save(fig, "l14_semantic_entropy.png")
