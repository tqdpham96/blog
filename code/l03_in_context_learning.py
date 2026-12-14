"""In-context learning as inference: Bayes on linear regression, one step of gradient descent
(= one layer of linear attention), and a posterior over hidden "concepts".

Post: In-Context Learning as Implicit Bayesian Inference
https://tqdpham96.github.io/blog/general/2025/04/02/learning-without-weights.html
"""
import numpy as np

from blogviz import BLUE, GREEN, MUTED, RED, YELLOW, plt, save

rng = np.random.default_rng(0)
d, sigma, trials = 8, 0.5, 4000
ks = [0, 1, 2, 4, 8, 12, 16, 24, 32, 48, 64]

# Task prior: w ~ N(0, I). Each prompt shows k pairs (x_i, y_i = w.x_i + noise), then asks about x_q.
err = {"bayes": [], "gd1": [], "linattn": [], "nn": []}
for k in ks:
    e = {key: 0.0 for key in err}
    for _ in range(trials):
        w = rng.normal(size=d)
        X = rng.normal(size=(k, d))
        y = X @ w + sigma * rng.normal(size=k)
        xq = rng.normal(size=d)
        yq = xq @ w
        # Bayes-optimal: posterior mean = ridge regression with lambda = sigma^2
        w_post = np.linalg.solve(X.T @ X + sigma ** 2 * np.eye(d), X.T @ y) if k else np.zeros(d)
        # One step of gradient descent from w = 0 with step size 1 / (k + d)
        w_gd = (X.T @ y) / (k + d) if k else np.zeros(d)
        # The same thing written as linear attention: query x_q, keys x_i, values y_i
        attn = sum(y[i] * (X[i] @ xq) for i in range(k)) / (k + d) if k else 0.0
        # Nearest neighbour: copy the y of the most similar example
        nn = y[np.argmax(X @ xq / np.linalg.norm(X, axis=1))] if k else 0.0
        e["bayes"] += (xq @ w_post - yq) ** 2
        e["gd1"] += (xq @ w_gd - yq) ** 2
        e["linattn"] += (attn - yq) ** 2
        e["nn"] += (nn - yq) ** 2
    for key in err:
        err[key].append(e[key] / trials / d)       # normalise: 1.0 = knowing nothing
for i, k in enumerate(ks):
    print(f"k = {k:>2}: Bayes {err['bayes'][i]:.3f}, one GD step {err['gd1'][i]:.3f}, "
          f"linear attention {err['linattn'][i]:.3f}, nearest neighbour {err['nn'][i]:.3f}")
assert np.allclose(err["gd1"], err["linattn"])       # identical by construction

# A posterior over latent concepts: 4 hidden "tasks" generate tokens; which one is the prompt about?
concepts = np.array([[0.70, 0.10, 0.10, 0.10],
                     [0.10, 0.70, 0.10, 0.10],
                     [0.40, 0.40, 0.10, 0.10],
                     [0.25, 0.25, 0.25, 0.25]])
prompt_rng = np.random.default_rng(3)
true = 2
tokens = prompt_rng.choice(4, size=20, p=concepts[true])
post = np.full(4, 0.25)
history = [post.copy()]
for t in tokens:
    post = post * concepts[:, t]
    post /= post.sum()
    history.append(post.copy())
history = np.array(history)
print("tokens:", "".join("ABCD"[t] for t in tokens))
for n in [0, 1, 2, 5, 10, 20]:
    print(f"after {n:>2} tokens: posterior = {np.round(history[n], 3)}")

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for key, c, lab in [("bayes", BLUE, "Bayes / ridge"), ("gd1", RED, "1 GD step = linear attention"),
                    ("nn", MUTED, "nearest neighbour")]:
    axes[0].plot(ks, err[key], "o-", color=c, lw=2, label=lab)
axes[0].set_xlabel("examples in the prompt")
axes[0].set_ylabel("error (1 = no idea)")
axes[0].legend(fontsize=8)
for j, c in enumerate([BLUE, RED, GREEN, YELLOW]):
    axes[1].plot(history[:, j], color=c, lw=2.5, label=f"concept {j + 1}")
axes[1].set_xlabel("tokens seen")
axes[1].set_ylabel("posterior")
axes[1].legend(fontsize=8)
save(fig, "l03_in_context.png")
