"""Computing on data you cannot see: Paillier, secret sharing, and LWE noise growth.

Post: Homomorphic Encryption, Secure Multiparty Computation and Private Analytics
https://tqdpham96.github.io/blog/general/2026/02/17/computing-on-secrets.html
"""
import random
from math import gcd

from blogviz import BLUE, RED, plt, save
from toycrypto import ToyLWE

rng = random.Random(11)

# 1. Paillier: multiply ciphertexts -> add plaintexts
p, q = 10007, 10009
N, N2 = p * q, (p * q) ** 2
lam = (p - 1) * (q - 1) // gcd(p - 1, q - 1)
gen = N + 1
mu = pow((pow(gen, lam, N2) - 1) // N, -1, N)


def enc(m):
    r = rng.randrange(1, N)
    return pow(gen, m, N2) * pow(r, N, N2) % N2


def dec(c):
    return (pow(c, lam, N2) - 1) // N * mu % N


exposures = {"branch A": 1200, "branch B": 3400, "branch C": 560}
cts = [enc(v) for v in exposures.values()]
total_ct = 1
for c in cts:
    total_ct = total_ct * c % N2               # the server never sees a single number
print(f"Paillier: decrypted total = {dec(total_ct)} (true {sum(exposures.values())})")
print(f"scaling under encryption: 3 * 1200 -> {dec(pow(cts[0], 3, N2))}")

# 2. Additive secret sharing: three banks learn their combined exposure, nothing else
M = 2 ** 61 - 1
banks = {"Bank 1": 52_000_000, "Bank 2": 17_500_000, "Bank 3": 88_250_000}
shares = {}
for name, v in banks.items():
    s1, s2 = rng.randrange(M), rng.randrange(M)
    shares[name] = [s1, s2, (v - s1 - s2) % M]  # each bank keeps one share, sends one to each other bank
partial = [sum(shares[b][i] for b in banks) % M for i in range(3)]
print("each party's partial sum looks random:", partial)
print(f"MPC total exposure = {sum(partial) % M:,} (true {sum(banks.values()):,})")

# 3. LWE noise grows with every homomorphic operation
lwe = ToyLWE(seed=3, sigma=3)
acc, bits, noise = None, 0, []
for k in range(1, 201):
    b = rng.getrandbits(1)
    ct = lwe.encrypt(b)
    acc = ct if acc is None else lwe.add(acc, ct)
    bits ^= b
    noise.append((k, abs(lwe.noise(acc, bits))))
first_bad = next((k for k, nz in noise if nz > lwe.q // 4), None)
print(f"noise after 1 ciphertext: {noise[0][1]}, after 10 additions: {noise[9][1]}, after 50: {noise[49][1]} (limit {lwe.q // 4})")
print(f"the running sum first becomes undecryptable after {first_bad} additions")
print("decrypts correctly after 200 additions?", lwe.decrypt(acc) == bits)

fig, ax = plt.subplots()
ks, nz = zip(*noise)
ax.plot(ks, nz, color=BLUE, lw=1.8, label="noise in the running encrypted sum")
ax.axhline(lwe.q // 4, color=RED, ls="--", label="decryption limit q/4")
ax.set_xlabel("number of homomorphic additions")
ax.set_ylabel("size of the noise")
ax.legend()
save(fig, "c7_noise_growth.png")
