"""Kalman filter: track a moving object in 2D from noisy GPS fixes, through a 20-second outage,
and see what mis-tuning the process noise does.

Post: The Kalman Filter (Guessing where things are from noisy clues)
https://tqdpham96.github.io/blog/general/2026/05/20/guessing-where-things-are.html

State x = (px, py, vx, vy). Constant-velocity motion with random accelerations (std ACC m/s^2).
GPS measures position once a second with noise std GPS_SD metres.
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, plt, save

DT, T, ACC, GPS_SD = 1.0, 120, 0.3, 8.0
OUTAGE = (70, 90)


def model(dt=DT, acc=ACC):
    F = np.eye(4)
    F[0, 2] = F[1, 3] = dt
    G = np.array([[dt ** 2 / 2, 0], [0, dt ** 2 / 2], [dt, 0], [0, dt]])
    Q = G @ G.T * acc ** 2
    H = np.array([[1.0, 0, 0, 0], [0, 1.0, 0, 0]])
    return F, Q, H


def simulate(seed=0):
    rng = np.random.default_rng(seed)
    F, Q, H = model()
    x = np.array([0.0, 0.0, 6.0, 2.0])
    X, Z = [], []
    for t in range(T):
        x = F @ x + np.linalg.cholesky(Q + 1e-12 * np.eye(4)) @ rng.normal(size=4)
        X.append(x.copy())
        Z.append(H @ x + rng.normal(0, GPS_SD, 2))
    Z = np.array(Z)
    Z[OUTAGE[0]:OUTAGE[1]] = np.nan
    return np.array(X), Z


def kalman(Z, acc=ACC):
    F, Q, H = model(acc=acc)
    R = np.eye(2) * GPS_SD ** 2
    first = np.nonzero(~np.isnan(Z[:, 0]))[0][0]
    x = np.array([*Z[first], 0, 0])
    P = np.diag([GPS_SD ** 2, GPS_SD ** 2, 100.0, 100.0])
    xs, Ps = [], []
    for z in Z:
        x = F @ x                       # predict
        P = F @ P @ F.T + Q
        if not np.isnan(z[0]):          # update
            S = H @ P @ H.T + R
            K = P @ H.T @ np.linalg.inv(S)
            x = x + K @ (z - H @ x)
            P = (np.eye(4) - K @ H) @ P
        xs.append(x.copy())
        Ps.append(P.copy())
    return np.array(xs), np.array(Ps)


def rmse(a, b, mask=None):
    d = np.linalg.norm(a[:, :2] - b[:, :2], axis=1)
    if mask is not None:
        d = d[mask]
    return np.sqrt(np.mean(d ** 2))


def tuning(ratios=(0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100), seeds=40):
    out = []
    for r in ratios:
        errs = []
        for s in range(seeds):
            X, Z = simulate(100 + s)
            xs, _ = kalman(Z, acc=ACC * np.sqrt(r))
            ok = ~np.isnan(Z[:, 0])
            errs.append(rmse(xs[10:], X[10:], ok[10:]))
        out.append((r, np.mean(errs)))
    return out


def main():
    X, Z = simulate()
    xs, Ps = kalman(Z)
    ok = ~np.isnan(Z[:, 0])
    raw = np.sqrt(np.mean(np.sum((Z[ok] - X[ok, :2]) ** 2, 1)))
    print(f"GPS error (rms, 2D): {raw:.1f} m; Kalman error with GPS: {rmse(xs[10:], X[10:], ok[10:]):.1f} m")
    sd = np.sqrt(Ps[:, 0, 0] + Ps[:, 1, 1])
    o0, o1 = OUTAGE
    print(f"during outage: error grows to {np.linalg.norm(xs[o1 - 1, :2] - X[o1 - 1, :2]):.1f} m, "
          f"filter's own 1-sigma estimate {sd[o1 - 1]:.1f} m (was {sd[o0 - 1]:.1f} m before)")
    print(f"steady-state position sd (x): {np.sqrt(Ps[o0 - 1, 0, 0]):.2f} m vs GPS {GPS_SD} m; "
          f"steady Kalman gain on position: {Ps[o0 - 1, 0, 0] / GPS_SD ** 2:.2f}")
    err_x = xs[:, 0] - X[:, 0]
    inside = np.mean(np.abs(err_x[10:]) < 2 * np.sqrt(Ps[10:, 0, 0]))
    print(f"fraction of time the x error is inside the filter's 2-sigma band: {inside:.2f}")
    for r, e in tuning():
        print(f"  process noise x{r:6g}: rms error {e:.2f} m")

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(Z[:, 0], Z[:, 1], ".", color=MUTED, ms=3, label="GPS")
    ax[0].plot(X[:, 0], X[:, 1], color=BLUE, label="true")
    ax[0].plot(xs[:, 0], xs[:, 1], color=RED, label="Kalman")
    ax[0].legend()
    ax[1].plot(err_x, color=RED)
    ax[1].fill_between(range(T), -2 * np.sqrt(Ps[:, 0, 0]), 2 * np.sqrt(Ps[:, 0, 0]), color=RED, alpha=0.15)
    ax[1].axvspan(*OUTAGE, color=MUTED, alpha=0.2)
    ax[1].set_xlabel("time (s)")
    save(fig, "m07_kalman.png")


if __name__ == "__main__":
    main()
