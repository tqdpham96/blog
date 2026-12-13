[category]: <> (Probability)
[date]: <> (2025/12/19)
[title]: <> (Markov Chains, Transition Matrices and Stationary Distributions (Where you end up depends on where you are))
[pandoc]: <> (--mathjax)

Hey, new section of the series! Up to now, the things we were trying to learn sat still: a disease you have or don't, a coin with some fixed bias, a school with some true quality. But a lot of life isn't like that. It moves. Moods change, markets change, habits change. The Kalman filter in the last post was our first taste of beliefs about something moving.

The next few posts are about the single most useful model of "things that move": the **Markov chain**. It's also secretly the engine behind two of the most important tools in modern Bayesian statistics, which we'll get to soon. But first, let's just get comfortable with it, using something everyone has: good weeks and bad weeks.

## Weeks have moods

Think about your last few months. Roughly, each week was one of three kinds:

- **Productive**: things got done, you felt good.
- **Okay**: fine, nothing special.
- **Slump**: low energy, stuff piling up.

And weeks aren't random. A productive week tends to be followed by another productive week (momentum). A slump tends to drag on. Let's say, from looking at your own life, the chances of what next week looks like, given this week, are:

| This week | Next: Productive | Next: Okay | Next: Slump |
|---|---|---|---|
| Productive | 0.6 | 0.3 | 0.1 |
| Okay | 0.3 | 0.5 | 0.2 |
| Slump | 0.1 | 0.4 | 0.5 |

Each row adds up to 1. As a picture:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 362" role="img" aria-label="A three-state Markov chain: productive, okay and slump weeks, with arrows showing the probability of moving between them" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<path d="M114 68 C84 6 176 6 146 66" marker-end="url(#ah)" style="fill:none;stroke:var(--muted);stroke-width:1.5"/><text x="130" y="10" text-anchor="middle" font-size="12" font-weight="600">stay: 0.6</text>
<path d="M454 68 C424 6 516 6 486 66" marker-end="url(#ah)" style="fill:none;stroke:var(--muted);stroke-width:1.5"/><text x="470" y="10" text-anchor="middle" font-size="12" font-weight="600">stay: 0.5</text>
<path d="M284 282 C254 344 346 344 316 284" marker-end="url(#ah)" style="fill:none;stroke:var(--muted);stroke-width:1.5"/><text x="300" y="350" text-anchor="middle" font-size="12" font-weight="600">stay: 0.5</text>
<line x1="170" y1="109" x2="428" y2="109" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="284.0" y="114.0" width="30" height="18" rx="4" style="fill:var(--bg)"/><text x="299" y="128" text-anchor="middle" font-size="12" font-weight="600">0.3</text>
<line x1="430" y1="91" x2="172" y2="91" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="286.0" y="66.0" width="30" height="18" rx="4" style="fill:var(--bg)"/><text x="301" y="80" text-anchor="middle" font-size="12" font-weight="600">0.3</text>
<line x1="434.1" y1="119.7" x2="325.5" y2="215.5" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="354.9" y="146.3" width="30" height="18" rx="4" style="fill:var(--bg)"/><text x="369.9" y="160.3" text-anchor="middle" font-size="12" font-weight="600">0.2</text>
<line x1="335.9" y1="230.3" x2="444.5" y2="134.5" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="385.1" y="183.7" width="30" height="18" rx="4" style="fill:var(--bg)"/><text x="400.1" y="197.7" text-anchor="middle" font-size="12" font-weight="600">0.4</text>
<line x1="276" y1="216.8" x2="167.4" y2="121" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="216.6" y="147.7" width="30" height="18" rx="4" style="fill:var(--bg)"/><text x="231.6" y="161.7" text-anchor="middle" font-size="12" font-weight="600">0.1</text>
<line x1="154" y1="133.2" x2="262.6" y2="229" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/><rect x="183.4" y="182.3" width="30" height="18" rx="4" style="fill:var(--bg)"/><text x="198.4" y="196.3" text-anchor="middle" font-size="12" font-weight="600">0.1</text>
<circle cx="130" cy="100" r="36" style="fill:var(--bg);stroke:var(--green);stroke-width:2"/>
<text x="130" y="105" text-anchor="middle" font-size="13" font-weight="600">Productive</text>
<circle cx="470" cy="100" r="36" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<text x="470" y="105" text-anchor="middle" font-size="13" font-weight="600">Okay</text>
<circle cx="300" cy="250" r="36" style="fill:var(--bg);stroke:var(--red);stroke-width:2"/>
<text x="300" y="255" text-anchor="middle" font-size="13" font-weight="600">Slump</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Each arrow is the chance of moving from one kind of week to another. The numbers leaving each circle add up to 1.</figcaption>
</figure>

## The Markov property

The key assumption, the thing that makes this a **Markov chain**, is that next week depends only on *this* week, not on the whole history:

$$P(X_{t+1} \mid X_t, X_{t-1}, \dots, X_0) = P(X_{t+1} \mid X_t)$$

Is that literally true of your life? Of course not. Maybe three slump weeks in a row are worse than one. But it's a surprisingly good first approximation for a lot of things, and you can always make the "state" richer (for example, "slump, second week in a row") if you need more memory. Andrey Markov introduced these chains in the early 1900s, and one of his first real examples, from 1913, was counting vowels and consonants in Pushkin's novel in verse *Eugene Onegin*: is the next letter a vowel, given that this one is? Brian Hayes wrote a lovely history of this called *First Links in the Markov Chain*.

## The transition matrix

Put the table into a matrix, call it $\mathbf{P}$:

$$\mathbf{P} = \begin{pmatrix} 0.6 & 0.3 & 0.1 \\ 0.3 & 0.5 & 0.2 \\ 0.1 & 0.4 & 0.5 \end{pmatrix}$$

Now, here's the magic. Suppose $\pi_t$ is a row of three numbers: your probabilities of being in each state this week. Then next week's probabilities are just:

$$\pi_{t+1} = \pi_t \, \mathbf{P}$$

And in $k$ weeks:

$$\pi_{t+k} = \pi_t \, \mathbf{P}^k$$

Each step mixes your current belief through the matrix. This is Bayesian-flavoured, by the way: the matrix is a model of how the world moves, and $\pi$ is your belief about where it is. We're doing the "predict" step from the Kalman post, but for categories instead of numbers.

## Where do you end up?

Let's run it. Start in a slump week ($\pi_0 = (0, 0, 1)$), and also start in a productive week ($\pi_0 = (1, 0, 0)$), and track the chance of a slump going forward:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Chance of a slump week over twelve weeks, starting from a productive week and from a slump week; both lines converge to the same long-run value" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="190" x2="540" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="190" x2="80" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="80" y="209" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="156.7" y1="190" x2="156.7" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="156.7" y="209" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="233.3" y1="190" x2="233.3" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="233.3" y="209" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="310" y1="190" x2="310" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="310" y="209" text-anchor="middle" font-size="11" font-weight="400">6</text>
<line x1="386.7" y1="190" x2="386.7" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="386.7" y="209" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="463.3" y1="190" x2="463.3" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="463.3" y="209" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="540" y1="190" x2="540" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="209" text-anchor="middle" font-size="11" font-weight="400">12</text>
<text x="310" y="227" text-anchor="middle" font-size="12" font-weight="400">weeks from now</text>
<line x1="80" y1="20" x2="80" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="190" x2="80" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="194" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="75" y1="105" x2="80" y2="105" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="109" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="0" y="0" transform="translate(36 105) rotate(-90)" text-anchor="middle" font-size="12">chance of a slump week</text>
<line x1="80" y1="150.2" x2="540" y2="150.2" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="6 4"/>
<text x="540" y="142.2" text-anchor="end" font-size="12" font-weight="600">long run: 23%</text>
<path d="M80 190L118.3 173L156.7 161.1L195 155.2L233.3 152.4L271.7 151.2L310 150.6L348.3 150.4L386.7 150.3L425 150.2L463.3 150.2L501.7 150.2L540 150.2" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<path d="M80 20L118.3 105L156.7 132.2L195 142.6L233.3 146.9L271.7 148.8L310 149.6L348.3 149.9L386.7 150.1L425 150.2L463.3 150.2L501.7 150.2L540 150.2" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<circle cx="80" cy="190" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="118.3" cy="173" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="156.7" cy="161.1" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="195" cy="155.2" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="233.3" cy="152.4" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="271.7" cy="151.2" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="310" cy="150.6" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="348.3" cy="150.4" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="386.7" cy="150.3" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="425" cy="150.2" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="463.3" cy="150.2" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="501.7" cy="150.2" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><circle cx="540" cy="150.2" r="3" style="fill:var(--green);stroke:var(--green);stroke-width:2"/>
<circle cx="80" cy="20" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="118.3" cy="105" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="156.7" cy="132.2" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="195" cy="142.6" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="233.3" cy="146.9" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="271.7" cy="148.8" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="310" cy="149.6" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="348.3" cy="149.9" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="386.7" cy="150.1" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="425" cy="150.2" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="463.3" cy="150.2" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="501.7" cy="150.2" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="540" cy="150.2" r="3" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<line x1="330" y1="40" x2="352" y2="40" style="stroke:var(--red);stroke-width:3"/><text x="358" y="44" text-anchor="start" font-size="12" font-weight="400">start in a slump</text><line x1="330" y1="58" x2="352" y2="58" style="stroke:var(--green);stroke-width:3"/><text x="358" y="62" text-anchor="start" font-size="12" font-weight="400">start productive</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Where you start matters for a few weeks. After that, only the transition probabilities matter. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/13_markov_chain.py">See the code</a></figcaption>
</figure>

Two very different starting points, and after about five or six weeks they've basically merged. Your chance of a slump settles at about 23%, no matter where you started.

That long-run distribution is called the **stationary distribution**, $\pi^*$. It's the distribution that the matrix leaves unchanged:

$$\pi^* = \pi^* \, \mathbf{P}$$

For our matrix it works out to roughly 36% productive, 40% okay and 23% slump. If these numbers were really your life, that's the fraction of weeks you'd spend in each state over a long time. Not because of any single week, but because of the *transitions*.

How fast does the starting point get forgotten? That's controlled by the second-largest eigenvalue of the matrix, $\lambda_2$. The gap from the stationary distribution shrinks roughly like $|\lambda_2|^t$. For this matrix, $|\lambda_2|$ is about 0.44, so each week the "memory" of where you started shrinks to roughly 44% of what it was. Big $\lambda_2$ (close to 1) means a sticky system that takes ages to forget. Small means it mixes fast.

## The lesson: change transitions, not states

Here's the part that actually changed how I think about habits.

Suppose you found one small trick that helps you climb out of a slump faster. Say the chance of a slump continuing drops from 50% to 30%, and that extra 20% goes to "okay" instead. You only changed one number in the bottom row. Recompute the stationary distribution:

- Before: about 36% productive, 23% slump.
- After: about 38% productive, 18% slump.

One tweak in how you *recover*, and the long-run share of slump weeks drops from 23% to 18%. That's the power of thinking in transitions. A great week is nice, but it's one state. It doesn't change your long-run average at all. What changes your long-run average is changing the **probabilities of moving between states**: how quickly you recover, how sticky the good states are.

So when I want to improve something long-term now (fitness, mood, a team's performance), I try to ask *"what's the transition I want to change?"* and not *"how do I have a great week?"*. Things like: what's my reliable move out of a bad day? What makes a good streak more likely to continue?

## Absorbing states: the traps

Some Markov chains have states you can never leave, called **absorbing states**. Once you're in, the probability of staying is 1.

The classic example is the **gambler's ruin**: a gambler betting repeatedly against a casino with a small house edge. Each bet is a step up or down. Zero money is absorbing: game over. A famous result says that if you keep playing a game with even a slightly negative expected value against an opponent with much deeper pockets, you will be ruined with probability approaching 1. Not maybe. Almost surely, eventually.

Real-life absorbing states, or nearly absorbing ones, are worth thinking about carefully: debt that grows faster than income, addictions, some health conditions, burning a bridge with someone. The math says that if there's any path into an absorbing state and you keep walking long enough, you'll eventually fall in. So the rational move is to give a lot of weight to avoiding paths that lead there, even if each step looks small.

## PageRank: a Markov chain that made billions

Here's a nice tech example. In 1998, Sergey Brin and Larry Page described the original idea behind Google's ranking. Imagine a "random surfer" who clicks links at random, and occasionally jumps to a random page. That's a Markov chain where the states are web pages. The importance of a page, its PageRank, is just its probability in the stationary distribution. Pages that lots of important pages link to get visited a lot by the random surfer in the long run.

I like this example because it shows the stationary distribution as a measure of "where things flow to". You can ask the same question about anything: where does your attention flow to in a typical day? Where does money flow to in your budget? Where do conversations drift to with a particular friend?

## Why this matters for the rest of the series

Markov chains are going to come back twice, in two very different roles:

1. **As a model of hidden changes in the world.** Next post: what if you can't see the state directly? Like a friend's mood, or the state of the economy. That's a Hidden Markov Model.
2. **As a computational tool.** In the post after that, we'll use a Markov chain on purpose to *explore* a probability distribution that's too complicated to compute. That's MCMC, and it's how almost all serious Bayesian statistics is done today.

## Habit

Next time you're trying to improve something that has good and bad stretches, don't just try to have a good day. Draw the little circles and arrows. Ask: which arrow do I want to make thicker, and which one thinner? Then work on that one arrow.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/13_markov_chain.py"><code>13_markov_chain.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Hayes, B. (2013). First links in the Markov chain. *American Scientist*, 101(2), 92-97.
2. Norris, J. R. (1997). *Markov Chains*. Cambridge University Press.
3. Grinstead, C. M., and Snell, J. L. (1997). *Introduction to Probability* (2nd ed.), chapter 11. American Mathematical Society.
4. Brin, S., and Page, L. (1998). The anatomy of a large-scale hypertextual web search engine. *Computer Networks and ISDN Systems*, 30(1-7), 107-117.
