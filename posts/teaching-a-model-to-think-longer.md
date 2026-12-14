[category]: <> (LLMs)
[date]: <> (2025/12/03)
[title]: <> (RL with Verifiable Rewards, GRPO and the Rise of Reasoning Models (Teaching a model to think longer))
[pandoc]: <> (--mathjax)

If I had to pick the single most important development in LLMs this year, it wouldn't be a bigger model. It would be a training recipe. In January, DeepSeek released R1 and, more importantly, explained how they built it. The paper was later published in Nature in September, which tells you how seriously the field took it. The headline: you can take a pretrained model, give it math and coding problems whose answers can be checked automatically, reward it only for getting the final answer right, and the model *learns to reason*. It starts writing longer chains of thought, checking its own work, backtracking when something looks off. Nobody showed it examples of how to do that.

The recipe now has a name, **reinforcement learning with verifiable rewards** (RLVR), and a favourite algorithm, **GRPO**. This post is about how both work, why the math is so simple, and a debate from this spring that I think matters a lot: does RL teach a model new reasoning, or just make it better at finding reasoning it already had?

## Rewards you can't fool (as easily)

Two posts ago, the reward came from a learned model of human preferences, and the last post showed how optimizers exploit such models. RLVR sidesteps that by using rewards from a **verifier**: a program that checks the answer. Did the final number match? Do the unit tests pass? Does the proof checker accept it?

$$r(x, y) = \mathbb{1}\big[\text{verifier accepts the answer in } y\big]$$

Binary, sparse, and much harder to hack (though, as we saw with models editing test files, not impossible). The term RLVR comes from the Tülu 3 work at AI2 last year; OpenAI's o1 had shown the potential in September 2024 without publishing details.

## Policy gradients in one line

The model is a policy $\pi_\theta$ that produces a whole response $y$ (reasoning plus answer) for a prompt $x$. We want to maximize expected reward, and the policy gradient theorem gives

$$\nabla_\theta J = \mathbb{E}_{y \sim \pi_\theta}\Big[\big(r(x, y) - b(x)\big)\, \nabla_\theta \log \pi_\theta(y \mid x)\Big]$$

Increase the log-probability of responses that did better than a baseline $b$, decrease it for those that did worse. The baseline doesn't change the expected gradient, but it hugely reduces the variance. Choosing it well is most of the art.

PPO, the standard algorithm from RLHF, learns a separate **value network** to predict the baseline. For a large language model that's a second huge network to train and keep in memory, and value estimates for half-written reasoning chains are notoriously poor.

## GRPO: let the siblings be the baseline

Group Relative Policy Optimization, introduced by DeepSeek in their DeepSeekMath paper in early 2024, does something almost cheekily simple. For each prompt, sample a **group** of $G$ responses, score them all, and use the group's own statistics as the baseline:

$$A_i = \frac{r_i - \mathrm{mean}(r_1, \dots, r_G)}{\mathrm{std}(r_1, \dots, r_G)}$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 240" role="img" aria-label="One GRPO step: a prompt is answered eight times, a verifier scores each answer 1 or 0, each reward minus the group mean divided by the group standard deviation gives the advantage, and the model is nudged towards above-average answers" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="95" width="100" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="60" y="117" text-anchor="middle" font-size="14" font-weight="600">problem</text><text x="60" y="135" text-anchor="middle" font-size="12" font-weight="400">x</text>
<line x1="110" y1="120" x2="160" y2="21" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="10" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="25" text-anchor="middle" font-size="11" font-weight="400">answer 1</text><line x1="290" y1="21" x2="320" y2="21" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="10" width="40" height="22" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="340" y="25" text-anchor="middle" font-size="12" font-weight="600">1</text><text x="380" y="25" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">+1.29</text><line x1="110" y1="120" x2="160" y2="48" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="37" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="52" text-anchor="middle" font-size="11" font-weight="400">answer 2</text><line x1="290" y1="48" x2="320" y2="48" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="37" width="40" height="22" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="340" y="52" text-anchor="middle" font-size="12" font-weight="600">0</text><text x="380" y="52" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">-0.77</text><line x1="110" y1="120" x2="160" y2="75" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="64" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="79" text-anchor="middle" font-size="11" font-weight="400">answer 3</text><line x1="290" y1="75" x2="320" y2="75" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="64" width="40" height="22" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="340" y="79" text-anchor="middle" font-size="12" font-weight="600">0</text><text x="380" y="79" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">-0.77</text><line x1="110" y1="120" x2="160" y2="102" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="91" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="106" text-anchor="middle" font-size="11" font-weight="400">answer 4</text><line x1="290" y1="102" x2="320" y2="102" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="91" width="40" height="22" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="340" y="106" text-anchor="middle" font-size="12" font-weight="600">1</text><text x="380" y="106" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">+1.29</text><line x1="110" y1="120" x2="160" y2="129" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="118" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="133" text-anchor="middle" font-size="11" font-weight="400">answer 5</text><line x1="290" y1="129" x2="320" y2="129" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="118" width="40" height="22" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="340" y="133" text-anchor="middle" font-size="12" font-weight="600">0</text><text x="380" y="133" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">-0.77</text><line x1="110" y1="120" x2="160" y2="156" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="145" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="160" text-anchor="middle" font-size="11" font-weight="400">answer 6</text><line x1="290" y1="156" x2="320" y2="156" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="145" width="40" height="22" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="340" y="160" text-anchor="middle" font-size="12" font-weight="600">0</text><text x="380" y="160" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">-0.77</text><line x1="110" y1="120" x2="160" y2="183" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="172" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="187" text-anchor="middle" font-size="11" font-weight="400">answer 7</text><line x1="290" y1="183" x2="320" y2="183" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="172" width="40" height="22" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="340" y="187" text-anchor="middle" font-size="12" font-weight="600">0</text><text x="380" y="187" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">-0.77</text><line x1="110" y1="120" x2="160" y2="210" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="160" y="199" width="130" height="22" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="225" y="214" text-anchor="middle" font-size="11" font-weight="400">answer 8</text><line x1="290" y1="210" x2="320" y2="210" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="320" y="199" width="40" height="22" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="340" y="214" text-anchor="middle" font-size="12" font-weight="600">1</text><text x="380" y="214" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">+1.29</text>
<rect x="440" y="70" width="150" height="100" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/>
<text x="515" y="98" text-anchor="middle" font-size="13" font-weight="600">advantage =</text>
<text x="515" y="120" text-anchor="middle" font-size="13" font-weight="400">(r - mean) / std</text>
<text x="515" y="142" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">mean 0.375, std 0.48</text>
<text x="300" y="236" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">no value network: the group is its own baseline</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Group-relative policy optimization in one picture. The verifier is just a checker: is the final answer right, do the tests pass.</figcaption>
</figure>

If three out of eight answers are right, each right answer gets an advantage of about +1.29 and each wrong one about -0.77. If all eight are right, or all wrong, every advantage is zero and the prompt teaches nothing (it's too easy or too hard, right now). The update itself is PPO-style, with a clipped probability ratio to keep steps small and a KL penalty to a reference model:

$$\mathcal{L} = -\frac{1}{G}\sum_{i=1}^{G} \min\Big(\rho_i A_i,\; \mathrm{clip}(\rho_i, 1-\epsilon, 1+\epsilon)\, A_i\Big) + \beta\, D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_{\text{ref}})$$

with $\rho_i$ the ratio of new to old probability of response $i$. No value network at all.

I built a toy version. Each "problem" needs a chain of four correct steps, each step a choice among four options, and the reward is 1 only if all four are right, just like checking a final answer. The pretrained model has partial knowledge of every problem, and RL can adjust shared habits on top of it.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Average reward during training: GRPO with group-relative advantages climbs past 0.6 by about step 80, while plain REINFORCE without a baseline takes until about step 160" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="190.5" y1="210" x2="190.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="190.5" y="229" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="311" y1="210" x2="311" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="311" y="229" text-anchor="middle" font-size="11" font-weight="400">200</text>
<line x1="431.5" y1="210" x2="431.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="431.5" y="229" text-anchor="middle" font-size="11" font-weight="400">300</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">390</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">training step</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="150.6" x2="70" y2="150.6" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="154.6" text-anchor="end" font-size="11" font-weight="400">0.25</text>
<line x1="65" y1="91.3" x2="70" y2="91.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="95.3" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="65" y1="31.9" x2="70" y2="31.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="35.9" text-anchor="end" font-size="11" font-weight="400">0.75</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">average reward</text>
<path d="M70 201.7L85.7 201L101.3 197.7L117 199.3L132.7 189.8L148.3 181.7L164 174.1L179.7 149.2L195.3 120.5L211 112.6L226.7 98.1L242.3 92L258 62L273.7 66.8L289.3 61.1L305 68.9L320.7 62.5L336.3 52.5L352 48.5L367.7 50.2L383.3 55.2L399 48L414.7 49.5L430.3 44.5L446 51.1L461.7 55.6L477.3 45.7L493 47.3L508.7 48L524.3 72.7L540 44" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M70 200.7L85.7 196L101.3 180.8L117 149.4L132.7 117.1L148.3 88.4L164 65.8L179.7 59.4L195.3 50.4L211 56.3L226.7 56.1L242.3 62L258 39L273.7 48.3L289.3 48.3L305 53.7L320.7 50.6L336.3 41.4L352 39.5L367.7 41.6L383.3 48.3L399 41.6L414.7 42.3L430.3 40.2L446 45.2L461.7 51.1L477.3 41.6L493 43.3L508.7 44.7L524.3 69.4L540 40" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">GRPO (group-relative advantage)</text><line x1="295" y1="268" x2="317" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="323" y="272" text-anchor="start" font-size="12" font-weight="400">REINFORCE, no baseline</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same samples per step, same learning rate. Comparing each answer with its siblings removes most of the noise in the gradient. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l09_grpo.py">See the code</a></figcaption>
</figure>

With the same number of samples per step, GRPO gets the average reward past 0.6 by around step 80, while plain REINFORCE (no baseline, advantage equals reward) needs about twice as long. Comparing each answer with its siblings removes a lot of gradient noise.

## The "aha moment" and longer thinking

The most remarkable part of the R1 paper was R1-Zero, trained with RL straight from the base model, no supervised examples of reasoning at all. As training went on, the average response length grew steadily from hundreds to thousands of tokens. Nobody rewarded length. The model discovered that thinking longer (trying an approach, checking it, writing "wait, let me reconsider") made correct answers more likely, and the reward pulled that behaviour up. The paper shows a transcript where the model literally writes something like "Wait, wait. That's an aha moment I can flag here" and restarts its calculation.

Some of that length is genuine and some, it turned out, is an artifact. A paper in March ("Understanding R1-Zero-like training", sometimes called Dr. GRPO) pointed out that GRPO's original per-response length normalization penalizes long wrong answers *less* per token than short wrong ones, which nudges failing responses to get longer. Fixing that bias gave similar accuracy with much shorter outputs. A good reminder that "the model learned to think longer" and "the loss function rewarded verbosity" can look identical from the outside.

## Does RL teach anything new?

Now the debate. In April, Yang Yue and colleagues at Tsinghua published a paper with a provocative title: "Does reinforcement learning really incentivize reasoning capacity in LLMs beyond the base model?" They measured **pass@k**: the chance that at least one of $k$ samples solves the problem. RL-trained models beat their base models at pass@1, as expected. But as $k$ grew to hundreds, the base models caught up and then *overtook* the RL models. The problems RL models could solve at all were roughly a subset of what the base model could solve with enough tries.

My toy shows exactly this pattern:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Pass at k against k on a log scale: the base model goes from 3 percent at k equal 1 to 99.6 percent at k equal 1024, while the model after GRPO is at 69 percent for every k; the curves cross at around k equal 50" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="164" y1="210" x2="164" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="164" y="229" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="258" y1="210" x2="258" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="258" y="229" text-anchor="middle" font-size="11" font-weight="400">16</text>
<line x1="352" y1="210" x2="352" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="352" y="229" text-anchor="middle" font-size="11" font-weight="400">64</text>
<line x1="446" y1="210" x2="446" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="446" y="229" text-anchor="middle" font-size="11" font-weight="400">256</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">1024</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">k samples per problem (log scale)</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="116.9" x2="70" y2="116.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="120.9" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="23.7" x2="70" y2="23.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="27.7" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">pass@k</text>
<line x1="335.3" y1="20" x2="335.3" y2="210" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<text x="341.3" y="200" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--muted)">curves cross near k = 50</text>
<path d="M70 203.9L117 197.9L164 187.1L211 168.6L258 140.5L305 104.8L352 69L399 43.1L446 30.4L540 24.5" style="fill:none;stroke:var(--muted);stroke-width:2.5"/><circle cx="70" cy="203.9" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="117" cy="197.9" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="164" cy="187.1" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="211" cy="168.6" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="258" cy="140.5" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="305" cy="104.8" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="352" cy="69" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="399" cy="43.1" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="446" cy="30.4" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="540" cy="24.5" r="3.4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/>
<path d="M70 80.9L117 79.6L164 79.6L211 79.6L258 79.6L305 79.6L352 79.6L399 79.6L446 79.6L540 79.6" style="fill:none;stroke:var(--red);stroke-width:2.5"/><circle cx="70" cy="80.9" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="117" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="164" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="211" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="258" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="305" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="352" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="399" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="446" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="540" cy="79.6" r="3.4" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--muted);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">base model</text><line x1="255" y1="268" x2="277" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="283" y="272" text-anchor="start" font-size="12" font-weight="400">after GRPO</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">RL sharpens. It turns rare successes into reliable ones (pass@1 from 3% to 69%) but in my toy it also abandons the problems that did not fit the common pattern, so for large k the base model solves more. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l09_grpo.py">See the code</a></figcaption>
</figure>

After GRPO, pass@1 jumps from 3% to 69%. But the base model, sampled 50 times, already solves as much as that, and at 1,024 samples it solves 99.6% while the RL model is stuck at 70%. In my toy the mechanism is transparent: 70% of problems follow a common pattern, RL learns that pattern and becomes nearly perfect on them (3% to 99%), and in doing so pushes the probability of the unusual answers to zero. RL **sharpens** the distribution around what usually works. It trades coverage for reliability.

Is that what happens in real models? Partly, it seems. Another paper this summer found that some models improved on math benchmarks even with *random* rewards, which only makes sense if RL is mostly amplifying behaviours the base model already had. On the other hand, longer training runs with more diverse problems (for example NVIDIA's ProRL work) reported RL models solving problems their base models essentially never solved, suggesting it can expand coverage when trained long enough and with enough exploration. My honest reading: at current scales, RL is mostly an incredibly efficient *search-and-amplify* procedure over what pretraining put there, with some genuine extension at the edges. And efficiently amplifying the right 1% of behaviour is still enormously valuable.

## What I take from this

**Checkable rewards are gold.** Most of this year's progress came in domains where correctness can be verified: math, code, formal logic. Domains without verifiers (writing, strategy, most of banking, frankly) are harder, and much of the current research is about building verifiers or rubric-based graders for them.

**Baselines are where the variance goes.** GRPO's whole trick is a better baseline. If you've ever run a Monte Carlo simulation and used control variates, this is the same idea.

**Pass@1 and pass@k measure different things.** One is reliability, the other is coverage. RL buys the first, sometimes at the cost of the second. When someone says a model "got better at reasoning", I now ask: better at finding the answer, or better at finding it the first time?

Next post: if the model can generate many attempts, how do we pick the best one, and can we grade the steps rather than just the final answer?

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l09_grpo.py"><code>l09_grpo.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. DeepSeek-AI (2025). DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning. *arXiv:2501.12948*; published in *Nature* (2025).
2. Shao, Z., Wang, P., Zhu, Q., et al. (2024). DeepSeekMath: Pushing the limits of mathematical reasoning in open language models. *arXiv:2402.03300*.
3. Lambert, N., Morrison, J., Pyatkin, V., et al. (2024). Tülu 3: Pushing frontiers in open language model post-training. *arXiv:2411.15124*.
4. Yue, Y., Chen, Z., Lu, R., et al. (2025). Does reinforcement learning really incentivize reasoning capacity in LLMs beyond the base model? *arXiv:2504.13837*.
5. Liu, Z., Chen, C., Li, W., et al. (2025). Understanding R1-Zero-like training: A critical perspective. *arXiv:2503.20783*.
6. Williams, R. J. (1992). Simple statistical gradient-following algorithms for connectionist reinforcement learning. *Machine Learning*, 8, 229-256.
7. Chen, M., Tworek, J., Jun, H., et al. (2021). Evaluating large language models trained on code. *arXiv:2107.03374*. (The unbiased pass@k estimator.)
8. OpenAI (2024). Learning to reason with LLMs. Blog post, September 12.
