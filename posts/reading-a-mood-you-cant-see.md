[category]: <> (Probability)
[date]: <> (2026/01/27)
[title]: <> (Hidden Markov Models and the Forward Algorithm (Reading a mood you can not see))
[pandoc]: <> (--mathjax)

Last post, the states of our Markov chain were visible. You know whether you had a productive week. But very often the state you care about is hidden, and all you get is indirect clues.

Is my friend going through a stressful patch, or is she just busy? Is the economy sliding into a recession, or is this just a noisy quarter? Is my energy actually declining, or am I just tired today? You never see the mood, the recession or the energy directly. You see messages, numbers and how you feel at 3pm.

This is exactly the situation that **Hidden Markov Models** (HMMs) were built for. They combine the two big ideas of this series so far: Bayes' rule for reasoning from evidence back to causes, and Markov chains for things that change over time. And the algorithm that does it is so elegant that I still enjoy running it by hand.

## The setup

An HMM has two layers:

1. **A hidden state that follows a Markov chain.** Let's say a friend's mood is either *Good* or *Stressed*, day to day. Moods are sticky: a good day is followed by another good day 85% of the time, and a stressed day is followed by another stressed day 75% of the time.
2. **Observations that depend only on the current hidden state.** You can't see her mood, but you see how she texts. When she's in a good mood, 20% of her replies are short and clipped. When she's stressed, 70% are.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 220" role="img" aria-label="A hidden Markov model drawn as a chain of hidden mood states, each producing an observed message below it" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="20" y="52" text-anchor="start" font-size="12" font-weight="600">hidden mood</text>
<text x="20" y="168" text-anchor="start" font-size="12" font-weight="600">what you see</text>
<circle cx="180" cy="48" r="22" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/><text x="180" y="53" text-anchor="middle" font-size="12" font-weight="600">?</text><line x1="180" y1="72" x2="180" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="138" y="130" width="84" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="180" y="155" text-anchor="middle" font-size="14" font-weight="600">normal</text><line x1="204" y1="48" x2="266" y2="48" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><circle cx="290" cy="48" r="22" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/><text x="290" y="53" text-anchor="middle" font-size="12" font-weight="600">?</text><line x1="290" y1="72" x2="290" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="248" y="130" width="84" height="40" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="290" y="155" text-anchor="middle" font-size="14" font-weight="600">short</text><line x1="314" y1="48" x2="376" y2="48" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><circle cx="400" cy="48" r="22" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/><text x="400" y="53" text-anchor="middle" font-size="12" font-weight="600">?</text><line x1="400" y1="72" x2="400" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="358" y="130" width="84" height="40" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="400" y="155" text-anchor="middle" font-size="14" font-weight="600">short</text><line x1="424" y1="48" x2="486" y2="48" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><circle cx="510" cy="48" r="22" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/><text x="510" y="53" text-anchor="middle" font-size="12" font-weight="600">?</text><line x1="510" y1="72" x2="510" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="468" y="130" width="84" height="40" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="510" y="155" text-anchor="middle" font-size="14" font-weight="600">normal</text>
<text x="565" y="52" text-anchor="middle" font-size="14" font-weight="600">...</text>
<text x="345" y="208" text-anchor="middle" font-size="12" font-weight="400">Arrows across: moods tend to persist. Arrows down: a mood changes how someone texts.</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The states are hidden. You only see the bottom row, and you reason back up to the top.</figcaption>
</figure>

In symbols, the hidden states $z_t$ follow transition probabilities $a_{ij} = P(z_{t+1} = j \mid z_t = i)$, and each observation $o_t$ comes from an emission probability $b_j(o) = P(o_t = o \mid z_t = j)$. For our example:

$$A = \begin{pmatrix} 0.85 & 0.15 \\ 0.25 & 0.75 \end{pmatrix} \qquad\qquad b_{\text{Good}}(\text{short}) = 0.2, \quad b_{\text{Stressed}}(\text{short}) = 0.7$$

## The forward algorithm: predict, then update

Here's the question we want to answer every day: given all the messages so far, what's the chance she's stressed *today*? This is called **filtering**.

The algorithm has the same two steps as the Kalman filter. Honestly, it *is* a Kalman filter, just for a hidden state that's a category instead of a number.

**Predict.** Take yesterday's belief and push it through the transition matrix. Moods can change overnight, so your belief drifts toward the long-run average:

$$P(z_t = j \mid o_{1:t-1}) = \sum_i P(z_{t-1} = i \mid o_{1:t-1})\,a_{ij}$$

**Update.** Today's message arrives. Multiply by how likely that message is under each mood, then rescale so it adds to 1. That's just Bayes' rule, exactly like the first post of this series:

$$P(z_t = j \mid o_{1:t}) \propto b_j(o_t)\; P(z_t = j \mid o_{1:t-1})$$

That's it. You carry forward a small vector of probabilities (here just two numbers) and update it each day. Computer scientists usually write the unnormalized version as $\alpha_t(j)$, so the recursion is

$$\alpha_t(j) = b_j(o_t)\sum_i \alpha_{t-1}(i)\,a_{ij}$$

and it's called the **forward algorithm**. It's cheap: for $N$ hidden states and $T$ days it takes about $N^2 T$ operations, instead of considering all $N^T$ possible mood histories. For our two moods over a year, that's around 1,500 steps instead of a number with 110 digits.

## Fourteen days of messages

Let's run it. Before any messages, I'll start from the long-run average of the mood chain, which works out to about 62% Good and 38% Stressed. Here are 14 days of replies and what the filter believes each day:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Over fourteen days, the filtered and smoothed chance that the hidden mood is stressed, with short and normal messages marked along the bottom" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="15" x2="70" y2="165" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="165" x2="70" y2="165" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="169" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="65" y1="90" x2="70" y2="90" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="94" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="65" y1="15" x2="70" y2="15" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="19" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(26 90) rotate(-90)" text-anchor="middle" font-size="12">chance: stressed</text>
<line x1="70" y1="165" x2="550" y2="165" style="stroke:var(--muted);stroke-width:1.5"/>
<path d="M70 137.4L106.9 147.5L143.8 90.5L180.8 130L217.7 76.7L254.6 48L291.5 37.5L328.5 101.8L365.4 59.6L402.3 41.5L439.2 104.4L476.2 135.7L513.1 147L550 150.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M70 139.7L106.9 130.8L143.8 85.6L180.8 89.7L217.7 44.1L254.6 33.4L291.5 38.9L328.5 70.1L365.4 52.4L402.3 65.2L439.2 130.7L476.2 149.7L513.1 153.9L550 150.5" style="fill:none;stroke:var(--yellow);stroke-width:2.5" stroke-dasharray="7 4"/>
<circle cx="70" cy="137.4" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="106.9" cy="147.5" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="143.8" cy="90.5" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="180.8" cy="130" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="217.7" cy="76.7" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="254.6" cy="48" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="291.5" cy="37.5" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="328.5" cy="101.8" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="365.4" cy="59.6" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="402.3" cy="41.5" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="439.2" cy="104.4" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="476.2" cy="135.7" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="513.1" cy="147" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="550" cy="150.5" r="3.5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<rect x="61" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="70" y="203" text-anchor="middle" font-size="11" font-weight="400">1</text><rect x="97.9" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="106.9" y="203" text-anchor="middle" font-size="11" font-weight="400">2</text><rect x="134.8" y="175" width="18" height="12" rx="2" style="fill:var(--red)"/><text x="143.8" y="203" text-anchor="middle" font-size="11" font-weight="400">3</text><rect x="171.8" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="180.8" y="203" text-anchor="middle" font-size="11" font-weight="400">4</text><rect x="208.7" y="175" width="18" height="12" rx="2" style="fill:var(--red)"/><text x="217.7" y="203" text-anchor="middle" font-size="11" font-weight="400">5</text><rect x="245.6" y="175" width="18" height="12" rx="2" style="fill:var(--red)"/><text x="254.6" y="203" text-anchor="middle" font-size="11" font-weight="400">6</text><rect x="282.5" y="175" width="18" height="12" rx="2" style="fill:var(--red)"/><text x="291.5" y="203" text-anchor="middle" font-size="11" font-weight="400">7</text><rect x="319.5" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="328.5" y="203" text-anchor="middle" font-size="11" font-weight="400">8</text><rect x="356.4" y="175" width="18" height="12" rx="2" style="fill:var(--red)"/><text x="365.4" y="203" text-anchor="middle" font-size="11" font-weight="400">9</text><rect x="393.3" y="175" width="18" height="12" rx="2" style="fill:var(--red)"/><text x="402.3" y="203" text-anchor="middle" font-size="11" font-weight="400">10</text><rect x="430.2" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="439.2" y="203" text-anchor="middle" font-size="11" font-weight="400">11</text><rect x="467.2" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="476.2" y="203" text-anchor="middle" font-size="11" font-weight="400">12</text><rect x="504.1" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="513.1" y="203" text-anchor="middle" font-size="11" font-weight="400">13</text><rect x="541" y="175" width="18" height="12" rx="2" style="fill:var(--green)"/><text x="550" y="203" text-anchor="middle" font-size="11" font-weight="400">14</text>
<text x="62" y="185" text-anchor="end" font-size="11" font-weight="400">message</text>
<text x="62" y="203" text-anchor="end" font-size="11" font-weight="400">day</text>
<line x1="80" y1="231" x2="102" y2="231" style="stroke:var(--blue);stroke-width:3"/><text x="108" y="235" text-anchor="start" font-size="12" font-weight="400">filtered (what you knew that day)</text><line x1="80" y1="249" x2="102" y2="249" style="stroke:var(--yellow);stroke-width:3" stroke-dasharray="7 4"/><text x="108" y="253" text-anchor="start" font-size="12" font-weight="400">smoothed (with hindsight)</text>
<line x1="360" y1="231" x2="382" y2="231" style="stroke:var(--red);stroke-width:3"/><text x="388" y="235" text-anchor="start" font-size="12" font-weight="400">short reply</text><line x1="360" y1="249" x2="382" y2="249" style="stroke:var(--green);stroke-width:3"/><text x="388" y="253" text-anchor="start" font-size="12" font-weight="400">normal reply</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A single reply nudges the estimate up or down. A run of short ones pushes it high. Hindsight (dashed) revises earlier days too. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/14_hmm_forward_backward.py">See the code</a></figcaption>
</figure>

A few things I find really nice in this picture:

- **One reply moves you, but doesn't settle it.** On day 3, the first short reply arrives, and the chance she's stressed jumps from 12% to about 50%. Then a normal reply on day 4 pulls it right back to about 23%. A short message can just be a short message. Moods are sticky, and the prior pulls you back toward normal.
- **A run of them does.** By day 7, after three short replies in a row, it's up to about 85%. Now it's worth checking in on her.
- **It comes back down gradually.** After the short replies stop, the estimate falls, but not instantly, because stressed moods tend to persist. By day 14 it's back to about 10%.

That's exactly the kind of judgment I'd want a thoughtful friend to make. Don't panic over one text. Do notice a pattern. Don't assume everything's fine the moment one normal message arrives.

## Hindsight: smoothing

The blue line is what you knew *on each day*. But once you've seen the whole two weeks, you can go back and revise your beliefs about the past. That's called **smoothing**, and it uses a second pass that runs backwards in time (the forward-backward algorithm).

The dashed yellow line shows this. Look at day 4: a normal reply sitting between short ones. On the day, the filter relaxed a bit, to about 23%. In hindsight, knowing that days 5 to 7 were all short, the smoothed estimate for day 4 is higher, about 50%. The normal message on day 4 was probably just a good moment within a stressed stretch.

This is the formal version of a very human experience: "Oh, *now* I understand why she was quiet on Tuesday." Later evidence legitimately changes what you should believe about earlier days.

There's also a third question you can ask: what is the single most likely *sequence* of moods? That's answered by the **Viterbi algorithm**, which is like the forward algorithm but with "max" instead of "sum". It's what your phone's speech recognition used to do for years: find the most likely sequence of hidden words behind a noisy sequence of sounds.

## HMMs in the wild

This model is everywhere, which surprised me when I first learned about it.

- **Speech recognition.** Lawrence Rabiner's 1989 tutorial on HMMs is one of the most cited papers in engineering. For decades, speech recognizers were HMMs: hidden states are sounds and words, observations are audio features.
- **Recession detection.** In 1989, economist James Hamilton proposed a regime-switching model where the economy secretly switches between "expansion" and "recession" states, and you only see noisy GDP numbers. It's a hidden Markov model, and versions of it are still used to estimate the probability that we're currently in a recession.
- **Biology.** Gene-finding programs model DNA as hidden "coding" and "non-coding" regions that emit letters.
- **Your own life.** Am I actually burning out, or just tired? Single bad days are noisy observations. A sustained shift in your baseline is a change in hidden state. Filtering, not reacting, is the right mindset.

## The deeper lesson

What I love about HMMs is that they formalize a stance I think is just wise: **the things we care about most are usually hidden, and we see them only through noisy, indirect signals.** People's feelings, the health of a business, the trajectory of a relationship, our own wellbeing.

Two bad habits follow from forgetting this. One is reacting to every single signal as if it were the state ("he took three hours to reply, he must be angry"). The other is never updating at all ("she's always been fine, so she's fine"). The forward algorithm sits in the sweet spot: it carries a belief forward, lets it drift as time passes, and moves it in proportion to how diagnostic each new signal is.

## Habit

When you're trying to read something hidden, like someone's mood or the state of a project, keep a running belief instead of a running reaction. Ask: *how sticky is the hidden state, and how diagnostic is this one signal?* Sticky states plus weak signals means move slowly. And give yourself permission to revise yesterday in the light of today.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/14_hmm_forward_backward.py"><code>14_hmm_forward_backward.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Rabiner, L. R. (1989). A tutorial on hidden Markov models and selected applications in speech recognition. *Proceedings of the IEEE*, 77(2), 257-286.
2. Hamilton, J. D. (1989). A new approach to the economic analysis of nonstationary time series and the business cycle. *Econometrica*, 57(2), 357-384.
3. Jurafsky, D., and Martin, J. H. (2024). *Speech and Language Processing* (3rd ed. draft), appendix on hidden Markov models. Stanford University.
4. Murphy, K. P. (2012). *Machine Learning: A Probabilistic Perspective*, chapter 17. MIT Press.
