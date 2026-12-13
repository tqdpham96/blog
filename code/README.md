# Code for the blog

Code for two series: Probability (Bayesian thinking) and Cryptography. Every chart, simulation and number in the posts that came from a calculation is reproduced here, one script per post. The simulations use the same random number generator and seeds as the charts on the blog, so the numbers you get match the ones quoted in the text.

## Run it

```bash
pip install -r requirements.txt
python 14_hmm_forward_backward.py     # prints the numbers, saves figures/14_*.png
for f in [0-9]*.py c[1-7]_*.py; do python "$f"; done   # or run everything
```

## What's here

### Probability

| Post | Script | What it computes |
|---|---|---|
| [Base-Rate Neglect](https://tqdpham96.github.io/blog/general/2024/10/17/the-test-said-positive.html) | `01_base_rate.py` | Posterior after one, two, three positive tests; the taxi problem; PPV against prevalence |
| [Log-Odds and Weight of Evidence](https://tqdpham96.github.io/blog/general/2024/12/21/evidence-adds-up.html) | `03_log_odds.py` | Decibans, adding up weak clues, the logistic curve |
| [Conservation of Expected Evidence](https://tqdpham96.github.io/blog/general/2025/01/09/you-cant-expect-to-be-convinced.html) | `04_martingale_polya.py` | Belief paths as a Pólya urn; the martingale average |
| [Conjugate Priors, Beta-Binomial](https://tqdpham96.github.io/blog/general/2025/03/30/five-stars-from-three-people.html) | `06_beta_binomial.py` | Beta updates, Laplace's rule, ranking by the 10th percentile |
| [Hierarchical Models](https://tqdpham96.github.io/blog/general/2025/05/08/the-best-small-school.html) | `07_funnel_shrinkage.py` | Funnel plot of 260 identical schools, shrinkage weights, outside view |
| [Bayes Factors and Occam's Razor](https://tqdpham96.github.io/blog/general/2025/06/14/why-simple-explanations-win.html) | `08_bayes_factor.py` | Marginal likelihoods, Bayes factors, the BIC approximation |
| [Bayesian Networks and Explaining Away](https://tqdpham96.github.io/blog/general/2025/07/24/two-reasons-your-friend-is-late.html) | `09_explaining_away_berkson.py` | Enumerating a tiny network; Berkson's paradox |
| [Double-Counted Evidence](https://tqdpham96.github.io/blog/general/2025/10/06/ten-people-told-me.html) | `11_effective_sources.py` | Effective number of correlated sources |
| [Kalman Filter](https://tqdpham96.github.io/blog/general/2025/11/12/whose-number-do-you-trust.html) | `12_kalman_filter.py` | Precision-weighted fusion; filtering 70 days of noisy weights |
| [Markov Chains](https://tqdpham96.github.io/blog/general/2025/12/19/where-you-end-up.html) | `13_markov_chain.py` | Stationary distribution, second eigenvalue, convergence |
| [Hidden Markov Models](https://tqdpham96.github.io/blog/general/2026/01/27/reading-a-mood-you-cant-see.html) | `14_hmm_forward_backward.py` | Forward filtering, forward-backward smoothing, Viterbi |
| [MCMC and Metropolis-Hastings](https://tqdpham96.github.io/blog/general/2026/03/04/walking-in-the-fog.html) | `15_metropolis.py` | Random-walk Metropolis on a two-peaked target |
| [Inverse Problems](https://tqdpham96.github.io/blog/general/2026/04/09/working-backwards.html) | `16_inverse_problem.py` | Deconvolution: naive inverse vs Tikhonov (ridge) prior |
| [Decision Theory and Value of Information](https://tqdpham96.github.io/blog/general/2026/05/21/probably-right-is-not-the-goal.html) | `17_decisions_value_of_information.py` | Thresholds, the newsvendor quantile, VOI |
| [Bandits and Thompson Sampling](https://tqdpham96.github.io/blog/general/2026/07/02/new-place-or-the-usual.html) | `18_bandits_thompson.py` | Greedy vs epsilon-greedy vs Thompson, 300 simulated runs |
| [Proper Scoring Rules](https://tqdpham96.github.io/blog/general/2026/08/26/keep-score-on-yourself.html) | `19_scoring_rules.py` | Brier and log scores, properness, Murphy decomposition |
| [Rational Polarization](https://tqdpham96.github.io/blog/general/2026/11/18/same-news-opposite-conclusions.html) | `20_rational_polarization.py` | Two Bayesians diverging on the same source |

Posts 2, 5 and 10 only have hand-drawn diagrams (no calculations behind them), so they have no script.

### Cryptography

These are **toy** implementations with tiny parameters, written to make the math visible. Never use them to protect anything real.

| Post | Script | What it computes |
|---|---|---|
| [Elliptic Curves and the Discrete Log](https://tqdpham96.github.io/blog/general/2025/01/14/elliptic-curves.html) | `c1_elliptic_curves.py` | Chord-and-tangent addition, a curve over F97, ECDH, baby-step giant-step, key-size equivalences |
| [Learning With Errors](https://tqdpham96.github.io/blog/general/2025/03/18/learning-with-errors.html) | `c2_learning_with_errors.py` | Regev-style encryption with q = 3329, failure rate against noise, good vs bad lattice bases |
| [Shor's Algorithm and Mosca's Inequality](https://tqdpham96.github.io/blog/general/2025/06/10/harvest-now-decrypt-later.html) | `c3_shor_and_mosca.py` | Classical simulation of period finding for N = 221, Mosca's x + y > z, qubit-estimate history |
| [Zero-Knowledge Proofs](https://tqdpham96.github.io/blog/general/2025/08/12/zero-knowledge.html) | `c4_zero_knowledge.py` | Schnorr protocol, extractor, simulator, Fiat-Shamir, Schwartz-Zippel test |
| [Failures of Randomness](https://tqdpham96.github.io/blog/general/2025/09/23/bad-randomness.html) | `c5_bad_randomness.py` | ECDSA nonce reuse, shared-prime GCD sweep, birthday bound for nonces |
| [Dual_EC and Exceptional Access](https://tqdpham96.github.io/blog/general/2025/11/28/crypto-wars.html) | `c6_dual_ec_backdoor.py` | A simplified Dual_EC generator with a trapdoor, illustrative key-escrow risk |
| [Computing on Encrypted Data](https://tqdpham96.github.io/blog/general/2026/02/17/computing-on-secrets.html) | `c7_computing_on_secrets.py` | Paillier, additive secret sharing, LWE noise growth |

`toycrypto.py` holds the shared toy pieces: a small elliptic curve class, baby-step giant-step, and a toy LWE scheme.

`blogviz.py` holds the shared pieces: the mulberry32 random number generator, Box-Muller normals, a gamma sampler, and the plot style.
