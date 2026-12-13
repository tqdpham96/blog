"""Schnorr's zero-knowledge proof: completeness, soundness, the simulator, Fiat-Shamir.

Post: Zero-Knowledge Proofs, Fiat-Shamir and the Schwartz-Zippel Lemma
https://tqdpham96.github.io/blog/general/2025/08/12/zero-knowledge.html
"""
import hashlib
import random

import numpy as np

from blogviz import BLUE, RED, YELLOW, plt, save

# A group of prime order q inside Z_p^*, with p = 2q + 1 (both prime)
q, p, g = 1019, 2039, 4
rng = random.Random(42)
x = rng.randrange(1, q)            # the prover's secret
y = pow(g, x, p)                   # public key


def prove(challenge_fn):
    r = rng.randrange(q)
    t = pow(g, r, p)               # commit
    c = challenge_fn(t)            # challenge
    s = (r + c * x) % q            # respond
    return t, c, s


def verify(t, c, s):
    return pow(g, s, p) == t * pow(y, c, p) % p


# Completeness: honest proofs always verify
real = [prove(lambda t: rng.randrange(q)) for _ in range(20000)]
print("all honest proofs verify:", all(verify(*tr) for tr in real))

# Special soundness: two answers to the same commitment reveal the secret
r = rng.randrange(q)
t = pow(g, r, p)
c1, c2 = 5, 17
s1, s2 = (r + c1 * x) % q, (r + c2 * x) % q
extracted = (s1 - s2) * pow(c1 - c2, -1, q) % q
print(f"extractor recovers x = {extracted} (true {x})")


# Zero knowledge: a simulator makes valid transcripts WITHOUT the secret
def simulate():
    c, s = rng.randrange(q), rng.randrange(q)
    t = pow(g, s, p) * pow(y, -c, p) % p     # choose the answer first, then solve for the commitment
    return t, c, s


fake = [simulate() for _ in range(20000)]
print("simulated transcripts verify:", all(verify(*tr) for tr in fake))


# Fiat-Shamir: replace the verifier with a hash -> a signature
def H(t, msg):
    return int.from_bytes(hashlib.sha256(f"{t}|{msg}".encode()).digest(), "big") % q


msg = "pay Alice 10"
t, c, s = prove(lambda t: H(t, msg))
print("Fiat-Shamir signature verifies:", verify(t, c, s) and c == H(t, msg))

# Schwartz-Zippel: two different degree-d polynomials agree at a random point w.p. <= d / |F|
F, d, trials, agree = 1019, 10, 20000, 0
for _ in range(trials):
    f1 = [rng.randrange(F) for _ in range(d + 1)]
    f2 = f1[:]
    f2[rng.randrange(d + 1)] = (f2[0] + rng.randrange(1, F)) % F
    if f1 == f2:
        continue
    z = rng.randrange(F)
    ev = lambda co: sum(cf * pow(z, i, F) for i, cf in enumerate(co)) % F  # noqa: E731
    agree += ev(f1) == ev(f2)
print(f"Schwartz-Zippel: agreement rate {agree / trials:.4f} <= bound {d / F:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
axes[0].hist([tr[0] for tr in real], bins=40, color=BLUE, alpha=0.55, label="real transcripts")
axes[0].hist([tr[0] for tr in fake], bins=40, color=YELLOW, alpha=0.55, label="simulated (no secret)")
axes[0].set_xlabel("commitment t")
axes[0].set_title("you cannot tell them apart", fontsize=10)
axes[0].legend(fontsize=8)
k = np.arange(1, 41)
axes[1].plot(k, 0.5 ** k, color=RED, lw=2.5, label="yes/no challenge: (1/2)^k")
axes[1].plot(k, (1 / q) ** k, color=BLUE, lw=2.5, label=f"Schnorr challenge: (1/{q})^k")
axes[1].set_yscale("log")
axes[1].set_ylim(1e-40, 1)
axes[1].set_xlabel("rounds")
axes[1].set_ylabel("chance a cheater survives")
axes[1].legend(fontsize=8)
save(fig, "c4_zero_knowledge.png")
