"""Numerical ODEs: accuracy order of Euler / midpoint / RK4, energy drift on a planet's orbit, and stiffness.

Post: Numerical ODEs (Simulating the future one small step at a time)
https://tqdpham96.github.io/blog/general/2025/09/17/one-small-step-at-a-time.html
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save


def euler(f, y, t, h):
    return y + h * f(t, y)


def midpoint(f, y, t, h):
    return y + h * f(t + h / 2, y + h / 2 * f(t, y))


def rk4(f, y, t, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def solve(step, f, y0, T, h):
    n = int(round(T / h))
    y, t = np.array(y0, float), 0.0
    for _ in range(n):
        y = step(f, y, t, h)
        t += h
    return y


def order_study(hs=(0.2, 0.1, 0.05, 0.025, 0.0125, 0.00625)):
    """y' = y cos t, y(0)=1, exact y = exp(sin t); error at T=4."""
    f = lambda t, y: y * np.cos(t)
    exact = np.exp(np.sin(4.0))
    res = {}
    for name, st in [("Euler", euler), ("midpoint", midpoint), ("RK4", rk4)]:
        res[name] = [abs(solve(st, f, [1.0], 4.0, h)[0] - exact) for h in hs]
    return np.array(hs), res


# Kepler problem, units with GM = 1; circular orbit radius 1 has period 2 pi
def accel(q):
    return -q / np.linalg.norm(q) ** 3


def energy(q, p):
    return 0.5 * p @ p - 1 / np.linalg.norm(q)


def orbit(method, h=0.05, orbits=50, ecc=0.5):
    q = np.array([1 - ecc, 0.0])
    p = np.array([0.0, np.sqrt((1 + ecc) / (1 - ecc))])  # semi-major axis 1, period 2 pi
    n = int(orbits * 2 * np.pi / h)
    E0 = energy(q, p)
    Q, E = [q.copy()], [0.0]
    f = lambda t, y: np.concatenate([y[2:], accel(y[:2])])
    for _ in range(n):
        if method == "euler":
            q, p = q + h * p, p + h * accel(q)
        elif method == "rk4":
            y = rk4(f, np.concatenate([q, p]), 0, h)
            q, p = y[:2], y[2:]
        elif method == "leapfrog":  # velocity Verlet: kick-drift-kick
            p = p + h / 2 * accel(q)
            q = q + h * p
            p = p + h / 2 * accel(q)
        Q.append(q.copy())
        E.append(energy(q, p) - E0)
    return np.array(Q), np.array(E), E0


def stiff(h, method):
    """y' = -1000 (y - cos t): y snaps to cos t almost instantly. Returns max |y - cos t| for t in [0.1, 2]."""
    lam = 1000.0
    y, t, err = 0.0, 0.0, 0.0
    for _ in range(int(2 / h)):
        if method == "explicit":
            y = y + h * (-lam * (y - np.cos(t)))
        else:  # implicit (backward) Euler, solved exactly because the equation is linear
            y = (y + h * lam * np.cos(t + h)) / (1 + h * lam)
        t += h
        if t > 0.1:
            err = max(err, abs(y - np.cos(t)))
        if not np.isfinite(y) or abs(y) > 1e12:
            return np.inf
    return err


def main():
    hs, res = order_study()
    for name, errs in res.items():
        slopes = np.diff(np.log(errs)) / np.diff(np.log(hs))
        print(f"{name:9s} errors {['%.1e' % e for e in errs]}  observed order ~ {np.median(slopes):.2f}")
    for meth in ["euler", "rk4", "leapfrog"]:
        Q, E, E0 = orbit(meth)
        print(f"{meth:9s}: after 50 orbits, energy error {E[-1] / abs(E0) * 100:+8.3f}%, max |error| "
              f"{np.max(np.abs(E)) / abs(E0) * 100:7.3f}%, final radius {np.linalg.norm(Q[-1]):.3f}")
    for meth in ["rk4", "leapfrog"]:
        Q, E, E0 = orbit(meth, h=0.1, orbits=1000)
        print(f"{meth:9s}: h=0.1, 1000 orbits: final energy error {E[-1] / abs(E0) * 100:+.1f}%, "
              f"worst {np.max(np.abs(E)) / abs(E0) * 100:.1f}%")
    for h in [0.0005, 0.0019, 0.0021, 0.01, 0.1]:
        print(f"stiff, h={h}: explicit Euler error {stiff(h, 'explicit'):.2e}, implicit Euler {stiff(h, 'implicit'):.2e}")

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    for name, col in zip(res, [BLUE, RED, GREEN]):
        ax[0].loglog(hs, res[name], "o-", color=col, label=name)
    ax[0].set_xlabel("step size h")
    ax[0].legend()
    for meth, col in [("euler", RED), ("leapfrog", GREEN)]:
        Q, _, _ = orbit(meth, orbits=10)
        ax[1].plot(Q[:, 0], Q[:, 1], color=col, lw=0.8, label=meth)
    ax[1].set_aspect("equal")
    ax[1].legend()
    save(fig, "m04_odes.png")


if __name__ == "__main__":
    main()
