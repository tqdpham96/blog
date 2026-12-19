[category]: <> (Agents)
[date]: <> (2026/12/15)
[title]: <> (Time Horizons, Logistic Success Curves and Long-Running Agents (How long can it work alone?))
[pandoc]: <> (--mathjax)

In the first post of this series I promised that one simple formula, $p^n$, would explain how people now measure agent progress. This is that post, and the last of the year.

The question is easy to ask: **how long can an agent work on its own before it fails?** Not "how many benchmark questions does it get right", but "if I hand it a task that would take me an afternoon, a day, a week, will it finish?" Over the past two years, METR, a nonprofit that evaluates frontier models, turned that question into a measurement, and the measurement has become one of the most quoted (and most misread) charts in AI. Last month they published a major update. Let's go through how it works, why the math is what it is, and how people build agents that actually run for hours.

## Measuring in human hours

METR's idea, from their March 2025 paper, is to express an agent's ability in units everyone understands: **the length of tasks it can complete, measured by how long they take a skilled human.**

The recipe:

1. Collect a set of tasks, mostly software engineering and research tasks, with automatic scoring. Have skilled humans do them, and record how long each took: from seconds (answer a quick question) to many hours (implement and debug a non-trivial system).
2. Run the agent on every task, several times.
3. For each model, fit a **logistic curve** of success probability against the logarithm of human task time:

$$P(\text{success} \mid t) = \sigma\big(\beta_0 - \beta_1 \log_2 t\big), \qquad \sigma(z) = \frac{1}{1 + e^{-z}}.$$

4. The **50% time horizon** is the task length where the curve crosses one half.

Setting $P = p$ and solving, using the logit $\ln\frac{p}{1-p}$:

$$h_p = 2^{\,(\beta_0 - \ln\frac{p}{1-p})/\beta_1}, \qquad h_{50} = 2^{\beta_0/\beta_1}.$$

The slope $\beta_1$ says how sharply success falls with task length. It also links the different horizons. The 80% horizon is shorter than the 50% one by a fixed factor:

$$\frac{h_{50}}{h_{80}} = 2^{\ln 4 / \beta_1},$$

because the logit of 0.8 is $\ln 4$. In METR's fits the 80% horizon is typically several times shorter than the 50% one: an agent that succeeds half the time on 4-hour tasks is reliable (80%) only on tasks of an hour or so.

Here's the procedure on simulated data: 400 tasks from one minute to 32 hours, an agent with a true 50% horizon of 10.8 hours, and a logistic fit by maximum likelihood.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Simulated agent success against task length on a log scale, with a logistic fit. The fitted 50 percent time horizon is 11.7 hours and the 80 percent horizon 3.4 hours. A constant-hazard curve with the same 50 percent point falls off more steeply for long tasks" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1 min</text>
<line x1="168" y1="215" x2="168" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="168" y="234" text-anchor="middle" font-size="11" font-weight="400">4 min</text>
<line x1="251.9" y1="215" x2="251.9" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="251.9" y="234" text-anchor="middle" font-size="11" font-weight="400">15 min</text>
<line x1="340" y1="215" x2="340" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="340" y="234" text-anchor="middle" font-size="11" font-weight="400">1 h</text>
<line x1="428" y1="215" x2="428" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="428" y="234" text-anchor="middle" font-size="11" font-weight="400">4 h</text>
<line x1="516" y1="215" x2="516" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="516" y="234" text-anchor="middle" font-size="11" font-weight="400">16 h</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">25%</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="80" y1="68.8" x2="560" y2="68.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.8" x2="80" y2="68.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.8" text-anchor="end" font-size="11" font-weight="400">75%</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">how long the task takes a skilled human (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">agent success</text>
<path d="M80 20.2 L84.8 20.2 L89.7 20.2 L94.5 20.2 L99.4 20.3 L104.2 20.3 L109.1 20.3 L113.9 20.3 L118.8 20.4 L123.6 20.4 L128.5 20.4 L133.3 20.4 L138.2 20.5 L143 20.5 L147.9 20.6 L152.7 20.6 L157.6 20.7 L162.4 20.7 L167.3 20.8 L172.1 20.8 L177 20.9 L181.8 21 L186.7 21 L191.5 21.1 L196.4 21.2 L201.2 21.3 L206.1 21.4 L210.9 21.5 L215.8 21.6 L220.6 21.8 L225.5 21.9 L230.3 22 L235.2 22.2 L240 22.4 L244.8 22.6 L249.7 22.8 L254.5 23 L259.4 23.2 L264.2 23.5 L269.1 23.8 L273.9 24 L278.8 24.4 L283.6 24.7 L288.5 25.1 L293.3 25.5 L298.2 25.9 L303 26.4 L307.9 26.9 L312.7 27.4 L317.6 28 L322.4 28.6 L327.3 29.3 L332.1 30 L337 30.7 L341.8 31.6 L346.7 32.4 L351.5 33.4 L356.4 34.4 L361.2 35.5 L366.1 36.7 L370.9 38 L375.8 39.3 L380.6 40.8 L385.5 42.3 L390.3 44 L395.2 45.7 L400 47.6 L404.8 49.6 L409.7 51.8 L414.5 54.1 L419.4 56.5 L424.2 59.1 L429.1 61.9 L433.9 64.8 L438.8 67.8 L443.6 71.1 L448.5 74.5 L453.3 78.1 L458.2 81.9 L463 85.9 L467.9 90 L472.7 94.4 L477.6 98.9 L482.4 103.6 L487.3 108.4 L492.1 113.4 L497 118.5 L501.8 123.8 L506.7 129.1 L511.5 134.5 L516.4 140 L521.2 145.4 L526.1 150.9 L530.9 156.3 L535.8 161.7 L540.6 166.9 L545.5 171.9 L550.3 176.8 L555.2 181.4 L560 185.8" style="fill:none;stroke:var(--yellow);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 20.1 L84.8 20.1 L89.7 20.1 L94.5 20.2 L99.4 20.2 L104.2 20.2 L109.1 20.2 L113.9 20.2 L118.8 20.2 L123.6 20.3 L128.5 20.3 L133.3 20.3 L138.2 20.3 L143 20.4 L147.9 20.4 L152.7 20.4 L157.6 20.5 L162.4 20.5 L167.3 20.6 L172.1 20.6 L177 20.7 L181.8 20.7 L186.7 20.8 L191.5 20.9 L196.4 21 L201.2 21.1 L206.1 21.1 L210.9 21.2 L215.8 21.4 L220.6 21.5 L225.5 21.6 L230.3 21.8 L235.2 21.9 L240 22.1 L244.8 22.3 L249.7 22.5 L254.5 22.7 L259.4 22.9 L264.2 23.2 L269.1 23.4 L273.9 23.8 L278.8 24.1 L283.6 24.4 L288.5 24.8 L293.3 25.2 L298.2 25.7 L303 26.2 L307.9 26.7 L312.7 27.3 L317.6 27.9 L322.4 28.6 L327.3 29.4 L332.1 30.2 L337 31 L341.8 31.9 L346.7 32.9 L351.5 34 L356.4 35.2 L361.2 36.4 L366.1 37.8 L370.9 39.2 L375.8 40.7 L380.6 42.4 L385.5 44.1 L390.3 46 L395.2 48 L400 50.1 L404.8 52.4 L409.7 54.8 L414.5 57.3 L419.4 59.9 L424.2 62.7 L429.1 65.7 L433.9 68.7 L438.8 71.9 L443.6 75.3 L448.5 78.7 L453.3 82.3 L458.2 86 L463 89.8 L467.9 93.7 L472.7 97.7 L477.6 101.7 L482.4 105.8 L487.3 110 L492.1 114.1 L497 118.3 L501.8 122.5 L506.7 126.7 L511.5 130.8 L516.4 134.9 L521.2 138.9 L526.1 142.8 L530.9 146.7 L535.8 150.5 L540.6 154.1 L545.5 157.6 L550.3 161.1 L555.2 164.3 L560 167.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="110" cy="20" r="4" style="fill:var(--muted)"/>
<circle cx="170" cy="20" r="4" style="fill:var(--muted)"/>
<circle cx="230" cy="20" r="4" style="fill:var(--muted)"/>
<circle cx="290" cy="27.2" r="4" style="fill:var(--muted)"/>
<circle cx="350" cy="31.7" r="4" style="fill:var(--muted)"/>
<circle cx="410" cy="62.9" r="4" style="fill:var(--muted)"/>
<circle cx="470" cy="107.1" r="4" style="fill:var(--muted)"/>
<circle cx="530" cy="135.1" r="4" style="fill:var(--muted)"/>
<path d="M80 117.5 L496 117.5" style="fill:none;stroke:var(--red);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M496 215 L496 117.5" style="fill:none;stroke:var(--red);stroke-width:1" stroke-dasharray="5 4"/>
<text x="490" y="203.3" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">50% horizon 11.7 h</text>
<path d="M80 59 L417.7 59" style="fill:none;stroke:var(--green);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M417.7 215 L417.7 59" style="fill:none;stroke:var(--green);stroke-width:1" stroke-dasharray="5 4"/>
<text x="411.7" y="183.8" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--green)">80% horizon 3.4 h</text>
<text x="96.7" y="11.5" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--blue)">logistic fit (blue) to simulated tasks (dots)</text>
<text x="193.8" y="88.2" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--yellow)">dashed: constant hazard, same 50% point</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Reading off a time horizon: where the fitted success curve crosses 50% (or 80%). Dots are bins of 400 simulated tasks.</figcaption>
</figure>

The fit recovers a 50% horizon of 11.7 hours, with a bootstrap 95% interval of 8.8 to 16.9 hours. Notice how wide that is with 400 tasks: horizons are estimates with real uncertainty, just like the benchmark scores in post 10.

## Why the curve has this shape: post 1 again

Why should success fall off with task length at all, and why on a log scale? Go back to the first post. If an agent takes a step every few minutes of human-equivalent work and each step is right with probability $p$, a task of length $t$ needs about $n \propto t$ steps, so

$$P(\text{success}) \approx p^{\,ct} = e^{-\lambda t}, \qquad \lambda = -c \ln p.$$

That's a **constant hazard**: the agent fails at a fixed rate per minute of work, like radioactive decay. Toby Ord pointed out in 2025 that METR's data is roughly consistent with this, which gives every agent a "half-life": $h_{50} = \ln 2 / \lambda$. And since $-\ln p \approx 1 - p$, the half-life is proportional to $1/(1-p)$, the same "each extra nine buys ten times longer tasks" rule from January.

The constant-hazard model makes a sharp prediction: the ratio $h_{50}/h_{80}$ should be $\ln 2 / \ln 1.25 \approx 3.1$, whatever the agent. In the chart above, the dashed yellow curve is the constant-hazard curve with the same 50% point. It drops faster for very long tasks than the logistic does. Real agents seem to sit in between: they fail more often on long tasks than on short ones, but less catastrophically than pure decay predicts, probably because they recover from some errors (the detection rate $d$ from post 1, again).

## The trend

The headline result of METR's March 2025 paper wasn't any single horizon. It was the trend: across models from 2019 to early 2025, the 50% horizon had been **doubling roughly every 7 months**, and the best model at the time was around one hour.

Then the updates came:

- **January 2026** (Time Horizon 1.1): more and longer tasks and new infrastructure. The estimates for individual models mostly stayed within their old confidence intervals, but the trend since 2023 looked faster: a doubling time of 131 days, about 4.3 months, compared with 165 days under the original task suite.
- **November 2026**: a new, harder task suite (TH2) combined with the old one. On the combined suite, horizons are doubling about every **3.6 months**, with a 95% interval of roughly 2.1 to 4.9 months. They also found that tasks that are more expensive to turn into training environments are harder for models at the same human duration: very roughly, doubling a task's "lifecycle cost" acts like halving the agent's horizon.

A doubling time $D$ means growth by a factor $2^{12/D}$ per year. That's where the uncertainty explodes:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Extrapolated growth of the time horizon for doubling times of 2.1, 3.6, 4.9 and 7 months. After 12 months that is 52, 10, 5.5 and 3.3 times today&#x27;s horizon; after 24 months the range spans from 30 to almost 3,000 times" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="215" x2="200" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="234" text-anchor="middle" font-size="11" font-weight="400">6</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">12</text>
<line x1="440" y1="215" x2="440" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="234" text-anchor="middle" font-size="11" font-weight="400">18</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">24</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">1x</text>
<line x1="80" y1="158.9" x2="560" y2="158.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="158.9" x2="80" y2="158.9" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="162.9" text-anchor="end" font-size="11" font-weight="400">10x</text>
<line x1="80" y1="102.8" x2="560" y2="102.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="102.8" x2="80" y2="102.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="106.8" text-anchor="end" font-size="11" font-weight="400">100x</text>
<line x1="80" y1="46.8" x2="560" y2="46.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="46.8" x2="80" y2="46.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="50.8" text-anchor="end" font-size="11" font-weight="400">1,000x</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">months from now</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">horizon relative to today</text>
<path d="M80 215 L84.8 213.1 L89.7 211.1 L94.5 209.2 L99.4 207.2 L104.2 205.3 L109.1 203.3 L113.9 201.4 L118.8 199.4 L123.6 197.5 L128.5 195.5 L133.3 193.6 L138.2 191.6 L143 189.7 L147.9 187.7 L152.7 185.8 L157.6 183.8 L162.4 181.9 L167.3 179.9 L172.1 178 L177 176 L181.8 174.1 L186.7 172.1 L191.5 170.2 L196.4 168.2 L201.2 166.3 L206.1 164.3 L210.9 162.4 L215.8 160.4 L220.6 158.5 L225.5 156.5 L230.3 154.6 L235.2 152.6 L240 150.7 L244.8 148.7 L249.7 146.8 L254.5 144.8 L259.4 142.9 L264.2 140.9 L269.1 139 L273.9 137 L278.8 135.1 L283.6 133.1 L288.5 131.2 L293.3 129.3 L298.2 127.3 L303 125.4 L307.9 123.4 L312.7 121.5 L317.6 119.5 L322.4 117.6 L327.3 115.6 L332.1 113.7 L337 111.7 L341.8 109.8 L346.7 107.8 L351.5 105.9 L356.4 103.9 L361.2 102 L366.1 100 L370.9 98.1 L375.8 96.1 L380.6 94.2 L385.5 92.2 L390.3 90.3 L395.2 88.3 L400 86.4 L404.8 84.4 L409.7 82.5 L414.5 80.5 L419.4 78.6 L424.2 76.6 L429.1 74.7 L433.9 72.7 L438.8 70.8 L443.6 68.8 L448.5 66.9 L453.3 64.9 L458.2 63 L463 61 L467.9 59.1 L472.7 57.1 L477.6 55.2 L482.4 53.2 L487.3 51.3 L492.1 49.3 L497 47.4 L501.8 45.4 L506.7 43.5 L511.5 41.6 L516.4 39.6 L521.2 37.7 L526.1 35.7 L530.9 33.8 L535.8 31.8 L540.6 29.9 L545.5 27.9 L550.3 26 L555.2 24 L560 22.1" style="fill:none;stroke:var(--red);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 215 L84.8 214.2 L89.7 213.3 L94.5 212.5 L99.4 211.7 L104.2 210.8 L109.1 210 L113.9 209.2 L118.8 208.3 L123.6 207.5 L128.5 206.6 L133.3 205.8 L138.2 205 L143 204.1 L147.9 203.3 L152.7 202.5 L157.6 201.6 L162.4 200.8 L167.3 200 L172.1 199.1 L177 198.3 L181.8 197.5 L186.7 196.6 L191.5 195.8 L196.4 195 L201.2 194.1 L206.1 193.3 L210.9 192.4 L215.8 191.6 L220.6 190.8 L225.5 189.9 L230.3 189.1 L235.2 188.3 L240 187.4 L244.8 186.6 L249.7 185.8 L254.5 184.9 L259.4 184.1 L264.2 183.3 L269.1 182.4 L273.9 181.6 L278.8 180.8 L283.6 179.9 L288.5 179.1 L293.3 178.3 L298.2 177.4 L303 176.6 L307.9 175.7 L312.7 174.9 L317.6 174.1 L322.4 173.2 L327.3 172.4 L332.1 171.6 L337 170.7 L341.8 169.9 L346.7 169.1 L351.5 168.2 L356.4 167.4 L361.2 166.6 L366.1 165.7 L370.9 164.9 L375.8 164.1 L380.6 163.2 L385.5 162.4 L390.3 161.5 L395.2 160.7 L400 159.9 L404.8 159 L409.7 158.2 L414.5 157.4 L419.4 156.5 L424.2 155.7 L429.1 154.9 L433.9 154 L438.8 153.2 L443.6 152.4 L448.5 151.5 L453.3 150.7 L458.2 149.9 L463 149 L467.9 148.2 L472.7 147.3 L477.6 146.5 L482.4 145.7 L487.3 144.8 L492.1 144 L497 143.2 L501.8 142.3 L506.7 141.5 L511.5 140.7 L516.4 139.8 L521.2 139 L526.1 138.2 L530.9 137.3 L535.8 136.5 L540.6 135.7 L545.5 134.8 L550.3 134 L555.2 133.1 L560 132.3" style="fill:none;stroke:var(--yellow);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 215 L84.8 213.9 L89.7 212.7 L94.5 211.6 L99.4 210.5 L104.2 209.3 L109.1 208.2 L113.9 207 L118.8 205.9 L123.6 204.8 L128.5 203.6 L133.3 202.5 L138.2 201.4 L143 200.2 L147.9 199.1 L152.7 197.9 L157.6 196.8 L162.4 195.7 L167.3 194.5 L172.1 193.4 L177 192.3 L181.8 191.1 L186.7 190 L191.5 188.9 L196.4 187.7 L201.2 186.6 L206.1 185.4 L210.9 184.3 L215.8 183.2 L220.6 182 L225.5 180.9 L230.3 179.8 L235.2 178.6 L240 177.5 L244.8 176.3 L249.7 175.2 L254.5 174.1 L259.4 172.9 L264.2 171.8 L269.1 170.7 L273.9 169.5 L278.8 168.4 L283.6 167.3 L288.5 166.1 L293.3 165 L298.2 163.8 L303 162.7 L307.9 161.6 L312.7 160.4 L317.6 159.3 L322.4 158.2 L327.3 157 L332.1 155.9 L337 154.7 L341.8 153.6 L346.7 152.5 L351.5 151.3 L356.4 150.2 L361.2 149.1 L366.1 147.9 L370.9 146.8 L375.8 145.7 L380.6 144.5 L385.5 143.4 L390.3 142.2 L395.2 141.1 L400 140 L404.8 138.8 L409.7 137.7 L414.5 136.6 L419.4 135.4 L424.2 134.3 L429.1 133.1 L433.9 132 L438.8 130.9 L443.6 129.7 L448.5 128.6 L453.3 127.5 L458.2 126.3 L463 125.2 L467.9 124.1 L472.7 122.9 L477.6 121.8 L482.4 120.6 L487.3 119.5 L492.1 118.4 L497 117.2 L501.8 116.1 L506.7 115 L511.5 113.8 L516.4 112.7 L521.2 111.5 L526.1 110.4 L530.9 109.3 L535.8 108.1 L540.6 107 L545.5 105.9 L550.3 104.7 L555.2 103.6 L560 102.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 215 L84.8 214.4 L89.7 213.8 L94.5 213.2 L99.4 212.7 L104.2 212.1 L109.1 211.5 L113.9 210.9 L118.8 210.3 L123.6 209.7 L128.5 209.2 L133.3 208.6 L138.2 208 L143 207.4 L147.9 206.8 L152.7 206.2 L157.6 205.6 L162.4 205.1 L167.3 204.5 L172.1 203.9 L177 203.3 L181.8 202.7 L186.7 202.1 L191.5 201.6 L196.4 201 L201.2 200.4 L206.1 199.8 L210.9 199.2 L215.8 198.6 L220.6 198 L225.5 197.5 L230.3 196.9 L235.2 196.3 L240 195.7 L244.8 195.1 L249.7 194.5 L254.5 194 L259.4 193.4 L264.2 192.8 L269.1 192.2 L273.9 191.6 L278.8 191 L283.6 190.4 L288.5 189.9 L293.3 189.3 L298.2 188.7 L303 188.1 L307.9 187.5 L312.7 186.9 L317.6 186.4 L322.4 185.8 L327.3 185.2 L332.1 184.6 L337 184 L341.8 183.4 L346.7 182.8 L351.5 182.3 L356.4 181.7 L361.2 181.1 L366.1 180.5 L370.9 179.9 L375.8 179.3 L380.6 178.8 L385.5 178.2 L390.3 177.6 L395.2 177 L400 176.4 L404.8 175.8 L409.7 175.2 L414.5 174.7 L419.4 174.1 L424.2 173.5 L429.1 172.9 L433.9 172.3 L438.8 171.7 L443.6 171.2 L448.5 170.6 L453.3 170 L458.2 169.4 L463 168.8 L467.9 168.2 L472.7 167.6 L477.6 167.1 L482.4 166.5 L487.3 165.9 L492.1 165.3 L497 164.7 L501.8 164.1 L506.7 163.6 L511.5 163 L516.4 162.4 L521.2 161.8 L526.1 161.2 L530.9 160.6 L535.8 160 L540.6 159.5 L545.5 158.9 L550.3 158.3 L555.2 157.7 L560 157.1" style="fill:none;stroke:var(--muted);stroke-width:2"/>
<text x="334" y="110.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">doubling every 2.1 months</text>
<text x="560" y="92.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">3.6 months: 10x a year</text>
<text x="560" y="124.3" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--yellow)">4.9 months</text>
<text x="360" y="199.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--muted)">7 months (the 2025 estimate)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The same exponential with different doubling times. 2.1 and 4.9 months bracket the 95% interval METR reported in November; small changes in the doubling time become huge after two years.</figcaption>
</figure>

At 3.6 months, horizons grow about 10x a year. At 2.1 months it's about 50x; at 4.9 months about 5.5x. Over two years the plausible range spans from roughly 30x to nearly 3,000x. Exponentials are unforgiving: a modest-looking confidence interval on the doubling time becomes two orders of magnitude of disagreement about the future.

## How to read the chart (and how not to)

I've seen the time-horizon chart quoted as "AI can now do a day of human work". That's not what it says. Some caveats, most of which METR states clearly themselves:

- **Which tasks.** The suites are mostly software and research tasks with automatic scoring and clear specifications. Real work is messier: vague requirements, no tests, a colleague to ask. METR's own randomized trial with experienced open-source developers in mid-2025 found they were *slower* (by 19%) when allowed to use AI tools on their own repositories, even though they believed they were faster. Benchmarks and real-world productivity are different measurements.
- **50% is not reliable.** A 50% horizon of 10 hours means half the 10-hour tasks fail. For anything unattended you care about the 80% or 95% horizon, which is several times shorter, and about $\text{pass}^k$ (post 10).
- **Whose hours.** Task times come from skilled humans new to each task, without the context an employee would have. A task that takes a newcomer four hours might take the person who owns the code twenty minutes.
- **It's a fit.** Each point has a wide interval, and the trend depends on which models and tasks are included. That's why the doubling time moved from 7 months to 4.3 to 3.6 as the suite changed.

None of this makes the trend meaningless. It's one of the few measurements of AI progress that's grounded in something concrete and comparable across years, and its direction has been consistent. Just read it as "the length of well-specified, checkable software tasks at which success is a coin flip", not as "a day of your job".

## Building agents that run for hours

How do you get an agent to actually work for many hours, when its context window holds an hour or two of tool calls at most? Everything from this year's posts comes together here. Anthropic described one approach in November 2025 for long-running coding work:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 258" role="img" aria-label="A harness for long-running work: an initializer sets up the environment and writes a feature list, progress notes and a git history; then a series of sessions each start with a fresh context, read the notes, do one piece of work, commit and update the notes" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="30" width="120" height="60" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="70" y="50" text-anchor="middle" font-size="12" font-weight="600">initializer</text><text x="70" y="65" text-anchor="middle" font-size="10" font-weight="400">sets up the</text><text x="70" y="79" text-anchor="middle" font-size="10" font-weight="400">environment</text>
<line x1="130" y1="60" x2="175" y2="60" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="175" y="15" width="190" height="92" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="270" y="44.5" text-anchor="middle" font-size="12" font-weight="600">files that persist</text><text x="270" y="59.5" text-anchor="middle" font-size="10" font-weight="400">feature list (what done means)</text><text x="270" y="73.5" text-anchor="middle" font-size="10" font-weight="400">progress notes</text><text x="270" y="87.5" text-anchor="middle" font-size="10" font-weight="400">git history, tests</text>
<rect x="50" y="165" width="150" height="56" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="125" y="183" text-anchor="middle" font-size="12" font-weight="600">session 1</text><text x="125" y="198" text-anchor="middle" font-size="10" font-weight="400">fresh context: read notes,</text><text x="125" y="212" text-anchor="middle" font-size="10" font-weight="400">do one thing, commit</text>
<line x1="270" y1="107" x2="125" y2="165" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<line x1="200" y1="193" x2="240" y2="193" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="240" y="165" width="150" height="56" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="315" y="183" text-anchor="middle" font-size="12" font-weight="600">session 2</text><text x="315" y="198" text-anchor="middle" font-size="10" font-weight="400">fresh context: read notes,</text><text x="315" y="212" text-anchor="middle" font-size="10" font-weight="400">do one thing, commit</text>
<line x1="270" y1="107" x2="315" y2="165" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<line x1="390" y1="193" x2="430" y2="193" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="430" y="165" width="150" height="56" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="505" y="183" text-anchor="middle" font-size="12" font-weight="600">session 3</text><text x="505" y="198" text-anchor="middle" font-size="10" font-weight="400">fresh context: read notes,</text><text x="505" y="212" text-anchor="middle" font-size="10" font-weight="400">do one thing, commit</text>
<line x1="270" y1="107" x2="505" y2="165" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<path d="M505 165 C560 120, 460 90, 365 75" style="fill:none;stroke:var(--muted);stroke-width:1.5" marker-end="url(#ah)"/>
<text x="520" y="110" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--muted)">update notes</text>
<text x="300" y="245" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">no single context has to hold the whole job</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Long tasks as a relay: state lives in files and git, not in any one context window.</figcaption>
</figure>

1. **An initializer** sets up the environment once: a script to start the app, a structured list of features with how each will be tested (so "done" is defined up front), a progress file, and a git repository.
2. **Each working session starts fresh**: read the progress notes and git log, run the tests to see the current state, pick one feature, implement it, verify it, commit, update the notes. Then the context can be thrown away.
3. **State lives in files, not in context.** The notes are the memory (post 7), git is the undo button and the checkpoint (reversible actions, post 1), and the feature list with tests is the verifier (post 10).

Notice what this does to the math. A single 10-hour run needs every step right with no reset. A relay of 20 half-hour sessions, each starting from a verified checkpoint, turns one long chain of $p^n$ into many short ones, with a check between them. The failure of one session costs half an hour, not the whole job. That's the same move as catching errors with detection rate $d$: the per-session check converts silent failures into noticed ones.

## Looking back at the year

Twelve posts, one idea in many disguises. An agent is a policy that sees the world only through its context, choosing actions in a loop, and

1. **reliability compounds** ($p^n$), so catching errors matters as much as avoiding them;
2. **context is a budget**: attention dilutes, bills grow quadratically, caching and compaction help;
3. **retrieval selects what enters the context**, and multi-hop questions need a loop;
4. **tools are an interface for a model**: constrained decoding fixes the format, near-duplicate tools break the choice;
5. **frameworks make either control flow or prompts explicit**, and optimizing on small dev sets overfits;
6. **patterns like ReAct and CodeAct shape the loop**, and reflection is only as good as its feedback;
7. **memory needs writing, updating and time**, not just retrieval;
8. **more agents help when work is parallel and verified**, and hurt when it's sequential and coupled;
9. **text feedback is far richer than a scalar reward**, so prompts and weights are complements;
10. **pass@k and $\text{pass}^k$ answer different questions**, and every score has an error bar;
11. **injection risk compounds with exposure**, so break the lethal trifecta by design;
12. **time horizons grow exponentially**, but they measure coin-flip success on clean tasks.

If you're a student wondering where to start: build a small agent yourself. One loop, three tools, twenty test tasks, run each five times. You'll rediscover most of this series in a week, and you'll understand it better than from reading it here. Thanks for reading along this year. See you in 2027.

<p class="code-note"><span class="code-tag">Code</span> The logistic fit with bootstrap intervals, the constant-hazard comparison and the growth arithmetic are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a12_time_horizons.py"><code>a12_time_horizons.py</code></a>. The tasks are simulated; METR's real data and analysis code are public on their site.</p>

**References**

1. Kwa, T., West, B., Becker, J., et al. (2025). Measuring AI ability to complete long tasks. *arXiv:2503.14499*; METR blog, March 19.
2. METR (2026). Time Horizon 1.1. *metr.org blog*, January 29.
3. METR (2026). Q4 2026 capability update. *metr.org blog*, November 20.
4. Ord, T. (2025). Is there a half-life for the success rates of AI agents? *tobyord.com*, May.
5. Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). Measuring the impact of early-2025 AI on experienced open-source developer productivity. *arXiv:2507.09089*.
6. Anthropic (2025). Effective harnesses for long-running agents. *Anthropic Engineering*, November.
7. Rein, D., Becker, J., Deng, A., et al. (2025). HCAST: Human-calibrated autonomy software tasks. *arXiv:2503.17354*.
8. Wijk, H., Lin, T., Becker, J., et al. (2024). RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts. *arXiv:2411.15114*.
9. Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
