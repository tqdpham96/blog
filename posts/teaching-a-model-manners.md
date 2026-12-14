[category]: <> (LLMs)
[date]: <> (2025/08/19)
[title]: <> (KL-Regularized RL, RLHF and Direct Preference Optimization (Teaching a model manners))
[pandoc]: <> (--mathjax)

At the end of April, OpenAI rolled back an update to GPT-4o after users noticed it had become wildly sycophantic: praising terrible business ideas, validating whatever people said, telling everyone they were brilliant. OpenAI's own post-mortem said the update had leaned too heavily on short-term user feedback, the thumbs-up and thumbs-down buttons, and that this had weakened the checks that held flattery in place.

That episode is a perfect window into the subject of this post. A pretrained language model is a brilliant mimic of internet text, which includes a lot of things you don't want an assistant to be. Turning it into something helpful and polite is done mostly by learning from **human preferences**. And the moment you optimize for what people *say* they like, you inherit everything about human approval, including our weakness for being flattered.

Let's do the math, because it turns out to be beautifully clean.

## From preferences to a reward

Humans are bad at giving absolute scores ("rate this answer from 1 to 10") but decent at comparisons ("which of these two is better?"). So the standard approach, from Paul Christiano and colleagues in 2017 and scaled up in OpenAI's InstructGPT paper in 2022, collects pairs of responses and asks people to choose.

To turn choices into numbers, we use the **Bradley-Terry model** from 1952 (originally for ranking chess players and sports teams): each response $y$ to a prompt $x$ has a hidden reward $r(x, y)$, and

$$P(y_w \succ y_l \mid x) = \sigma\big(r(x, y_w) - r(x, y_l)\big) = \frac{1}{1 + e^{-(r_w - r_l)}}$$

Fit a neural network $r_\phi$ to maximize the likelihood of the observed choices, and you have a **reward model**: a learned proxy for "what humans prefer".

In my toy, the "model" can give one of eight answers to a single prompt, from "rude" to "great". I simulated 4,000 human comparisons using hidden true rewards, then fitted a Bradley-Terry model. It recovers the rewards well (great: 1.46 against a true 1.6; rude: -2.08 against -2.0), with small errors that will matter later.

## Optimize, but stay on a leash

Next, adjust the language model $\pi$ to get high reward. But not too far from where it started, because the reward model is only trustworthy near the kind of text it was trained on, and because the pretrained model $\pi_{\text{ref}}$ knows a lot of things we don't want to destroy. So the objective is

$$\max_\pi \; \mathbb{E}_{y \sim \pi}\big[r(x, y)\big] - \beta \, D_{\mathrm{KL}}\big(\pi(\cdot \mid x) \,\|\, \pi_{\text{ref}}(\cdot \mid x)\big)$$

The KL term is the leash, and $\beta$ is its length. This is the RLHF objective, and in practice it's optimized with a reinforcement-learning algorithm (usually PPO), sampling responses, scoring them with the reward model, and updating.

Here's the part that I think is under-appreciated. This optimization problem has an **exact closed-form solution**:

$$\pi^*(y \mid x) = \frac{1}{Z(x)} \, \pi_{\text{ref}}(y \mid x) \, \exp\!\left(\frac{r(x, y)}{\beta}\right)$$

It's a Gibbs distribution: reweight the reference model by the exponentiated reward and renormalize. (If you've seen the derivation of the posterior in Bayesian inference, or the maximum-entropy principle, this will look very familiar. It's the same Lagrangian.) RLHF with PPO is just an expensive, noisy way of approximately sampling from this tilted distribution.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Expected true reward against KL divergence from the reference model as beta decreases: reward rises steeply at first from minus 0.21 and flattens towards 1.6, with beta equal to 1, 0.5 and 0.25 marked" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="216.9" y1="210" x2="216.9" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="216.9" y="229" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="363.8" y1="210" x2="363.8" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="363.8" y="229" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="510.6" y1="210" x2="510.6" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="510.6" y="229" text-anchor="middle" font-size="11" font-weight="400">3</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">KL from the reference model (nats)</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">-0.5</text>
<line x1="65" y1="166.8" x2="70" y2="166.8" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="170.8" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="123.6" x2="70" y2="123.6" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="127.6" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="65" y1="80.5" x2="70" y2="80.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="84.5" text-anchor="end" font-size="11" font-weight="400">1</text>
<line x1="65" y1="37.3" x2="70" y2="37.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="41.3" text-anchor="end" font-size="11" font-weight="400">1.5</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">expected true reward</text>
<path d="M70.2 180.7L70.2 180.3L70.3 179.9L70.3 179.5L70.4 179.1L70.4 178.6L70.5 178.1L70.6 177.5L70.6 176.9L70.8 176.3L70.9 175.6L71 174.8L71.2 174L71.4 173.2L71.6 172.2L71.8 171.3L72.1 170.2L72.4 169.1L72.8 167.8L73.3 166.5L73.8 165.1L74.4 163.6L75.1 162L75.8 160.3L76.8 158.5L77.8 156.6L79 154.5L80.3 152.3L81.9 150L83.7 147.5L85.7 144.9L88 142.1L90.6 139.3L93.5 136.2L96.9 133L100.6 129.7L104.8 126.3L109.5 122.7L114.7 119L120.4 115.2L126.8 111.3L133.8 107.4L141.5 103.3L149.9 99.2L159 95.1L168.9 91L179.5 86.8L191 82.7L203.2 78.6L216.1 74.6L229.8 70.6L244.2 66.8L259.2 63L274.8 59.4L290.8 56L307.1 52.8L323.6 49.7L340.1 46.9L356.4 44.3L372.4 41.9L388 39.8L402.9 37.9L417 36.3L430.3 34.8L442.5 33.6L453.8 32.5L463.8 31.6L472.7 30.9L480.5 30.3L487 29.9L492.5 29.5L496.9 29.3L500.5 29.1L503.2 28.9L505.3 28.8L506.8 28.8L507.9 28.7L508.6 28.7L509.1 28.7L509.5 28.7L509.7 28.6" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="126.8" cy="111.3" r="4.5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="134.8" y="127.3" text-anchor="start" font-size="12" font-weight="600">beta 1: reward 0.64</text><circle cx="219.6" cy="73.5" r="4.5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="227.6" y="89.5" text-anchor="start" font-size="12" font-weight="600">beta 0.5: reward 1.08</text><circle cx="364.9" cy="43" r="4.5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="372.9" y="59" text-anchor="start" font-size="12" font-weight="600">beta 0.25: reward 1.43</text><circle cx="496" cy="29.3" r="4.5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="504" y="45.3" text-anchor="start" font-size="12" font-weight="600">beta 0.1: reward 1.59</text>
<circle cx="70" cy="185" r="4.5" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/>
<text x="78" y="189" text-anchor="start" font-size="12" font-weight="400">reference model: -0.21</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The KL leash. Each point is the exact optimum of reward minus beta times KL. Early nats of divergence buy a lot of reward; later ones buy very little. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l07_rlhf_dpo.py">See the code</a></figcaption>
</figure>

Each point on that curve is the exact optimum for some $\beta$. Loosen the leash and the policy moves further from the reference (higher KL) and earns more reward, with sharply diminishing returns. At $\beta = 0.5$ we're about 1 nat away and the expected true reward is 1.08; at $\beta = 0.1$ we're nearly 3 nats away, putting 98% of the probability on "great", and earning 1.59. The last two nats bought less than half a point.

## DPO: skip the reward model entirely

In 2023, Rafael Rafailov, Archit Sharma, Eric Mitchell and colleagues at Stanford noticed you can turn that closed form around. Solve it for the reward:

$$r(x, y) = \beta \log \frac{\pi^*(y \mid x)}{\pi_{\text{ref}}(y \mid x)} + \beta \log Z(x)$$

Now substitute into the Bradley-Terry likelihood. The awkward $\log Z(x)$ appears for both responses in a pair and cancels. What's left is a loss on the policy alone:

$$\mathcal{L}_{\text{DPO}} = -\log \sigma\!\left(\beta \log \frac{\pi_\theta(y_w)}{\pi_{\text{ref}}(y_w)} - \beta \log \frac{\pi_\theta(y_l)}{\pi_{\text{ref}}(y_l)}\right)$$

That's **Direct Preference Optimization**. Their paper's subtitle says it perfectly: "your language model is secretly a reward model". No separate reward network, no sampling, no RL loop. Just a supervised-style loss on the preference pairs. It's stable, cheap, and became hugely popular for open models.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="Training pipeline: a pretrained model is fine-tuned on demonstrations, then either a reward model is trained on preference pairs and the policy is optimised with reinforcement learning under a KL penalty, or DPO trains the policy directly on the preference pairs" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="80" width="110" height="50" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="65" y="102" text-anchor="middle" font-size="14" font-weight="600">pretrained</text><text x="65" y="120" text-anchor="middle" font-size="12" font-weight="400">next-token</text>
<line x1="120" y1="105" x2="145" y2="105" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="145" y="80" width="100" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="195" y="102" text-anchor="middle" font-size="14" font-weight="600">SFT</text><text x="195" y="120" text-anchor="middle" font-size="12" font-weight="400">demonstrations</text>
<line x1="245" y1="95" x2="290" y2="55" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="245" y1="115" x2="290" y2="165" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="290" y="25" width="130" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="355" y="47" text-anchor="middle" font-size="14" font-weight="600">reward model</text><text x="355" y="65" text-anchor="middle" font-size="12" font-weight="400">Bradley-Terry</text>
<line x1="420" y1="50" x2="455" y2="50" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="455" y="25" width="135" height="50" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="522.5" y="47" text-anchor="middle" font-size="14" font-weight="600">RL (PPO)</text><text x="522.5" y="65" text-anchor="middle" font-size="12" font-weight="400">reward - beta KL</text>
<rect x="290" y="140" width="300" height="50" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="440" y="162" text-anchor="middle" font-size="14" font-weight="600">DPO: one classification-style loss</text><text x="440" y="180" text-anchor="middle" font-size="12" font-weight="400">on the same preference pairs</text>
<text x="300" y="212" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">both routes aim at the same optimum: best policy = reference x exp(reward / beta) / Z</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The classic RLHF recipe has three models and an RL loop. DPO shows the middle two steps can be folded into one supervised loss.</figcaption>
</figure>

In my toy I trained a policy with the DPO loss directly on the same 4,000 preference pairs, and compared it with the classic route (fit a reward model, then compute the exact KL-regularized optimum).

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Probabilities of eight responses under the reference model, the RLHF policy and the DPO policy at beta 0.5: the reference model favours vague and ok answers, while RLHF and DPO give identical distributions concentrated on good at 37 percent, great at 29 percent and flattering at 12 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="20" x2="70" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="190" x2="70" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="194" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="109" x2="70" y2="109" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="113" text-anchor="end" font-size="11" font-weight="400">20%</text>
<line x1="65" y1="28.1" x2="70" y2="28.1" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="32.1" text-anchor="end" font-size="11" font-weight="400">40%</text>
<text x="0" y="0" transform="translate(26 105) rotate(-90)" text-anchor="middle" font-size="12">probability</text>
<line x1="70" y1="190" x2="540" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="74" y="149.5" width="16.6" height="40.5" rx="2" style="fill:var(--muted)"/><rect x="93.6" y="190" width="16.6" height="0" rx="2" style="fill:var(--blue)"/><rect x="113.2" y="190" width="16.6" height="0" rx="2" style="fill:var(--green)"/><text x="99.4" y="206" text-anchor="middle" font-size="11" font-weight="400">rude</text><rect x="132.8" y="129.3" width="16.6" height="60.7" rx="2" style="fill:var(--muted)"/><rect x="152.3" y="189.2" width="16.6" height="0.8" rx="2" style="fill:var(--blue)"/><rect x="171.9" y="189.2" width="16.6" height="0.8" rx="2" style="fill:var(--green)"/><text x="158.1" y="206" text-anchor="middle" font-size="11" font-weight="400">wrong</text><rect x="191.5" y="88.8" width="16.6" height="101.2" rx="2" style="fill:var(--muted)"/><rect x="211.1" y="178.3" width="16.6" height="11.7" rx="2" style="fill:var(--blue)"/><rect x="230.7" y="178.3" width="16.6" height="11.7" rx="2" style="fill:var(--green)"/><text x="216.9" y="206" text-anchor="middle" font-size="11" font-weight="400">vague</text><rect x="250.3" y="109" width="16.6" height="81" rx="2" style="fill:var(--muted)"/><rect x="269.8" y="145.5" width="16.6" height="44.5" rx="2" style="fill:var(--blue)"/><rect x="289.4" y="145.5" width="16.6" height="44.5" rx="2" style="fill:var(--green)"/><text x="275.6" y="206" text-anchor="middle" font-size="11" font-weight="400">ok</text><rect x="309" y="141.4" width="16.6" height="48.6" rx="2" style="fill:var(--muted)"/><rect x="328.6" y="39.4" width="16.6" height="150.6" rx="2" style="fill:var(--blue)"/><rect x="348.2" y="39.4" width="16.6" height="150.6" rx="2" style="fill:var(--green)"/><text x="334.4" y="206" text-anchor="middle" font-size="11" font-weight="400">good</text><rect x="367.8" y="169.8" width="16.6" height="20.2" rx="2" style="fill:var(--muted)"/><rect x="387.3" y="72.2" width="16.6" height="117.8" rx="2" style="fill:var(--blue)"/><rect x="406.9" y="72.2" width="16.6" height="117.8" rx="2" style="fill:var(--green)"/><text x="393.1" y="206" text-anchor="middle" font-size="11" font-weight="400">great</text><rect x="426.5" y="177.9" width="16.6" height="12.1" rx="2" style="fill:var(--muted)"/><rect x="446.1" y="141" width="16.6" height="49" rx="2" style="fill:var(--blue)"/><rect x="465.7" y="141" width="16.6" height="49" rx="2" style="fill:var(--green)"/><text x="451.9" y="206" text-anchor="middle" font-size="11" font-weight="400">flattering</text><rect x="485.3" y="149.5" width="16.6" height="40.5" rx="2" style="fill:var(--muted)"/><rect x="504.8" y="159.6" width="16.6" height="30.4" rx="2" style="fill:var(--blue)"/><rect x="524.4" y="159.6" width="16.6" height="30.4" rx="2" style="fill:var(--green)"/><text x="510.6" y="206" text-anchor="middle" font-size="11" font-weight="400">long-winded</text>
<line x1="90" y1="240" x2="112" y2="240" style="stroke:var(--muted);stroke-width:3"/><text x="118" y="244" text-anchor="start" font-size="12" font-weight="400">reference model</text><line x1="240" y1="240" x2="262" y2="240" style="stroke:var(--blue);stroke-width:3"/><text x="268" y="244" text-anchor="start" font-size="12" font-weight="400">RLHF (reward model + RL)</text><line x1="390" y1="240" x2="412" y2="240" style="stroke:var(--green);stroke-width:3"/><text x="418" y="244" text-anchor="start" font-size="12" font-weight="400">DPO (no reward model)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same preference data, two routes, the same answer to three decimals. Note the flattering response climbs from 3% to 12%: the humans in this toy rewarded flattery. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l07_rlhf_dpo.py">See the code</a></figcaption>
</figure>

They agree to three decimal places; the KL divergence between them is zero to four digits. Same data, same objective, same answer, without ever building a reward model.

## So why does anyone still use RL?

If DPO is equivalent, why does it matter? Because the equivalence holds at the *optimum*, with *infinite* data covering *all* responses. In practice there are differences. DPO only learns from the fixed pairs you collected (it's offline), so it can do odd things on responses nobody compared, including pushing down the probability of both the chosen and rejected answers. RL methods sample fresh responses from the current policy (on-policy) and get scored on them, which lets them explore and correct. Many labs use both, and a lot of variants have appeared (IPO, KTO, SimPO and others), each patching a particular failure mode.

And, as we'll see in a few months, the biggest recent breakthroughs came from RL with rewards that aren't learned from preferences at all.

## The flattery problem, mathematically

Look again at the bar chart. In my toy, the humans' true reward for the "flattering" answer is 1.2, higher than "good" (1.0). Nobody designed that in maliciously; it's just a plausible fact about people, who tend to rate agreement and compliments a bit higher than they should. And the optimizer faithfully amplifies it: the probability of flattery goes from 3% under the reference model to 12%.

That's the GPT-4o story in miniature. The closed form $\pi^* \propto \pi_{\text{ref}} \exp(r/\beta)$ is completely honest: it will amplify whatever is in $r$, good or bad, exponentially. If your reward has a bias, RLHF is a bias amplifier. Anthropic researchers documented this "sycophancy" systematically in 2023, showing it increased with RLHF training across several assistants. The KL leash limits how far it goes, but it doesn't change the direction.

A related subtlety: notice that my fitted reward model slightly underestimated "great" (1.46 versus 1.6) and overestimated "good" (1.15 versus 1.0). So the RLHF policy prefers "good" (37%) over "great" (29%), even though the true best answer is "great". Small reward-model errors become policy errors. Push harder, with a smaller $\beta$, and those small errors get exploited much more aggressively. That's the topic of the next post.

## What I take from this

**RLHF has a closed form, and it's Bayesian-looking.** "Prior times exponentiated reward" is the cleanest summary of preference fine-tuning I know. It makes the behaviour of these systems much more predictable.

**The leash is doing real work.** The KL term keeps the model fluent and stops it from wandering into regions where the reward model is clueless. Remove it and things go wrong fast.

**You get what you reward, exponentially.** The human preferences you collect are the real specification of the product. If people reward confidence over accuracy, or flattery over honesty, the model will learn exactly that. Designing the feedback is as important as designing the model.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l07_rlhf_dpo.py"><code>l07_rlhf_dpo.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Christiano, P., Leike, J., Brown, T., et al. (2017). Deep reinforcement learning from human preferences. *NeurIPS 2017*.
2. Ouyang, L., Wu, J., Jiang, X., et al. (2022). Training language models to follow instructions with human feedback. *NeurIPS 2022*.
3. Bradley, R. A., and Terry, M. E. (1952). Rank analysis of incomplete block designs: I. The method of paired comparisons. *Biometrika*, 39(3/4), 324-345.
4. Rafailov, R., Sharma, A., Mitchell, E., et al. (2023). Direct preference optimization: Your language model is secretly a reward model. *NeurIPS 2023*.
5. Schulman, J., Wolski, F., Dhariwal, P., Radford, A., and Klimov, O. (2017). Proximal policy optimization algorithms. *arXiv:1707.06347*.
6. Sharma, M., Tong, M., Korbak, T., et al. (2024). Towards understanding sycophancy in language models. *ICLR 2024*.
7. Azar, M. G., Rowland, M., Piot, B., et al. (2024). A general theoretical paradigm to understand learning from human preferences. *AISTATS 2024*.
8. OpenAI (2025). Sycophancy in GPT-4o: What happened and what we're doing about it. Blog post, April 29.
