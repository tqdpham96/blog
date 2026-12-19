[category]: <> (Agents)
[date]: <> (2026/10/20)
[title]: <> (pass@k, pass^k and Agent Benchmarks (Once is luck, eight times is skill))
[pandoc]: <> (--mathjax)

If you build agents for long enough, you'll have this experience: you demo the agent, it works beautifully, and the next morning a colleague tries the same request and it fails. Nothing changed. You just ran it again.

Agents are stochastic. They sample tokens, the tools return slightly different results, the order of search results shifts. So "does it work?" is really a question about a probability, and *which* probability you report changes the answer more than most people realise. This post is about measuring agents honestly: the metrics, the estimators, and the error bars that most leaderboards leave out.

## Two agents with the same score

Here are two agents, each tested on 10 tasks, 8 times per task. Both pass 60% of all trials.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 265" role="img" aria-label="Two grids of 10 tasks by 8 trials, each with 60 percent of trials passing. The steady agent passes about 5 of 8 trials on every task, so it solves all 10 at least once but none every time. The erratic agent passes 6 tasks every time and never passes the other 4" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="18" text-anchor="middle" font-size="13" font-weight="600">steady agent</text>
<rect x="50" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="30" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="128" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="30" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="180" y="30" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="206" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="42" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 1</text>
<rect x="50" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="128" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="180" y="49" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="206" y="49" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="232" y="49" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="44" y="61" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 2</text>
<rect x="50" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="68" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="102" y="68" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="128" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="68" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="180" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="206" y="68" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="232" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="80" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 3</text>
<rect x="50" y="87" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="76" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="87" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="128" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="87" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="180" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="206" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="99" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 4</text>
<rect x="50" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="106" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="102" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="128" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="180" y="106" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="206" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="118" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 5</text>
<rect x="50" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="125" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="128" y="125" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="154" y="125" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="180" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="206" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="137" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 6</text>
<rect x="50" y="144" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="102" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="128" y="144" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="144" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="180" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="206" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="232" y="144" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="156" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 7</text>
<rect x="50" y="163" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="76" y="163" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="128" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="154" y="163" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="180" y="163" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="206" y="163" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="44" y="175" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 8</text>
<rect x="50" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="76" y="182" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="182" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="128" y="182" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="154" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="180" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="206" y="182" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="182" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="44" y="194" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 9</text>
<rect x="50" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="76" y="201" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="102" y="201" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="128" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="154" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="180" y="201" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="206" y="201" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="232" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="44" y="213" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 10</text>
<text x="150" y="238" text-anchor="middle" font-size="11" font-weight="600">60% of trials pass</text>
<text x="150" y="254" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">solved at least once: 10/10, every time: 0/10</text>
<text x="450" y="18" text-anchor="middle" font-size="13" font-weight="600">erratic agent</text>
<rect x="350" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="376" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="402" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="428" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="454" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="480" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="506" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="532" y="30" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="344" y="42" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 1</text>
<rect x="350" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="376" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="402" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="428" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="454" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="480" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="506" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="532" y="49" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="344" y="61" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 2</text>
<rect x="350" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="376" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="402" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="428" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="454" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="480" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="506" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="532" y="68" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="344" y="80" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 3</text>
<rect x="350" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="376" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="402" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="428" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="454" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="480" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="506" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="532" y="87" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="344" y="99" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 4</text>
<rect x="350" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="376" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="402" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="428" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="454" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="480" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="506" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="532" y="106" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="344" y="118" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 5</text>
<rect x="350" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="376" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="402" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="428" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="454" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="480" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="506" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<rect x="532" y="125" width="22" height="15" rx="3" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1"/>
<text x="344" y="137" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 6</text>
<rect x="350" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="376" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="402" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="428" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="454" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="480" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="506" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="532" y="144" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="344" y="156" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 7</text>
<rect x="350" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="376" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="402" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="428" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="454" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="480" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="506" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="532" y="163" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="344" y="175" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 8</text>
<rect x="350" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="376" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="402" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="428" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="454" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="480" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="506" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="532" y="182" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="344" y="194" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 9</text>
<rect x="350" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="376" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="402" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="428" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="454" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="480" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="506" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<rect x="532" y="201" width="22" height="15" rx="3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1"/>
<text x="344" y="213" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">task 10</text>
<text x="450" y="238" text-anchor="middle" font-size="11" font-weight="600">60% of trials pass</text>
<text x="450" y="254" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">solved at least once: 6/10, every time: 6/10</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same average, different agents. Green is a passing trial, red a failing one.</figcaption>
</figure>

The **steady** agent gets most tasks right about 5 times out of 8. The **erratic** agent always solves 6 tasks and never solves the other 4. Same average, completely different agents. Which is better?

It depends on how it's used.

- If a developer runs the agent, reads the result, and retries when it's wrong, the steady agent is better: give it a few attempts and it solves everything eventually.
- If the agent handles customer refunds unattended, the steady agent is a nightmare: it fails about 40% of the time on *every* kind of request, unpredictably. The erratic agent is at least predictable: you can route the 4 task types it can't do to a human.

These two uses correspond to two different metrics.

## pass@k and pass^k

Let $p_i$ be the probability that the agent solves task $i$ on one attempt. Over a benchmark, the tasks have some distribution of $p_i$.

**pass@k** is the probability that *at least one* of $k$ independent attempts succeeds:

$$\text{pass@}k = \mathbb{E}_i\big[1 - (1 - p_i)^k\big].$$

It comes from code generation (Chen et al., 2021, with HumanEval), where you can sample $k$ programs and run the tests to pick a working one. It measures **coverage**: can the agent solve this at all?

$\text{pass}^k$ (read "pass hat k") is the probability that *all* $k$ attempts succeed:

$$\text{pass}^k = \mathbb{E}_i\big[p_i^k\big].$$

It was introduced with **τ-bench** (Yao et al., June 2024), a benchmark of customer-service tasks in simulated retail and airline settings, precisely because a customer-service agent doesn't get to pick its best attempt. It measures **reliability**.

Both equal the average success rate at $k = 1$. As $k$ grows, pass@k rises towards the share of tasks the agent can *ever* solve, and $\text{pass}^k$ falls towards the share it *always* solves. With per-task rates drawn from a Beta distribution, both have closed forms, using $\mathbb{E}[p^k] = B(a + k, b)/B(a, b)$:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="pass at k and pass hat k for two agents with 60 percent single-try success. The steady agent reaches 99 percent pass at 8 but only 5 percent pass hat 8; the erratic agent reaches 87 percent and 29 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="176" y1="215" x2="176" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="176" y="234" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="304" y1="215" x2="304" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="304" y="234" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="432" y1="215" x2="432" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="432" y="234" text-anchor="middle" font-size="11" font-weight="400">12</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">16</text>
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
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">k (number of attempts)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">probability</text>
<path d="M80 98 L112 55.5 L144 37.7 L176 29.5 L208 25.5 L240 23.3 L272 22 L304 21.3 L336 20.9 L368 20.6 L400 20.4 L432 20.3 L464 20.2 L496 20.2 L528 20.1 L560 20.1" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 98 L112 140.5 L144 165.4 L176 180.6 L208 190.5 L240 197 L272 201.5 L304 204.7 L336 207 L368 208.7 L400 209.9 L432 210.9 L464 211.6 L496 212.2 L528 212.7 L560 213.1" style="fill:none;stroke:var(--blue);stroke-width:2.5" stroke-dasharray="5 4"/>
<path d="M80 98 L112 74.6 L144 63.7 L176 57.1 L208 52.7 L240 49.4 L272 46.9 L304 44.9 L336 43.2 L368 41.8 L400 40.6 L432 39.6 L464 38.7 L496 37.9 L528 37.2 L560 36.5" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M80 98 L112 121.4 L144 133.9 L176 142 L208 147.8 L240 152.3 L272 155.9 L304 158.8 L336 161.3 L368 163.5 L400 165.4 L432 167 L464 168.5 L496 169.8 L528 171 L560 172.1" style="fill:none;stroke:var(--red);stroke-width:2.5" stroke-dasharray="5 4"/>
<text x="560" y="14" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">steady, at least one passes</text>
<text x="560" y="54.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">erratic, at least one passes</text>
<text x="560" y="164.1" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">erratic, all k pass (dashed)</text>
<text x="232" y="186.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">steady, all k pass (dashed)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Solid: pass@k, at least one of k attempts succeeds. Dashed: pass<sup>k</sup>, all k attempts succeed. Which agent is better depends on which question you ask.</figcaption>
</figure>

The steady agent (per-task rates around 60%) reaches 99% pass@8 but only 5% $\text{pass}^8$. The erratic agent (rates near 0 or 1) reaches only 87% pass@8 but keeps 29% $\text{pass}^8$. The curves cross. **A ranking at $k = 1$ tells you neither story.**

τ-bench made this vivid when it came out: even the best function-calling agent of the time, GPT-4o, succeeded on fewer than half the tasks, and its $\text{pass}^8$ in the retail domain was below 25%. Agents that look decent on one try fall apart when asked to be right eight times in a row, and production is the eight-times-in-a-row regime.

## Estimating them without bias

You can't compute $p_i$ directly; you run each task $n$ times and observe $c_i$ successes. The obvious plug-in estimate $(c_i/n)^k$ for $\text{pass}^k$ is biased (by Jensen's inequality, it overestimates). There are exact unbiased estimators, from counting subsets: if you picked $k$ of your $n$ trials at random, how likely is it that they're all successes, or all failures?

$$\widehat{\text{pass@}k} = 1 - \frac{\binom{n - c}{k}}{\binom{n}{k}}, \qquad \widehat{\text{pass}^k} = \frac{\binom{c}{k}}{\binom{n}{k}}.$$

Average them over tasks. I checked both against the exact Beta values with 16 trials per task and 2,000 simulated tasks, and they agree to within sampling error. The practical requirement is $n \ge k$: to report $\text{pass}^8$ you need at least 8 runs per task, which is why most leaderboards only report one number.

## Error bars, please

A benchmark is a sample of tasks from some population of tasks you care about. The score is an estimate, and it has a standard error. With $N$ tasks and success rate $p$,

$$\text{SE} = \sqrt{\frac{p(1-p)}{N}}, \qquad \text{95\% interval} \approx \hat p \pm 1.96\,\text{SE}.$$

SWE-bench Verified, probably the most-quoted coding agent benchmark, has 500 tasks. At 60% success, the 95% interval is about $\pm 4.3$ points. Two agents that differ by 2 points are not distinguishable from one run of this benchmark.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Width of 95 percent intervals for a 60 percent success rate. With 500 tasks a single score is plus or minus 4.3 points and a difference between two agents plus or minus 6.1, or 3.8 when compared on the same tasks with correlated outcomes" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">30</text>
<line x1="205.5" y1="215" x2="205.5" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="205.5" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">300</text>
<line x1="445.5" y1="215" x2="445.5" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="445.5" y="234" text-anchor="middle" font-size="11" font-weight="400">1,000</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">3,000</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="80" y1="150" x2="560" y2="150" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="150" x2="80" y2="150" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="154" text-anchor="end" font-size="11" font-weight="400">10%</text>
<line x1="80" y1="85" x2="560" y2="85" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="85" x2="80" y2="85" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="89" text-anchor="end" font-size="11" font-weight="400">20%</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">30%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">number of tasks in the benchmark (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">95% interval, plus or minus</text>
<path d="M85.5 58 L93.6 64 L101.8 69.8 L109.9 75.4 L118 80.7 L126.2 85.9 L134.3 90.8 L142.4 95.6 L150.6 100.1 L158.7 104.5 L166.8 108.8 L175 112.8 L183.1 116.7 L191.3 120.5 L199.4 124.1 L207.5 127.6 L215.7 130.9 L223.8 134.2 L231.9 137.2 L240.1 140.2 L248.2 143.1 L256.3 145.8 L264.5 148.5 L272.6 151 L280.7 153.5 L288.9 155.8 L297 158.1 L305.2 160.3 L313.3 162.4 L321.4 164.4 L329.6 166.3 L337.7 168.2 L345.8 170 L354 171.7 L362.1 173.4 L370.2 175 L378.4 176.5 L386.5 178 L394.6 179.4 L402.8 180.7 L410.9 182.1 L419.1 183.3 L427.2 184.5 L435.3 185.7 L443.5 186.8 L451.6 187.9 L459.7 188.9 L467.9 189.9 L476 190.9 L484.1 191.8 L492.3 192.7 L500.4 193.6 L508.5 194.4 L516.7 195.2 L524.8 195.9 L532.9 196.7 L541.1 197.4 L549.2 198 L557.4 198.7 L565.5 199.3" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M85.5 104 L93.6 108.3 L101.8 112.3 L109.9 116.3 L118 120.1 L126.2 123.7 L134.3 127.2 L142.4 130.5 L150.6 133.8 L158.7 136.9 L166.8 139.9 L175 142.8 L183.1 145.5 L191.3 148.2 L199.4 150.7 L207.5 153.2 L215.7 155.6 L223.8 157.8 L231.9 160 L240.1 162.1 L248.2 164.1 L256.3 166.1 L264.5 168 L272.6 169.8 L280.7 171.5 L288.9 173.2 L297 174.8 L305.2 176.3 L313.3 177.8 L321.4 179.2 L329.6 180.6 L337.7 181.9 L345.8 183.2 L354 184.4 L362.1 185.6 L370.2 186.7 L378.4 187.8 L386.5 188.8 L394.6 189.8 L402.8 190.8 L410.9 191.7 L419.1 192.6 L427.2 193.5 L435.3 194.3 L443.5 195.1 L451.6 195.8 L459.7 196.6 L467.9 197.3 L476 198 L484.1 198.6 L492.3 199.2 L500.4 199.8 L508.5 200.4 L516.7 201 L524.8 201.5 L532.9 202 L541.1 202.5 L549.2 203 L557.4 203.5 L565.5 203.9" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M85.5 115.7 L93.6 119.5 L101.8 123.2 L109.9 126.7 L118 130.1 L126.2 133.3 L134.3 136.5 L142.4 139.5 L150.6 142.4 L158.7 145.1 L166.8 147.8 L175 150.4 L183.1 152.9 L191.3 155.2 L199.4 157.5 L207.5 159.7 L215.7 161.8 L223.8 163.9 L231.9 165.8 L240.1 167.7 L248.2 169.5 L256.3 171.3 L264.5 172.9 L272.6 174.5 L280.7 176.1 L288.9 177.6 L297 179 L305.2 180.4 L313.3 181.7 L321.4 183 L329.6 184.2 L337.7 185.4 L345.8 186.5 L354 187.6 L362.1 188.7 L370.2 189.7 L378.4 190.6 L386.5 191.6 L394.6 192.5 L402.8 193.3 L410.9 194.2 L419.1 195 L427.2 195.7 L435.3 196.5 L443.5 197.2 L451.6 197.9 L459.7 198.5 L467.9 199.1 L476 199.8 L484.1 200.3 L492.3 200.9 L500.4 201.4 L508.5 202 L516.7 202.5 L524.8 202.9 L532.9 203.4 L541.1 203.8 L549.2 204.3 L557.4 204.7 L565.5 205.1" style="fill:none;stroke:var(--green);stroke-width:2.5" stroke-dasharray="5 4"/>
<path d="M373.2 215 L373.2 20" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<text x="378.2" y="39.5" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">500 tasks</text>
<text x="126.3" y="52.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">difference of two agents, separate tasks</text>
<text x="99" y="176" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">one agent's score (blue)</text>
<text x="412.8" y="157.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">difference, same tasks (paired)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Benchmark scores are estimates. A 2-point gap on 500 tasks is usually noise. Comparing on the same tasks (paired, here with correlation 0.6) narrows the interval.</figcaption>
</figure>

Two refinements, both from Evan Miller's excellent note *Adding Error Bars to Evals* (2024), make this much better or much worse:

**Paired comparisons help.** When comparing two agents on the *same* tasks, their results are correlated: easy tasks are easy for both. The variance of the difference is

$$\text{Var}(\hat p_A - \hat p_B) = \frac{\sigma_A^2 + \sigma_B^2 - 2\rho\,\sigma_A \sigma_B}{N},$$

so with correlation $\rho = 0.6$ between the agents' per-task outcomes, the interval on the difference shrinks from $\pm 6.1$ to $\pm 3.8$ points at 500 tasks. Always compare on the same tasks, and report the paired difference.

**Clustering hurts.** Benchmark tasks often come in groups: SWE-bench tasks come from a handful of Python repositories, and tasks from the same repository tend to succeed or fail together. With clusters of size $m$ and intra-cluster correlation $\rho_c$, the variance is inflated by the **design effect**

$$\text{DEFF} = 1 + (m - 1)\rho_c.$$

With 500 tasks in clusters of 25 and $\rho_c = 0.2$, DEFF is 5.8: the benchmark behaves like 86 independent tasks, and the 95% interval widens to about $\pm 10$ points. That's the honest uncertainty if what you care about is "Python repositories in general" rather than "these particular repositories".

And there's a third source of noise on top: the agent's own randomness. Running each task several times and averaging reduces it, which is another reason to collect multiple trials.

## Benchmarks worth knowing

A quick map of the agent benchmarks people cite, all from before this post:

- **SWE-bench** (Jimenez et al., 2023): resolve real GitHub issues in Python repositories, checked by the repository's tests. **SWE-bench Verified** (August 2024) is a 500-task subset that human engineers confirmed was solvable and fairly tested.
- **τ-bench** (2024) and its successor **τ²-bench** (2025): customer service with policies, simulated users and $\text{pass}^k$.
- **GAIA** (Mialon et al., 2023): questions that are easy for people with a browser but need several steps of search and reasoning.
- **OSWorld** (Xie et al., 2024): operating a real computer (desktop apps, files, browsers) from screenshots.
- **BrowseComp** (OpenAI, April 2025): hard-to-find facts on the web, where answers are short and easy to verify but finding them requires persistent searching.
- **Terminal-Bench** (2025): tasks in a command-line environment, from compiling code to training models.

Each benchmark measures a slice. Each also has quirks that get discovered over time: tasks with broken tests, answers that leak through the environment, graders that accept wrong answers. When a score jumps suspiciously, it's worth reading a few trajectories before celebrating.

## Measuring your own agent

Public benchmarks tell you about models. For *your* agent, you need your own evaluation, and the advice I've found most useful is boring:

1. **Start with 20-50 real tasks** from actual usage, with a clear success check for each. Add every production failure to the set.
2. **Grade the outcome, not the path**, where possible: τ-bench compares the final database state, not the conversation. Agents find valid paths you didn't anticipate.
3. **Use LLM judges carefully** for open-ended outputs: give them a rubric, check them against human grades on a sample, and watch for bias towards longer answers.
4. **Run each task several times.** Report pass@1 with an error bar, and $\text{pass}^k$ if the agent runs unattended.
5. **Track cost and latency next to accuracy.** Kapoor et al. (2024) showed that many agent "improvements" disappear once you compare at equal cost: retrying a simple agent five times was often as good as an elaborate architecture. Plot accuracy against cost and look at the Pareto frontier.

## What I take from this

**pass@k measures coverage; $\text{pass}^k$ measures reliability.** They agree at $k = 1$ and can rank agents in opposite orders after that.

**Use unbiased estimators**, $1 - \binom{n-c}{k}/\binom{n}{k}$ and $\binom{c}{k}/\binom{n}{k}$, with at least $k$ runs per task.

**Every score has an error bar.** About $\pm 4$ points on 500 tasks, more with clustered tasks, less for paired comparisons on the same tasks.

**Evaluate on your own tasks**, several runs each, with cost on the other axis.

Next post: an agent that reads the web and acts on it can be told what to do by the web. Prompt injection, and why it's the security problem of the agent era.

<p class="code-note"><span class="code-tag">Code</span> The closed-form curves, the unbiased estimators and the error-bar arithmetic are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a10_pass_at_k.py"><code>a10_pass_at_k.py</code></a>.</p>

**References**

1. Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. (2024). τ-bench: A benchmark for tool-agent-user interaction in real-world domains. *arXiv:2406.12045*; *ICLR 2025*.
2. Chen, M., Tworek, J., Jun, H., et al. (2021). Evaluating large language models trained on code. *arXiv:2107.03374*.
3. Miller, E. (2024). Adding error bars to evals: A statistical approach to language model evaluations. *arXiv:2411.00640*.
4. Jimenez, C. E., Yang, J., Wettig, A., et al. (2023). SWE-bench: Can language models resolve real-world GitHub issues? *arXiv:2310.06770*; *ICLR 2024*.
5. OpenAI (2024). Introducing SWE-bench Verified. *OpenAI blog*, August 13.
6. Barres, V., Dong, H., Ray, S., Si, X., & Narasimhan, K. (2025). τ²-bench: Evaluating conversational agents in a dual-control environment. *arXiv:2506.07982*.
7. Mialon, G., Fourrier, C., Swift, C., Wolf, T., LeCun, Y., & Scialom, T. (2023). GAIA: A benchmark for general AI assistants. *arXiv:2311.12983*.
8. Xie, T., Zhang, D., Chen, J., et al. (2024). OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments. *arXiv:2404.07972*.
9. Wei, J., Sun, Z., Papay, S., et al. (2025). BrowseComp: A simple yet challenging benchmark for browsing agents. *arXiv:2504.12516*.
10. Kapoor, S., Stroebl, B., Siegel, Z. S., Nadgir, N., & Narayanan, A. (2024). AI agents that matter. *arXiv:2407.01502*.
11. Kish, L. (1965). *Survey Sampling*. Wiley. (The design effect.)
