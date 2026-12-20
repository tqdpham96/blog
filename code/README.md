# Code for the blog

Code for five series: Probability (Bayesian thinking), Cryptography, LLMs, Agents and Math. Every chart, simulation and number in the posts that came from a calculation is reproduced here, one script per post. The simulations use the same random number generator and seeds as the charts on the blog, so the numbers you get match the ones quoted in the text.

## Run it

```bash
pip install -r requirements.txt
python 14_hmm_forward_backward.py     # prints the numbers, saves figures/14_*.png
for f in [0-9]*.py c[1-7]_*.py l[0-9]*.py a[0-9]*.py m[0-9]*.py; do python "$f"; done   # or run everything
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

### LLMs

Small simulations that show a mechanism, not imitations of real models. Everything runs on a laptop CPU in seconds (the sparse autoencoder takes about a minute).

| Post | Script | What it computes |
|---|---|---|
| [Scaling Laws](https://tqdpham96.github.io/blog/general/2025/01/22/scaling-laws.html) | `l01_scaling_laws.py` | Chinchilla-optimal model sizes, isoFLOP curves, the cheapest model once inference is counted |
| [Prediction Is Compression](https://tqdpham96.github.io/blog/general/2025/02/12/prediction-is-compression.html) | `l02_compression.py` | Adaptive context models vs gzip, bz2 and xz on this blog's own posts (run from the code folder) |
| [In-Context Learning](https://tqdpham96.github.io/blog/general/2025/04/02/learning-without-weights.html) | `l03_in_context_learning.py` | Bayes vs one gradient step (= linear attention) on in-context regression; a posterior over concepts |
| [Rotary Position Embeddings](https://tqdpham96.github.io/blog/general/2025/04/24/reading-a-whole-book.html) | `l04_rope.py` | Relative-position property, long-range decay, wavelengths vs training length, NTK scaling |
| [Mixture of Experts](https://tqdpham96.github.io/blog/general/2025/05/27/a-thousand-experts.html) | `l05_mixture_of_experts.py` | Routing collapse and two fixes: an auxiliary loss and bias-based balancing |
| [Linear Attention and SSMs](https://tqdpham96.github.io/blog/general/2025/07/08/do-you-need-to-remember-everything.html) | `l06_linear_attention_memory.py` | Associative recall in a fixed state (additive vs delta rule), KV-cache size |
| [RLHF and DPO](https://tqdpham96.github.io/blog/general/2025/08/19/teaching-a-model-manners.html) | `l07_rlhf_dpo.py` | Bradley-Terry reward model, the closed-form KL-regularised policy, DPO reaching the same answer |
| [Reward Hacking](https://tqdpham96.github.io/blog/general/2025/10/21/when-the-model-learns-to-cheat.html) | `l08_reward_hacking.py` | Best-of-n on a noisy proxy with light vs heavy-tailed errors |
| [GRPO and Reasoning Models](https://tqdpham96.github.io/blog/general/2025/12/03/teaching-a-model-to-think-longer.html) | `l09_grpo.py` | GRPO vs REINFORCE on a verifiable toy task, and pass@k before and after RL |
| [Test-Time Search](https://tqdpham96.github.io/blog/general/2026/01/14/grading-the-steps.html) | `l10_test_time_search.py` | Majority vote, best-of-N with an outcome verifier, beam search with a process verifier |
| [Masked Diffusion LMs](https://tqdpham96.github.io/blog/general/2026/02/25/writing-the-whole-paragraph-at-once.html) | `l11_masked_diffusion.py` | Parallel decoding errors with a perfect denoiser, and which tokens to unmask together |
| [Latent Reasoning](https://tqdpham96.github.io/blog/general/2026/04/22/thinking-without-words.html) | `l12_latent_reasoning.py` | One committed path vs several paths in superposition on random graphs |
| [Superposition and SAEs](https://tqdpham96.github.io/blog/general/2026/06/17/opening-the-black-box.html) | `l13_superposition_sae.py` | Near-orthogonal directions, a sparse autoencoder recovering planted features |
| [Semantic Entropy](https://tqdpham96.github.io/blog/general/2026/09/15/does-the-model-know.html) | `l14_semantic_entropy.py` | Naive vs semantic entropy for spotting errors, abstention thresholds, grading incentives |
| [Inference Economics](https://tqdpham96.github.io/blog/general/2026/12/09/why-answering-fast-is-hard.html) | `l15_speculative_decoding.py` | Memory-bound decoding, exact speculative sampling, quantisation error with outliers |

### Agents

Small simulations and closed-form calculations, each showing one mechanism. All run in seconds on a laptop CPU.

| Post | Script | What it computes |
|---|---|---|
| [Agents as POMDPs](https://tqdpham96.github.io/blog/general/2026/01/13/tools-in-a-loop.html) | `a01_compounding_reliability.py` | Clean-run probability p^n, half-lives, error detection and retries (formula vs simulation) |
| [Context Engineering](https://tqdpham96.github.io/blog/general/2026/02/03/the-context-window-is-a-budget.html) | `a02_context_budget.py` | Attention dilution in a softmax, the quadratic token bill, prompt caching, compaction, KV-cache size |
| [BM25, Dense Retrieval and RRF](https://tqdpham96.github.io/blog/general/2026/02/24/finding-the-right-page.html) | `a03_bm25_dense_rrf.py` | BM25 and an LSA retriever over this blog's posts, reciprocal rank fusion, recall@k (run from the code folder) |
| [Function Calling and MCP](https://tqdpham96.github.io/blog/general/2026/03/24/teaching-a-model-to-press-buttons.html) | `a04_tool_selection.py` | Valid-JSON odds without constrained decoding; tool choice as a noisy argmax, with and without tool search |
| [LangGraph vs DSPy](https://tqdpham96.github.io/blog/general/2026/04/21/graphs-and-signatures.html) | `a05_graphs_and_optimizers.py` | An agent graph as an absorbing Markov chain, recursion limits, the winner's curse of prompt search |
| [ReAct, CodeAct, Reflexion](https://tqdpham96.github.io/blog/general/2026/05/19/think-act-observe.html) | `a06_patterns.py` | Retries with tasks of different difficulty, reflection with informative feedback, ReAct vs CodeAct tokens |
| [MemGPT and Agent Memory](https://tqdpham96.github.io/blog/general/2026/06/23/an-os-for-memory.html) | `a07_memory.py` | Window vs summary vs retrieval memory on a simulated long conversation; Generative Agents score; ACT-R |
| [Multi-Agent Systems](https://tqdpham96.github.io/blog/general/2026/08/04/too-many-cooks.html) | `a08_multi_agent.py` | Condorcet with correlated agents, Amdahl's law with coordination cost, verified pipelines |
| [Prompts vs Fine-Tuning vs RL](https://tqdpham96.github.io/blog/general/2026/09/15/prompts-or-weights.html) | `a09_prompts_vs_weights.py` | Scalar reward vs reflective feedback on a rule-learning toy, fine-tuning break-even, LoRA sizes |
| [pass@k, pass^k and Benchmarks](https://tqdpham96.github.io/blog/general/2026/10/20/once-is-luck.html) | `a10_pass_at_k.py` | Closed forms and unbiased estimators for pass@k and pass^k, error bars, paired comparisons, design effect |
| [Prompt Injection](https://tqdpham96.github.io/blog/general/2026/11/17/the-lethal-trifecta.html) | `a11_prompt_injection.py` | Compounding exposure, correlated filter stacks, adaptive attackers |
| [Time Horizons](https://tqdpham96.github.io/blog/general/2026/12/15/how-long-can-it-work-alone.html) | `a12_time_horizons.py` | Logistic fit of success vs task length with bootstrap, constant hazard, doubling-time growth |

### Math

The numerical methods behind most of today's science, each implemented from scratch in a few dozen lines. m02 also needs scikit-image and scikit-learn (for their bundled photo and digits), m08 needs networkx (for the karate club data).

| Post | Script | What it computes |
|---|---|---|
| [Fourier Transform and the FFT](https://tqdpham96.github.io/blog/general/2025/01/15/every-signal-is-a-chord.html) | `m01_fourier.py` | Spectrum of a noisy chord, filtering by keeping the strongest frequencies, FFT vs textbook DFT timing |
| [SVD and PCA](https://tqdpham96.github.io/blog/general/2025/04/16/every-matrix-is-a-few-simple-ones.html) | `m02_svd_pca.py` | Rank-k photo compression, singular value decay, PCA of handwritten digits, low-rank ratings completion |
| [Gradient Descent](https://tqdpham96.github.io/blog/general/2025/06/18/rolling-downhill-carefully.html) | `m03_optimization.py` | GD, momentum, Nesterov, Adam and Newton on a narrow valley; SGD with constant vs decaying steps |
| [Numerical ODEs](https://tqdpham96.github.io/blog/general/2025/09/17/one-small-step-at-a-time.html) | `m04_odes.py` | Order of Euler, midpoint and RK4; planet orbits with Euler, RK4 and leapfrog; a stiff equation |
| [Monte Carlo Integration](https://tqdpham96.github.io/blog/general/2025/11/19/when-you-cant-calculate-it-sample-it.html) | `m05_monte_carlo.py` | Darts for pi, grid vs Monte Carlo vs Sobol by dimension, importance sampling for a rare event |
| [Finite Element Method](https://tqdpham96.github.io/blog/general/2026/02/18/cutting-the-world-into-triangles.html) | `m06_fem.py` | Linear triangle elements for the Poisson equation, convergence check, an L-shaped room |
| [Kalman Filter](https://tqdpham96.github.io/blog/general/2026/05/20/guessing-where-things-are.html) | `m07_kalman.py` | 2D tracking from noisy GPS, a 20 s outage, the error band, process-noise tuning |
| [Graph Laplacians](https://tqdpham96.github.io/blog/general/2026/09/16/how-things-spread-on-a-network.html) | `m08_graph_laplacian.py` | Heat on the karate club network, spectral split, PageRank by power iteration |

`toycrypto.py` holds the shared toy pieces: a small elliptic curve class, baby-step giant-step, and a toy LWE scheme.

`blogviz.py` holds the shared pieces: the mulberry32 random number generator, Box-Muller normals, a gamma sampler, and the plot style.
