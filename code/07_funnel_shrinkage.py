"""Small schools are noisy: a funnel plot, shrinkage and the outside view.

Post: Hierarchical Models, Empirical Bayes and the Outside View
https://tqdpham96.github.io/blog/general/2025/05/08/the-best-small-school.html
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, Mulberry32, js_round, plt, randn, save

u = Mulberry32(7)
z = randn(u)

# 260 schools, ALL with the same true quality (mean 500, student sd 100).
schools = []
for _ in range(260):
    n = js_round(10 ** (1 + u() * 2.2))
    schools.append((n, 500 + 100 / np.sqrt(n) * z()))
schools = np.array(schools)
order = np.argsort(-schools[:, 1])
best, worst = schools[order[:12]], schools[order[-12:]]
print(f"median size, all schools: {np.median(schools[:, 0]):.0f}")
print(f"median size, 12 best:     {np.median(best[:, 0]):.0f}")
print(f"median size, 12 worst:    {np.median(worst[:, 0]):.0f}")


def shrink(xbar, n, mu, ratio):
    """Partial pooling: w = n / (n + sigma^2 / tau^2)."""
    w = n / (n + ratio)
    return w * xbar + (1 - w) * mu, w


for n in [20, 200, 2000]:
    _, w = shrink(0, n, 0, 50)
    print(f"school with {n:>4} students: weight on its own average = {w:.2f}")

# Outside view for the kitchen: base rate 12 weeks, gut 6 weeks, r = 0.3
print(f"kitchen estimate: {12 + 0.3 * (6 - 12):.1f} weeks")

fig, ax = plt.subplots()
ax.scatter(schools[:, 0], schools[:, 1], s=10, color=BLUE, alpha=0.4)
ax.scatter(best[:, 0], best[:, 1], s=22, color=GREEN, label="12 best schools")
ax.scatter(worst[:, 0], worst[:, 1], s=22, color=RED, label="12 worst schools")
n = np.logspace(1, 3.2, 200)
ax.plot(n, 500 + 200 / np.sqrt(n), color=MUTED, ls="--")
ax.plot(n, 500 - 200 / np.sqrt(n), color=MUTED, ls="--")
ax.set_xscale("log")
ax.set_ylim(420, 580)
ax.set_xlabel("number of students (log scale)")
ax.set_ylabel("school average score")
ax.legend()
save(fig, "07_funnel_plot.png")
