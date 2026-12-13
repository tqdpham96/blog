"""Shared helpers for the charts and simulations in the Bayesian thinking series.

The random numbers come from a tiny generator (mulberry32 + Box-Muller) that
matches, step for step, the one used to draw the charts on the blog. So the
simulations in this folder reproduce the numbers quoted in the posts.
"""
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BLUE, RED, YELLOW, GREEN = "#1a73e8", "#ea4335", "#f9ab00", "#34a853"
MUTED, INK = "#7a746a", "#1f1d1a"
FIG_DIR = Path(__file__).parent / "figures"

_M = 0xFFFFFFFF


class Mulberry32:
    """32-bit generator, identical to the JavaScript version used on the blog."""

    def __init__(self, seed):
        self.state = seed & _M

    def __call__(self):
        self.state = (self.state + 0x6D2B79F5) & _M
        s = self.state
        t = ((s ^ (s >> 15)) * (1 | s)) & _M
        t = ((t + (((t ^ (t >> 7)) * (61 | t)) & _M)) & _M) ^ t
        return (t ^ (t >> 14)) / 4294967296


def randn(u):
    """Standard normal draws (Box-Muller) built on a uniform generator u()."""

    def draw():
        a = max(u(), 1e-12)
        b = u()
        return math.sqrt(-2 * math.log(a)) * math.cos(2 * math.pi * b)

    return draw


def gamma_sampler(u, z):
    """Marsaglia-Tsang gamma sampler (shape >= 1), using u() and z()."""

    def draw(k):
        d = k - 1 / 3
        c = 1 / math.sqrt(9 * d)
        while True:
            while True:
                x = z()
                v = 1 + c * x
                if v > 0:
                    break
            v = v ** 3
            uu = u()
            if uu < 1 - 0.0331 * x ** 4:
                return d * v
            if math.log(uu) < 0.5 * x * x + d * (1 - v + math.log(v)):
                return d * v

    return draw


def js_round(x):
    """JavaScript's Math.round (halves round up), unlike Python's round()."""
    return math.floor(x + 0.5)


def style():
    plt.rcParams.update({
        "figure.figsize": (8, 4.2), "figure.dpi": 110,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": MUTED, "axes.labelcolor": INK,
        "xtick.color": MUTED, "ytick.color": MUTED,
        "axes.grid": True, "grid.color": "#e5e0d6", "grid.linewidth": 0.6,
        "legend.frameon": False, "font.size": 10,
    })


def save(fig, name):
    FIG_DIR.mkdir(exist_ok=True)
    path = FIG_DIR / name
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print(f"saved {path.relative_to(Path(__file__).parent)}")


style()
