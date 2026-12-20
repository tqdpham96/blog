"""Fourier transforms in practice: find the notes in a noisy chord, filter it, and count the FFT's savings.

Post: Fourier Transform and the FFT (Every signal is a chord)
https://tqdpham96.github.io/blog/general/2025/01/15/every-signal-is-a-chord.html

A 1-second signal sampled at 1000 Hz is the sum of three sine waves (50, 120 and 200 Hz) plus noise.
The FFT finds the three frequencies; keeping only the strongest coefficients removes most of the noise.
"""
import time

import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

FS, T = 1000, 1.0
FREQS, AMPS = [50, 120, 200], [1.0, 0.6, 0.35]
NOISE = 0.8


def make_signal(seed=0):
    rng = np.random.default_rng(seed)
    t = np.arange(0, T, 1 / FS)
    clean = sum(a * np.sin(2 * np.pi * f * t) for f, a in zip(FREQS, AMPS))
    return t, clean, clean + rng.normal(0, NOISE, t.size)


def spectrum(x):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(x.size, 1 / FS)
    return f, 2 * np.abs(X) / x.size


def denoise(x, keep=3):
    """Keep only the `keep` largest frequency components (and zero frequency), invert."""
    X = np.fft.rfft(x)
    idx = np.argsort(np.abs(X))[::-1][:keep]
    Y = np.zeros_like(X)
    Y[idx] = X[idx]
    return np.fft.irfft(Y, n=x.size)


def naive_dft(x):
    n = x.size
    k = np.arange(n)
    W = np.exp(-2j * np.pi * np.outer(k, k) / n)
    return W @ x


def snr_db(clean, est):
    return 10 * np.log10(np.sum(clean ** 2) / np.sum((clean - est) ** 2))


def timing(sizes=(256, 512, 1024, 2048)):
    rng = np.random.default_rng(1)
    rows = []
    for n in sizes:
        x = rng.normal(size=n)
        t0 = time.perf_counter(); naive_dft(x); t1 = time.perf_counter()
        for _ in range(100):
            np.fft.fft(x)
        t2 = time.perf_counter()
        rows.append((n, t1 - t0, (t2 - t1) / 100))
    return rows


def main():
    t, clean, noisy = make_signal()
    f, A = spectrum(noisy)
    top = np.argsort(A)[::-1][:3]
    print("Strongest frequencies found:", sorted(int(f[i]) for i in top), "Hz, amplitudes",
          [round(float(A[i]), 2) for i in sorted(top, key=lambda i: f[i])])
    rec = denoise(noisy)
    print(f"SNR noisy {snr_db(clean, noisy):.1f} dB -> filtered {snr_db(clean, rec):.1f} dB")
    print("FFT agrees with the O(n^2) DFT:", np.allclose(np.fft.fft(noisy[:512]), naive_dft(noisy[:512])))
    for n, tn, tf in timing():
        print(f"  n={n:5d}: naive DFT {tn * 1e3:8.2f} ms, FFT {tf * 1e6:7.1f} us, ratio {tn / tf:8.0f}x")
    for n in [1e3, 1e6, 1e9]:
        print(f"  operations for n={n:.0e}: n^2 = {n * n:.1e}, n log2 n = {n * np.log2(n):.1e}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    m = t < 0.1
    ax[0].plot(t[m], noisy[m], color=MUTED, lw=1, label="noisy")
    ax[0].plot(t[m], clean[m], color=BLUE, lw=2, label="true")
    ax[0].plot(t[m], rec[m], color=RED, lw=2, ls="--", label="filtered")
    ax[0].set_xlabel("time (s)")
    ax[0].legend()
    ax[1].plot(f, A, color=GREEN)
    ax[1].set_xlabel("frequency (Hz)")
    ax[1].set_ylabel("amplitude")
    save(fig, "m01_fourier.png")


if __name__ == "__main__":
    main()
