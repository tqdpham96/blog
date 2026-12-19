"""BM25, a small dense retriever (LSA) and reciprocal rank fusion, tested on this blog's own posts.

Post: BM25, Dense Retrieval, Reciprocal Rank Fusion and Agentic RAG (Finding the right page)
https://tqdpham96.github.io/blog/general/2026/02/24/finding-the-right-page.html

Run from the code folder: it reads ../posts/*.md. Each post's casual subtitle (the part in brackets
at the end of the title, e.g. "Hot and cold are the same thing") is used as a query, and the job is to
find that post among all the others. Only the post bodies are indexed, never the titles.
"""
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

STOP = set("""a an and are as at be but by can do does for from has have how i if in into is it its just
me my not of on or so that the their them then there these they this to was we what when which who why
will with you your our out up about than more most also one two very much""".split())
SERIES = {"Probability", "Cryptography", "LLMs", "Psychology"}   # posts written before this one


def tokens(text):
    return [w for w in re.findall(r"[a-z][a-z0-9]+", text.lower()) if w not in STOP and len(w) > 2]


def load_posts(folder=Path(__file__).parent.parent / "posts"):
    docs = []
    for f in sorted(folder.glob("*.md")):
        s = f.read_text(encoding="utf-8")
        cat = re.search(r"\[category\]: <> \((.*?)\)", s)
        title = re.search(r"\[title\]: <> \((.*)\)\s*$", s, re.M)
        if not cat or cat.group(1) not in SERIES or not title:
            continue
        casual = re.search(r"\(([^()]*)\)\s*$", title.group(1))
        body = re.sub(r"<figure.*?</figure>", " ", s, flags=re.S)
        body = re.sub(r"^\[.*?\]: <>.*$", " ", body, flags=re.M)
        body = re.sub(r"\*\*References\*\*.*", " ", body, flags=re.S)   # no titles hiding in references
        docs.append({"name": f.stem, "query": casual.group(1) if casual else title.group(1), "tokens": tokens(body)})
    return docs


class BM25:
    def __init__(self, docs, k1=1.2, b=0.75):
        self.k1, self.b = k1, b
        self.tf = [Counter(d) for d in docs]
        self.len = np.array([len(d) for d in docs], float)
        self.avg = self.len.mean()
        n = len(docs)
        df = Counter(w for d in self.tf for w in d)
        self.idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}

    def scores(self, q):
        s = np.zeros(len(self.tf))
        for w in set(q):
            if w not in self.idf:
                continue
            f = np.array([t.get(w, 0) for t in self.tf], float)
            s += self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len / self.avg))
        return s


class LSA:
    """Dense vectors from a truncated SVD of the TF-IDF matrix (latent semantic analysis, 1990)."""

    def __init__(self, docs, dim=40):
        vocab = sorted({w for d in docs for w in d})
        self.ix = {w: i for i, w in enumerate(vocab)}
        X = np.zeros((len(docs), len(vocab)))
        for i, d in enumerate(docs):
            for w, c in Counter(d).items():
                X[i, self.ix[w]] = 1 + math.log(c)
        self.idf = np.log(len(docs) / (X > 0).sum(0))
        X *= self.idf
        U, S, Vt = np.linalg.svd(X, full_matrices=False)
        self.V = Vt[:dim].T
        D = X @ self.V
        self.D = D / np.linalg.norm(D, axis=1, keepdims=True)

    def scores(self, q):
        v = np.zeros(len(self.ix))
        for w, c in Counter(q).items():
            if w in self.ix:
                v[self.ix[w]] = (1 + math.log(c)) * self.idf[self.ix[w]]
        e = v @ self.V
        return self.D @ (e / (np.linalg.norm(e) + 1e-12))


def ranks(scores):
    order = np.argsort(-scores, kind="stable")
    r = np.empty(len(scores), int)
    r[order] = np.arange(1, len(scores) + 1)
    return r


def rrf(*score_lists, k=60):
    return sum(1 / (k + ranks(s)) for s in score_lists)


def evaluate(docs, ks=(1, 3, 5, 10)):
    bm, lsa = BM25([d["tokens"] for d in docs]), LSA([d["tokens"] for d in docs])
    res = {"BM25": [], "dense (LSA)": [], "RRF of both": []}
    for i, d in enumerate(docs):
        q = tokens(d["query"])
        sb, sd = bm.scores(q), lsa.scores(q)
        for name, s in [("BM25", sb), ("dense (LSA)", sd), ("RRF of both", rrf(sb, sd))]:
            res[name].append(ranks(s)[i])
    table = {name: {k: float(np.mean(np.array(r) <= k)) for k in ks} for name, r in res.items()}
    mrr = {name: float(np.mean(1 / np.array(r))) for name, r in res.items()}
    return table, mrr, res


def saturation(tf, k1=1.2, b=0.75, rel_len=1.0):
    return tf * (k1 + 1) / (tf + k1 * (1 - b + b * rel_len))


def main():
    docs = load_posts()
    print(f"{len(docs)} posts indexed")
    table, mrr, res = evaluate(docs)
    for name in table:
        cells = "  ".join(f"recall@{k}={v:.0%}" for k, v in table[name].items())
        print(f"  {name:12s} {cells}  MRR={mrr[name]:.2f}")
    print("\nWhere the two retrievers disagree (rank of the right post):")
    for i, d in enumerate(docs):
        a, b = res["BM25"][i], res["dense (LSA)"][i]
        if (a == 1) != (b == 1):
            print(f"  {d['query'][:48]:48s} BM25 {a:3d}  LSA {b:3d}  RRF {res['RRF of both'][i]:3d}")
    print("\nBM25 term-frequency saturation (k1=1.2, b=0.75):")
    for tf in [1, 2, 5, 10, 50]:
        print(f"  tf={tf:3d}: average-length doc {saturation(tf):.2f}, doc 3x longer {saturation(tf, rel_len=3):.2f}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    tf = np.linspace(0, 20, 200)
    ax[0].plot(tf, saturation(tf), color=BLUE, lw=2.5, label="BM25, average length")
    ax[0].plot(tf, saturation(tf, rel_len=3), color=GREEN, lw=2.5, label="BM25, 3x longer doc")
    ax[0].plot(tf, tf / 4, color=MUTED, ls="--", label="raw count (scaled)")
    ax[0].set_xlabel("times the word appears")
    ax[0].set_ylabel("contribution to score")
    ax[0].legend()
    ks = list(table["BM25"])
    for name, c in [("BM25", BLUE), ("dense (LSA)", RED), ("RRF of both", GREEN)]:
        ax[1].plot(ks, [table[name][k] for k in ks], "o-", color=c, lw=2.5, label=name)
    ax[1].set_xlabel("k")
    ax[1].set_ylabel("recall@k")
    ax[1].legend()
    save(fig, "a03_bm25_dense_rrf.png")


if __name__ == "__main__":
    main()
