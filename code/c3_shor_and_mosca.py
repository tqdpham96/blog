"""Shor's algorithm (simulated on a laptop) and Mosca's inequality.

Post: Shor's Algorithm, Mosca's Inequality and the Post-Quantum Migration
https://tqdpham96.github.io/blog/general/2025/06/10/harvest-now-decrypt-later.html
"""
from fractions import Fraction
from math import gcd

import numpy as np

from blogviz import BLUE, RED, plt, save

N, a = 221, 2                      # 221 = 13 * 17

# 1. The classical shadow of Shor: f(x) = a^x mod N is periodic
f = [pow(a, x, N) for x in range(80)]
r = next(x for x in range(1, 200) if pow(a, x, N) == 1)
p, q = gcd(pow(a, r // 2) - 1, N), gcd(pow(a, r // 2) + 1, N)
print(f"period of {a}^x mod {N} is r = {r}; gcd(a^(r/2) -+ 1, N) gives {p} x {q}")

# 2. What the quantum computer measures: peaks of the Fourier transform at multiples of Q/r
Q = 2 ** 16                        # Fourier register size; Shor needs Q >= N^2 = 48,841
x = np.arange(Q)
values = np.array([pow(a, int(k), N) for k in x])
measured_value = values[0]         # suppose the second register collapsed to a^0 = 1
amps = (values == measured_value).astype(complex)
probs = np.abs(np.fft.fft(amps)) ** 2
probs /= probs.sum()
print(f"peaks sit near multiples of Q/r = {Q / r:.1f}")

# Simulate measuring the quantum computer a few times, then use continued fractions
rng = np.random.default_rng(221)
period_guess = 1
for shot in range(1, 11):
    y = int(rng.choice(Q, p=probs))
    frac = Fraction(y, Q).limit_denominator(N)
    period_guess = np.lcm(period_guess, frac.denominator)
    print(f"  shot {shot}: measured y = {y:>4}, y/Q ~ {str(frac):>6}, period guess so far = {period_guess}")
    if pow(a, int(period_guess), N) == 1:
        print(f"  -> {a}^{period_guess} = 1 mod {N}: period found after {shot} measurements")
        break


# 3. Mosca's inequality: if x + y > z, data encrypted today is exposed
def exposed(shelf_life, migration, years_to_crqc):
    return shelf_life + migration > years_to_crqc


for z in [10, 15, 20]:
    print(f"shelf life 10y + migration 7y vs quantum in {z}y -> exposed: {exposed(10, 7, z)}")

# Published estimates of physical qubits to factor RSA-2048 (same physical assumptions)
history = [(2012, 1e9, "Fowler et al."), (2019, 2e7, "Gidney & Ekera"), (2025, 1e6, "Gidney")]

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
axes[0].plot(range(80), f, "o-", color=BLUE, ms=3, lw=1)
axes[0].set_title(f"{a}^x mod {N} repeats every {r} steps", fontsize=10)
axes[0].set_xlabel("x")
axes[1].plot(x, probs, color=RED, lw=1.2)
axes[1].set_title("after the Fourier transform: sharp peaks", fontsize=10)
axes[1].set_xlabel("measured value y")
save(fig, "c3_shor_period.png")

fig, ax = plt.subplots(figsize=(6, 3.6))
years, qubits, _ = zip(*history)
ax.plot(years, qubits, "o-", color=RED, lw=2.5)
for yr, qb, who in history:
    ax.annotate(who, (yr, qb), textcoords="offset points", xytext=(6, 6), fontsize=9)
ax.set_yscale("log")
ax.set_ylabel("physical qubits to break RSA-2048")
save(fig, "c3_qubit_estimates.png")
