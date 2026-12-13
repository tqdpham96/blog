"""A two-state hidden Markov model: filtering, smoothing and Viterbi.

Post: Hidden Markov Models and the Forward Algorithm
https://tqdpham96.github.io/blog/general/2026/01/27/reading-a-mood-you-cant-see.html
"""
import numpy as np

from blogviz import BLUE, GREEN, RED, YELLOW, plt, save

A = np.array([[0.85, 0.15],      # Good -> Good, Stressed
              [0.25, 0.75]])     # Stressed -> Good, Stressed
B = np.array([[0.8, 0.2],        # P(normal, short | Good)
              [0.3, 0.7]])       # P(normal, short | Stressed)
pi0 = np.array([0.625, 0.375])   # long-run average of the mood chain
obs = [0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0]   # 1 = short reply


def forward(obs):
    alpha = []
    a = pi0 * B[:, obs[0]]
    alpha.append(a / a.sum())
    for o in obs[1:]:
        predicted = alpha[-1] @ A           # predict: push through transitions
        a = predicted * B[:, o]             # update: Bayes' rule
        alpha.append(a / a.sum())
    return np.array(alpha)


def backward(obs):
    beta = [np.ones(2)]
    for o in reversed(obs[1:]):
        b = A @ (B[:, o] * beta[0])
        beta.insert(0, b / b.sum())
    return np.array(beta)


def viterbi(obs):
    logd = np.log(pi0 * B[:, obs[0]])
    back = []
    for o in obs[1:]:
        scores = logd[:, None] + np.log(A)
        back.append(scores.argmax(axis=0))
        logd = scores.max(axis=0) + np.log(B[:, o])
    path = [int(logd.argmax())]
    for ptr in reversed(back):
        path.insert(0, int(ptr[path[0]]))
    return path


filt = forward(obs)[:, 1]
post = forward(obs) * backward(obs)
smooth = post[:, 1] / post.sum(axis=1)
print("day  message  filtered  smoothed")
for d, (o, f, s) in enumerate(zip(obs, filt, smooth), 1):
    print(f"{d:>3}  {'short ' if o else 'normal'}   {f:6.0%}    {s:6.0%}")
print("most likely mood path:", "".join("S" if s else "G" for s in viterbi(obs)))

days = np.arange(1, len(obs) + 1)
fig, ax = plt.subplots()
ax.plot(days, filt, "o-", color=BLUE, lw=2.5, label="filtered (what you knew that day)")
ax.plot(days, smooth, "--", color=YELLOW, lw=2.5, label="smoothed (with hindsight)")
ax.scatter(days, np.full(len(obs), -0.08), marker="s", s=60,
           color=[RED if o else GREEN for o in obs], clip_on=False)
ax.set_ylim(-0.12, 1)
ax.set_xticks(days)
ax.set_xlabel("day (squares: red = short reply, green = normal)")
ax.set_ylabel("chance she is stressed")
ax.legend(loc="upper right")
save(fig, "14_hmm_filter_smooth.png")
