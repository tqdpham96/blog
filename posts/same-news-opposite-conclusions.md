[category]: <> (Mindset)
[date]: <> (2026/09/22)
[title]: <> (Same news, opposite conclusions)
[pandoc]: <> (--mathjax)

Two people read the same article. One comes away more convinced, the other *less* convinced. And both think the other one is being irrational.

I used to think that too: at least one of them must be bad at thinking. Then I read chapter 5 of Jaynes, and it turns out two perfectly logical people can do exactly this. I found that both comforting and a little bit scary.

## How it happens

Remember, evidence is never "X is true". It's "*this source says* X is true". So the likelihood ratio depends on what you think of the source:

$$\mathrm{LR} = \frac{P(\text{source says X} \mid \text{X true})}{P(\text{source says X} \mid \text{X false})}$$

Alice thinks the source is reliable: it mostly says X when X is true. For her, the LR is maybe 4.

Bob thinks the source has an agenda. In his view, it pushes X hardest exactly when the case for X is weak. For him, the LR is below 1, say 1/2.

Both start at 50%. Both read the same headline.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 210" role="img" aria-label="Alice and Bob both start at 50 percent. After the same report Alice goes to 80 percent and Bob goes to 33 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="215" y="78" width="170" height="54" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="300" y="102" text-anchor="middle" font-size="14" font-weight="600">Source says: X</text><text x="300" y="120" text-anchor="middle" font-size="12" font-weight="400">the same report</text>
<rect x="20" y="15" width="150" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="95" y="37" text-anchor="middle" font-size="14" font-weight="600">Alice: 50%</text><text x="95" y="55" text-anchor="middle" font-size="12" font-weight="400">trusts the source</text>
<rect x="20" y="145" width="150" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="95" y="167" text-anchor="middle" font-size="14" font-weight="600">Bob: 50%</text><text x="95" y="185" text-anchor="middle" font-size="12" font-weight="400">distrusts it</text>
<line x1="170" y1="40" x2="300" y2="76" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="170" y1="170" x2="300" y2="134" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="385" y1="95" x2="440" y2="45" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="385" y1="115" x2="440" y2="165" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="445" y="15" width="140" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="515" y="37" text-anchor="middle" font-size="14" font-weight="600">Alice: 80%</text><text x="515" y="55" text-anchor="middle" font-size="12" font-weight="400">LR = 4</text>
<rect x="445" y="145" width="140" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="515" y="167" text-anchor="middle" font-size="14" font-weight="600">Bob: 33%</text><text x="515" y="185" text-anchor="middle" font-size="12" font-weight="400">LR = 1/2</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Nobody made a math error. They disagree about the source, and that turns into disagreement about the world.</figcaption>
</figure>

Alice goes to 80%. Bob goes to 33%. The same evidence pushed them *apart*. And if the source keeps publishing, they keep drifting further apart, each one correctly applying Bayes at every step.

## So is everything relative? No

A couple of things keep this from becoming "everyone's entitled to their own truth".

**First**, trust in a source is itself a belief, and it can be tested. Did the source's past claims hold up? You can keep score on sources the same way you keep score on yourself. Alice and Bob can't both be right about the source.

**Second**, there's a famous theorem by Robert Aumann from 1976. Roughly: if two people start from the same prior, reason correctly, and each fully knows the other's current opinion (and knows that the other knows, and so on), they *cannot* agree to disagree. Their opinions have to meet.

In real life the conditions never fully hold. But I take a softer lesson from it: the fact that a smart, honest person disagrees with me is *evidence*. It should move me, at least a little. If it moves me zero, then I'm quietly assuming they're stupid or dishonest, and I should check whether I really believe that.

## What I try to do now

- **Argue about the source, not the conclusion.** When a disagreement goes nowhere, it's usually because we trust different things. "Why do you believe that outlet?" is a much better conversation than round five of the same fight.
- **Ask what they've seen that I haven't.** People mostly disagree because they have different evidence, not different brains.
- **Ask what would change each of our minds.** If either answer is "nothing", that's Cromwell's rule being broken, and you can stop early and save the evening.
- **Notice when my distrust is too convenient.** If I only ever distrust sources that say things I don't like... yeah.

This applies at home just as much as in politics. A lot of couple arguments are really "I trust my memory of what was said, you trust yours".

## Habit

Next time someone's conclusion seems crazy to you, don't ask "how can they believe that?" as a complaint. Ask it as an actual question: with which priors and which trusted sources would a reasonable person end up there? You'll often find the real disagreement sits one level down.

**References**

1. Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*, chapter 5. Cambridge University Press.
2. Aumann, R. J. (1976). Agreeing to disagree. *The Annals of Statistics*, 4(6), 1236-1239.
