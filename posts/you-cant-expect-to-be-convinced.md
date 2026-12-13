[category]: <> (Probability)
[date]: <> (2025/01/09)
[title]: <> (Conservation of Expected Evidence and the Martingale Property of Beliefs (You can not plan to be convinced))
[pandoc]: <> (--mathjax)

Here's a weird little law that took me a long time to really feel in my bones. It says: on average, you should expect your belief to stay exactly where it is.

Wait, what? Isn't the whole point of evidence to change your mind?

Yes. Evidence will change your mind. But *before* you look at it, you can't know which way. If you could, you should have already moved. In symbols:

$$P(H) = P(H \mid E)\,P(E) + P(H \mid \neg E)\,P(\neg E)$$

That's just the law of total probability, nothing fancy. But read it like this: your current belief is the weighted average of the beliefs you might end up with after looking. People sometimes call this **conservation of expected evidence**, a name I think Eliezer Yudkowsky popularized. I've also seen it described as "you can't plan to be convinced".

## A small example

You're 50% sure your new business idea is good. You plan to show it to a tough, experienced investor. You figure there's a 25% chance she loves it, and if she does, you'd jump up to 80% confident.

So what has to happen if she *doesn't* love it? You don't get to stay at 50%. The math forces your hand:

$$0.5 = 0.8 \times 0.25 + x \times 0.75 \quad\Rightarrow\quad x = 0.4$$

A "no" has to pull you down to 40%.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 190" role="img" aria-label="A belief of 50 percent splits into 80 percent with a 25 percent chance and 40 percent with a 75 percent chance" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="30" y="70" width="150" height="56" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="105" y="103" text-anchor="middle" font-size="14" font-weight="600">Now: 50%</text>
<line x1="180" y1="85" x2="330" y2="42" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="180" y1="110" x2="330" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="250" y="48" text-anchor="middle" font-size="12" font-weight="400">25% chance</text>
<text x="250" y="150" text-anchor="middle" font-size="12" font-weight="400">75% chance</text>
<rect x="335" y="14" width="235" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="452.5" y="47" text-anchor="middle" font-size="14" font-weight="600">She loves it: 80%</text>
<rect x="335" y="124" width="235" height="56" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="452.5" y="157" text-anchor="middle" font-size="14" font-weight="600">She does not: 40%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A big jump up that is unlikely is balanced by a small slide down that is likely. The average is still 50%.</figcaption>
</figure>

Look at the shape of that. The good outcome is a big jump but unlikely. The bad outcome is a small drop but likely. They balance. This is extremely common: a lot of tests in life are "unlikely to give you a strong yes, likely to give you a mild no". Applying to a job you're not sure you'd get. Asking someone out. Pitching an idea.

## Beliefs are martingales

Here's the more advanced version, and it's honestly one of my favourite facts in probability theory.

Imagine your belief about something as a number that changes over time as evidence trickles in: $P_0$ today, $P_1$ tomorrow, $P_2$ the day after. If you're updating correctly, this sequence has a special property:

$$\mathbb{E}\left[P_{t+1} \mid \text{everything you know at time } t\right] = P_t$$

Your best forecast of your own future belief is your current belief. Mathematicians call a sequence like this a **martingale**. The word originally comes from a betting strategy, and the idea is the same as a fair game: the expected gain from the next round is zero.

This has some lovely consequences:

1. **You can't predict the direction of your own updates.** If you notice that you can, say "I'll probably believe this more next week", then you should believe it more *now*. Waiting is just procrastinating on an update you've already worked out.
2. **Beliefs wander, but they don't drift.** Any single person's belief path can bounce around a lot. But averaged over all the ways the future could go, it's flat.
3. **Eventually, beliefs settle.** There's a famous result (the martingale convergence theorem) that says a bounded martingale converges. As evidence piles up, your belief stops wandering and settles down, often close to 0% or 100%.

Here's a simulation to make that concrete. I start at 50% about whether some coin is biased toward heads, and update after each flip. Each coloured line is one possible future:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Seven simulated belief paths wander up and down over 80 observations while their average stays flat at 50 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="200" x2="550" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="200" x2="70" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="219" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="190" y1="200" x2="190" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="190" y="219" text-anchor="middle" font-size="11" font-weight="400">20</text>
<line x1="310" y1="200" x2="310" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="310" y="219" text-anchor="middle" font-size="11" font-weight="400">40</text>
<line x1="430" y1="200" x2="430" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="430" y="219" text-anchor="middle" font-size="11" font-weight="400">60</text>
<line x1="550" y1="200" x2="550" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="550" y="219" text-anchor="middle" font-size="11" font-weight="400">80</text>
<text x="310" y="237" text-anchor="middle" font-size="12" font-weight="400">number of observations</text>
<line x1="70" y1="20" x2="70" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="200" x2="70" y2="200" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="204" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="65" y1="110" x2="70" y2="110" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="114" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="20" x2="70" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 110) rotate(-90)" text-anchor="middle" font-size="12">belief</text>
<path d="M70 110L76 140L82 155L88 164L94 170L100 174.3L106 177.5L112 180L118 182L124 183.6L130 185L136 186.2L142 187.1L148 188L154 188.8L160 189.4L166 190L172 190.5L178 191L184 182.9L190 183.6L196 184.3L202 177.5L208 178.4L214 172.3L220 173.3L226 167.9L232 169L238 170L244 171L250 166.3L256 161.8L262 162.9L268 164L274 165L280 165.9L286 166.8L292 163.1L298 159.5L304 160.5L310 161.4L316 162.3L322 163.2L328 164L334 164.8L340 165.5L346 166.3L352 166.9L358 167.6L364 168.2L370 168.8L376 166L382 166.7L388 167.3L394 167.9L400 168.4L406 165.9L412 166.4L418 167L424 167.5L430 165.2L436 162.9L442 160.6L448 161.2L454 161.8L460 162.4L466 162.9L472 160.9L478 161.4L484 162L490 162.5L496 163L502 161.1L508 161.6L514 162.1L520 160.3L526 160.8L532 161.3L538 161.8L544 162.2L550 162.7" style="fill:none;stroke:var(--blue);stroke-width:1.6"/><path d="M70 110L76 80L82 65L88 56L94 50L100 45.7L106 42.5L112 40L118 38L124 52.7L130 65L136 61.5L142 58.6L148 56L154 53.8L160 51.8L166 50L172 48.4L178 56L184 54.3L190 52.7L196 59.1L202 57.5L208 63.2L214 61.5L220 60L226 58.6L232 57.2L238 56L244 54.8L250 53.8L256 52.7L262 51.8L268 50.9L274 55L280 54.1L286 53.2L292 52.3L298 51.5L304 55.1L310 54.3L316 53.5L322 52.7L328 52L334 55.2L340 58.3L346 57.5L352 56.7L358 56L364 55.3L370 54.6L376 54L382 53.3L388 52.7L394 52.1L400 51.6L406 51L412 50.5L418 53L424 52.5L430 54.8L436 54.3L442 53.8L448 53.2L454 52.7L460 52.2L466 51.8L472 51.3L478 50.9L484 50.4L490 50L496 52.1L502 51.6L508 51.2L514 50.8L520 50.4L526 50L532 49.6L538 49.3L544 48.9L550 48.5" style="fill:none;stroke:var(--red);stroke-width:1.6"/><path d="M70 110L76 140L82 110L88 92L94 110L100 97.1L106 87.5L112 80L118 74L124 69.1L130 65L136 61.5L142 58.6L148 56L154 65L160 72.9L166 70L172 67.4L178 74L184 71.4L190 77.3L196 82.6L202 80L208 77.6L214 75.4L220 80L226 77.9L232 75.9L238 74L244 78.1L250 76.3L256 80L262 83.5L268 86.9L274 85L280 83.2L286 81.6L292 80L298 83L304 85.9L310 88.6L316 91.2L322 93.6L328 96L334 98.3L340 100.4L346 98.8L352 97.1L358 99.2L364 101.2L370 99.6L376 101.5L382 103.3L388 101.8L394 103.6L400 102.1L406 100.7L412 99.3L418 98L424 99.7L430 101.3L436 102.9L442 104.4L448 103.1L454 104.5L460 103.3L466 102.1L472 100.9L478 99.7L484 98.6L490 97.5L496 96.4L502 97.8L508 99.2L514 100.5L520 99.5L526 100.8L532 99.7L538 98.8L544 97.8L550 96.8" style="fill:none;stroke:var(--yellow);stroke-width:1.6"/><path d="M70 110L76 80L82 65L88 56L94 50L100 45.7L106 42.5L112 40L118 38L124 36.4L130 35L136 33.8L142 32.9L148 32L154 42.5L160 41.2L166 40L172 38.9L178 38L184 37.1L190 36.4L196 35.7L202 35L208 34.4L214 33.8L220 33.3L226 32.9L232 38.6L238 38L244 37.4L250 36.9L256 36.4L262 35.9L268 35.4L274 35L280 34.6L286 34.2L292 33.8L298 33.5L304 33.2L310 32.9L316 32.6L322 36.4L328 36L334 35.7L340 35.3L346 35L352 34.7L358 34.4L364 34.1L370 37.3L376 40.4L382 40L388 39.6L394 39.3L400 42.1L406 41.7L412 41.4L418 41L424 40.7L430 40.3L436 40L442 39.7L448 39.4L454 39.1L460 38.8L466 41.2L472 43.5L478 43.1L484 42.8L490 42.5L496 42.2L502 41.9L508 41.6L514 41.3L520 41L526 40.8L532 40.5L538 40.3L544 40L550 39.8" style="fill:none;stroke:var(--green);stroke-width:1.6"/><path d="M70 110L76 140L82 155L88 164L94 140L100 122.9L106 132.5L112 140L118 128L124 134.5L130 140L136 144.6L142 148.6L148 140L154 143.8L160 147.1L166 150L172 152.6L178 146L184 148.6L190 150.9L196 153L202 155L208 156.8L214 158.5L220 160L226 161.4L232 156.6L238 152L244 147.7L250 143.8L256 145.5L262 147.1L268 148.6L274 150L280 146.5L286 143.2L292 140L298 141.5L304 138.5L310 140L316 141.4L322 142.7L328 144L334 145.2L340 142.6L346 143.8L352 141.2L358 142.4L364 140L370 137.7L376 138.9L382 140L388 141.1L394 142.1L400 140L406 141L412 142L418 143L424 141L430 139L436 137.1L442 135.3L448 133.5L454 131.8L460 132.8L466 133.8L472 134.8L478 133.1L484 134.1L490 132.5L496 133.4L502 134.3L508 135.2L514 133.7L520 134.5L526 135.4L532 133.9L538 132.5L544 133.3L550 134.1" style="fill:none;stroke:var(--blue);stroke-width:1.6"/><path d="M70 110L76 140L82 155L88 164L94 170L100 174.3L106 177.5L112 180L118 182L124 183.6L130 185L136 186.2L142 187.1L148 188L154 188.8L160 189.4L166 190L172 190.5L178 191L184 191.4L190 191.8L196 192.2L202 192.5L208 192.8L214 193.1L220 193.3L226 193.6L232 193.8L238 194L244 194.2L250 194.4L256 194.5L262 194.7L268 194.9L274 195L280 195.1L286 195.3L292 195.4L298 195.5L304 195.6L310 195.7L316 195.8L322 195.9L328 196L334 196.1L340 196.2L346 196.3L352 196.3L358 196.4L364 196.5L370 196.5L376 196.6L382 196.7L388 196.7L394 196.8L400 196.8L406 196.9L412 196.9L418 197L424 197L430 197.1L436 197.1L442 197.2L448 197.2L454 197.3L460 197.3L466 197.4L472 197.4L478 197.4L484 197.5L490 197.5L496 197.5L502 197.6L508 197.6L514 197.6L520 197.7L526 197.7L532 197.7L538 197.8L544 195.6L550 195.6" style="fill:none;stroke:var(--red);stroke-width:1.6"/><path d="M70 110L76 80L82 65L88 56L94 80L100 71.4L106 65L112 80L118 74L124 69.1L130 65L136 61.5L142 58.6L148 56L154 53.8L160 51.8L166 50L172 48.4L178 56L184 62.9L190 60.9L196 59.1L202 65L208 63.2L214 61.5L220 60L226 58.6L232 57.2L238 56L244 60.6L250 59.4L256 63.6L262 67.6L268 71.4L274 75L280 78.4L286 81.6L292 80L298 78.5L304 81.5L310 80L316 78.6L322 81.4L328 84L334 86.5L340 85.1L346 87.5L352 86.1L358 88.4L364 90.6L370 89.2L376 87.9L382 86.7L388 88.7L394 87.5L400 86.3L406 85.2L412 84.1L418 83L424 82L430 83.9L436 82.9L442 84.7L448 86.5L454 85.5L460 87.2L466 88.8L472 87.8L478 86.9L484 88.5L490 87.5L496 86.6L502 88.1L508 89.6L514 88.7L520 87.8L526 86.9L532 88.4L538 87.5L544 86.7L550 85.9" style="fill:none;stroke:var(--green);stroke-width:1.6"/>
<path d="M70 110L76 109.6L82 109.4L88 109.3L94 109.1L100 109.1L106 108.9L112 108.7L118 108.9L124 109L130 109L136 109L142 109L148 108.8L154 108.9L160 108.8L166 108.7L172 108.8L178 108.8L184 108.8L190 108.7L196 108.7L202 108.7L208 108.7L214 108.7L220 108.7L226 108.7L232 108.7L238 108.7L244 108.6L250 108.6L256 108.6L262 108.5L268 108.5L274 108.6L280 108.6L286 108.6L292 108.5L298 108.6L304 108.6L310 108.6L316 108.6L322 108.6L328 108.6L334 108.6L340 108.6L346 108.6L352 108.6L358 108.6L364 108.6L370 108.5L376 108.6L382 108.6L388 108.6L394 108.6L400 108.6L406 108.6L412 108.6L418 108.6L424 108.6L430 108.6L436 108.6L442 108.6L448 108.6L454 108.6L460 108.6L466 108.6L472 108.6L478 108.6L484 108.6L490 108.6L496 108.6L502 108.6L508 108.6L514 108.6L520 108.6L526 108.7L532 108.7L538 108.7L544 108.7L550 108.7" style="fill:none;stroke:var(--muted);stroke-width:3" stroke-dasharray="7 5"/>
<text x="550" y="100.7" text-anchor="end" font-size="12" font-weight="600">average of 3,000 paths</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Each path is one possible future for your belief. Individually they wander a lot. On average they go nowhere. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/04_martingale_polya.py">See the code</a></figcaption>
</figure>

Some paths end up near 20%, some near 80%, a few near the edges. Each one looks like it's "going somewhere". But the dashed line, the average over 3,000 simulated futures, stays glued to 50%. That's the martingale property. Before you see the flips, you have no idea which coloured line is yours, so you can't plan to end up anywhere in particular.

(Technically this simulation is a Pólya urn: start with one red and one blue ball, draw one at random, put it back with another of the same colour, repeat. It's the same math as updating a uniform prior on a coin's bias. Math people love this little object.)

## Too much movement is a red flag

This idea gets really practical when you flip it around. If someone's beliefs swing up and down way more than the actual information justifies, something is off.

Economists Ned Augenblick and Matthew Rabin made this precise in a 2021 paper. Roughly: if you start at belief $\pi_0$ and end up knowing the answer, the total amount of squared movement in your beliefs along the way should, on average, equal $\pi_0(1-\pi_0)$, the amount of uncertainty you started with. Move a lot more than that and you're overreacting to noise. Move a lot less and you're underreacting.

They checked this on betting markets for sports and found too much movement, people overreacting to each new bit of news. I think about this every time I'm doom-scrolling during some news event and my opinion flips three times in an evening. If I'm moving that much, I probably wasn't calibrated at any point.

## Absence of evidence is evidence of absence (but small)

Here's one consequence that clears up a lot of confused arguments.

If seeing something would make you more confident, then *not* seeing it has to make you less confident. You can't have it both ways. The equation forces it.

"Absence of evidence is not evidence of absence" is a popular saying, and it's wrong, or at least half wrong. Absence of evidence *is* evidence of absence. It's just often weak. If I check the fridge and there's no milk visible, that's strong evidence there's no milk, because milk would usually be visible. If I search a forest for an hour and don't see a particular shy bird, that's weak evidence it's not there, because I'd often miss it even if it was. How strong the absence is depends on how likely you were to see the thing if it existed. LR again.

## People try to have it both ways constantly

Once you know this law, you'll catch it being broken all the time.

- **The strategy that wins either way.** "If the project succeeds, my strategy was right. If it fails, the team executed badly." Then the outcome tells you nothing about the strategy, and you shouldn't feel smarter after a success either. You can't bank the upside and refuse the downside.
- **Witch-trial logic.** If she confesses, she's guilty. If she denies it, well, that's just what a witch would say. Any theory that wins on both outcomes isn't being tested at all.
- **The relationship test.** "If he remembers my birthday, he cares. If he forgets, he's just stressed, it doesn't mean anything." Hmm. If remembering would have been evidence, forgetting is evidence too. Maybe small! But not zero.
- **Pundits.** A commentator who explains every market move after the fact, both up and down, with the same theory. If the theory "predicted" both directions, it predicted nothing.

## A test for self-deception

Here's the practical tool, and it's one I actually use.

Before you go looking for information, write down two things:

1. What I'll conclude if it comes back one way.
2. What I'll conclude if it comes back the other way.

If both answers are "I was right", don't bother looking. You've already decided, and you're only shopping for decoration.

I do this before reading reviews of something I already want to buy. It's a bit embarrassing how often I catch myself: "If the reviews are good, great, buy it. If they're bad, eh, people always complain online, buy it." Okay then, Past Me, save the twenty minutes.

And if both answers are genuinely different, good. Then the look is worth something, and you've committed in advance to updating in both directions. Which, it turns out, is the only honest way to look.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/04_martingale_polya.py"><code>04_martingale_polya.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Yudkowsky, E. (2007). Conservation of expected evidence. *LessWrong*.
2. Augenblick, N., and Rabin, M. (2021). Belief movement, uncertainty reduction, and rational updating. *The Quarterly Journal of Economics*, 136(2), 933-985.
3. Williams, D. (1991). *Probability with Martingales*. Cambridge University Press.
4. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
