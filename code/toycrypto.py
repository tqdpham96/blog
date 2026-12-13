"""Tiny, readable cryptography for the Cryptography posts.

Everything here uses toy-sized numbers so you can watch the maths happen.
Never use any of it to protect anything real.
"""
import random


def inv(a, p):
    """Modular inverse via Fermat's little theorem (p prime)."""
    return pow(a, p - 2, p)


class Curve:
    """Short Weierstrass curve y^2 = x^3 + a x + b over the prime field F_p."""

    INF = None  # the point at infinity (the group's identity)

    def __init__(self, a, b, p):
        self.a, self.b, self.p = a, b, p

    def on_curve(self, P):
        if P is None:
            return True
        x, y = P
        return (y * y - (x ** 3 + self.a * x + self.b)) % self.p == 0

    def neg(self, P):
        return None if P is None else (P[0], (-P[1]) % self.p)

    def add(self, P, Q):
        """Chord-and-tangent rule."""
        if P is None:
            return Q
        if Q is None:
            return P
        p = self.p
        if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
            return None
        if P == Q:
            lam = (3 * P[0] * P[0] + self.a) * inv(2 * P[1], p) % p
        else:
            lam = (Q[1] - P[1]) * inv(Q[0] - P[0], p) % p
        x3 = (lam * lam - P[0] - Q[0]) % p
        y3 = (lam * (P[0] - x3) - P[1]) % p
        return (x3, y3)

    def mul(self, k, P):
        """Double-and-add scalar multiplication k * P."""
        R, Q = None, P
        while k > 0:
            if k & 1:
                R = self.add(R, Q)
            Q = self.add(Q, Q)
            k >>= 1
        return R

    def points(self):
        p = self.p
        roots = {}
        for y in range(p):
            roots.setdefault(y * y % p, []).append(y)
        pts = []
        for x in range(p):
            for y in roots.get((x ** 3 + self.a * x + self.b) % p, []):
                pts.append((x, y))
        return pts

    def lift_x(self, x):
        """Both points with a given x-coordinate (empty list if none)."""
        rhs = (x ** 3 + self.a * x + self.b) % self.p
        return [(x, y) for y in range(self.p) if y * y % self.p == rhs]

    def order(self, P):
        k, Q = 1, P
        while Q is not None:
            Q = self.add(Q, P)
            k += 1
        return k


# A toy curve whose group has prime order 9,851: every point except infinity generates it.
TOY = Curve(1, 28, 10007)
TOY_N = 9851
TOY_G = next(P for P in TOY.points())


def baby_step_giant_step(curve, G, Q, n):
    """Solve k * G = Q in about sqrt(n) steps (time AND memory)."""
    m = int(n ** 0.5) + 1
    table, R = {}, None
    for j in range(m):              # baby steps: j * G
        table[R] = j
        R = curve.add(R, G)
    step = curve.neg(curve.mul(m, G))
    S = Q
    for i in range(m):              # giant steps: Q - i * m * G
        if S in table:
            return (i * m + table[S]) % n, i + m
        S = curve.add(S, step)
    return None, 2 * m


# ---------- Learning With Errors (a Regev-style toy, Kyber-sized modulus) ----------

def centered_binomial(eta, rng):
    return sum(rng.getrandbits(1) for _ in range(eta)) - sum(rng.getrandbits(1) for _ in range(eta))


class ToyLWE:
    """Encrypt single bits with LWE. q = 3329 is the modulus ML-KEM uses."""

    def __init__(self, n=64, m=128, q=3329, eta=2, seed=0, sigma=None):
        """Errors are centered-binomial(eta), or rounded Gaussian(sigma) if sigma is given."""
        self.n, self.m, self.q, self.eta = n, m, q, eta
        self.rng = random.Random(seed)
        r = self.rng
        err = (lambda: round(r.gauss(0, sigma))) if sigma else (lambda: centered_binomial(eta, r))
        self.s = [centered_binomial(eta, r) for _ in range(n)]
        self.A = [[r.randrange(q) for _ in range(n)] for _ in range(m)]
        self.e = [err() for _ in range(m)]
        self.b = [(sum(a * s for a, s in zip(row, self.s)) + e) % q for row, e in zip(self.A, self.e)]

    def encrypt(self, bit):
        r, q = self.rng, self.q
        pick = [r.getrandbits(1) for _ in range(self.m)]           # random subset of the samples
        u = [sum(self.A[i][j] for i in range(self.m) if pick[i]) % q for j in range(self.n)]
        v = (sum(self.b[i] for i in range(self.m) if pick[i]) + bit * (q // 2)) % q
        return u, v

    def noise(self, ct, bit):
        """The error left after removing the mask: must stay below q/4."""
        u, v = ct
        d = (v - sum(a * s for a, s in zip(u, self.s)) - bit * (self.q // 2)) % self.q
        return d - self.q if d > self.q // 2 else d

    def decrypt(self, ct):
        u, v = ct
        d = (v - sum(a * s for a, s in zip(u, self.s))) % self.q
        return int(self.q // 4 < d < 3 * self.q // 4)

    def add(self, c1, c2):
        """Homomorphic XOR: add ciphertexts, the plaintext bits add mod 2."""
        q = self.q
        return [(a + b) % q for a, b in zip(c1[0], c2[0])], (c1[1] + c2[1]) % q
