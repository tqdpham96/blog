"""When randomness fails: ECDSA nonce reuse, shared RSA primes, birthday collisions.

Post: Nonce Reuse, Shared Primes and Failures of Randomness
https://tqdpham96.github.io/blog/general/2025/09/23/bad-randomness.html
"""
import hashlib
import math
import random
from math import gcd

import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save
from toycrypto import TOY, TOY_G, TOY_N

n = TOY_N
rng = random.Random(3)


def h(msg):
    return int.from_bytes(hashlib.sha256(msg.encode()).digest(), "big") % n


def sign(msg, d, k):
    r = TOY.mul(k, TOY_G)[0] % n
    s = pow(k, -1, n) * (h(msg) + r * d) % n
    return r, s


# 1. Two signatures with the same nonce k leak the private key
d = rng.randrange(1, n)
k = rng.randrange(1, n)
m1, m2 = "transfer 100 to Bob", "transfer 250 to Carol"
r1, s1 = sign(m1, d, k)
r2, s2 = sign(m2, d, k)
assert r1 == r2
k_rec = (h(m1) - h(m2)) * pow(s1 - s2, -1, n) % n
d_rec = (s1 * k_rec - h(m1)) * pow(r1, -1, n) % n
print(f"same r in both signatures -> recovered k = {k_rec} (true {k}), private key d = {d_rec} (true {d})")


# 2. Shared primes: low-entropy key generation and a GCD sweep
def primes_between(lo, hi):
    sieve = np.ones(hi, bool)
    sieve[:2] = False
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return [int(v) for v in np.nonzero(sieve)[0] if v >= lo]


all_primes = primes_between(50_000, 200_000)


def make_keys(count, pool_size, seed):
    r = random.Random(seed)
    pool = r.sample(all_primes, pool_size)    # a weak generator only ever reaches this many primes
    keys = []
    while len(keys) < count:
        a, b = r.sample(pool, 2)
        keys.append(a * b)
    return keys


def gcd_sweep(keys):
    broken = set()
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            g = gcd(keys[i], keys[j])
            if 1 < g < keys[i]:
                broken.update([i, j])
    return len(broken)


for pool in [200, 2000, len(all_primes)]:
    keys = make_keys(300, pool, seed=pool)
    print(f"300 keys from a pool of {pool:>6} primes: {gcd_sweep(keys)} keys factored by GCD")


# 3. Birthday bound for random nonces of b bits after m signatures
def p_collision(m, bits):
    return 1 - math.exp(-m * (m - 1) / (2 * 2.0 ** bits))


for bits in [32, 64, 128]:
    print(f"{bits}-bit nonces: 50% collision chance after about {math.sqrt(2 * math.log(2) * 2 ** bits):.3g} signatures")

m = np.logspace(0, 12, 400)
fig, ax = plt.subplots()
for bits, c in [(24, RED), (32, YELLOW), (40, GREEN), (48, BLUE)]:
    ax.plot(m, [p_collision(v, bits) for v in m], color=c, lw=2.5, label=f"{bits}-bit nonces")
ax.set_xscale("log")
ax.set_xlabel("number of signatures")
ax.set_ylabel("chance some nonce repeats")
ax.legend()
save(fig, "c5_birthday_nonces.png")
