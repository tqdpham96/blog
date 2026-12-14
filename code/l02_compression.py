"""Prediction is compression: adaptive context models vs gzip, bz2 and xz on this blog's own text.

Post: Cross-Entropy, Arithmetic Coding and Bits per Byte
https://tqdpham96.github.io/blog/general/2025/02/12/prediction-is-compression.html

Corpus: the 20 Probability posts in ../posts (figures stripped). Run it from the code/ folder.
"""
import bz2
import gzip
import lzma
import math
import re
from collections import defaultdict
from pathlib import Path

from blogviz import BLUE, MUTED, RED, plt, save

posts = sorted(Path(__file__).resolve().parent.parent.glob("posts/*.md"))
texts = [p.read_text(encoding="utf-8") for p in posts]
texts = [t for t in texts if "[category]: <> (Probability)" in t]
corpus = "\n".join(re.sub(r"<figure[\s\S]*?</figure>", "", t) for t in texts).encode("utf-8")
print(f"corpus: {len(texts)} posts, {len(corpus):,} bytes")


def adaptive_bits(data, order):
    """Total code length (bits) of an online Witten-Bell context-mixing model of the given order.

    The model predicts each byte from the previous 'order' bytes, then learns from it.
    -log2 p(actual byte) is exactly what an arithmetic coder would spend on it.
    """
    counts = [defaultdict(lambda: defaultdict(int)) for _ in range(order + 1)]
    totals = [defaultdict(int) for _ in range(order + 1)]
    bits = 0.0
    for i, byte in enumerate(data):
        p = 1 / 256                                   # order -1: uniform over bytes
        for k in range(order + 1):                    # blend from short to long contexts
            if i < k:
                break
            ctx = data[i - k:i]
            n, table = totals[k][ctx], counts[k][ctx]
            if n:
                distinct = len(table)
                lam = n / (n + distinct)              # Witten-Bell: trust contexts seen often
                p = lam * table.get(byte, 0) / n + (1 - lam) * p
        bits -= math.log2(p)
        for k in range(order + 1):
            if i >= k:
                ctx = data[i - k:i]
                counts[k][ctx][byte] += 1
                totals[k][ctx] += 1
    return bits


results = {}
for name, fn in [("gzip", lambda d: gzip.compress(d, 9)), ("bz2", lambda d: bz2.compress(d, 9)),
                 ("xz", lambda d: lzma.compress(d, preset=9))]:
    results[name] = 8 * len(fn(corpus)) / len(corpus)
for k in range(0, 6):
    results[f"order {k}"] = adaptive_bits(corpus, k) / len(corpus)
for name, bpb in results.items():
    print(f"{name:>8}: {bpb:.3f} bits per byte  ({bpb / 8:.1%} of original size)")

# Cross-entropy = entropy + KL: the price of a wrong model, on a tiny example
p = [0.5, 0.25, 0.125, 0.125]
q = [0.25, 0.25, 0.25, 0.25]
H = -sum(pi * math.log2(pi) for pi in p)
CE = -sum(pi * math.log2(qi) for pi, qi in zip(p, q))
print(f"entropy {H:.3f} bits, cross-entropy with a uniform model {CE:.3f} bits, KL = {CE - H:.3f} bits")

fig, ax = plt.subplots()
names = list(results)
ax.barh(names, [results[n] for n in names], color=[MUTED] * 3 + [BLUE] * 5 + [RED])
ax.invert_yaxis()
ax.set_xlabel("bits per byte (lower is better)")
save(fig, "l02_bits_per_byte.png")
