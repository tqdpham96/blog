[category]: <> (Foundations)
[date]: <> (2025/02/26)
[title]: <> (Transposed Conditionals and the Prosecutor's Fallacy (One in a million is not what you think))
[pandoc]: <> (--mathjax)

Today's post is about a mistake that has put real people in prison. So it's a bit heavier than usual, but I think it's one of the most important ideas in this whole series. Stay with me.

Picture a trial. An expert takes the stand and says: "The chance that a random innocent person would match this DNA sample is one in a million." The jury hears: "There's a one in a million chance he's innocent."

Those two sentences sound almost the same. They are not even close. And the gap between them can be the gap between 99.9999% guilty and about 17% guilty.

## Two different questions

Here's what the expert measured, and here's what the jury actually needs:

$$P(\text{match} \mid \text{innocent}) \quad \neq \quad P(\text{innocent} \mid \text{match})$$

The bar "|" means "given". So the left side is: *given* that someone is innocent, how likely are they to match? Tiny. The right side is: *given* that someone matches, how likely are they to be innocent? That one depends on something the expert didn't mention at all: how many innocent people there are who could have matched.

Statisticians call this swap **transposing the conditional**. In court it has a nicer name, the **prosecutor's fallacy**, from a 1987 paper by William Thompson and Edward Schumann.

## Running the numbers

Say the crime happened in a city where 5 million people could, in principle, have done it, and the DNA match is the *only* evidence. No witnesses, no motive, nothing else. With a one-in-a-million random match rate, you'd expect about 5 innocent people in that city to match by pure chance. Plus the one guilty person. So six matching people, and the suspect is one of them.

$$P(\text{guilty} \mid \text{match}) \approx \frac{1}{1 + 5{,}000{,}000 \times 10^{-6}} = \frac{1}{6} \approx 17\%$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 200" role="img" aria-label="In a city of 5 million, a one in a million match leaves about six matching people, only one of them guilty" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="150" y="10" width="300" height="46" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="300" y="38" text-anchor="middle" font-size="14" font-weight="600">5,000,000 possible people</text>
<line x1="300" y1="56" x2="300" y2="84" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="310" y="75" text-anchor="start" font-size="12" font-weight="400">match rate: 1 in a million</text>
<circle cx="175" cy="120" r="16" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<circle cx="225" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="275" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="325" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="375" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<circle cx="425" cy="120" r="16" style="fill:var(--bg);stroke:var(--blue);stroke-width:2"/>
<text x="175" y="160" text-anchor="middle" font-size="12" font-weight="400">guilty</text>
<text x="325" y="160" text-anchor="middle" font-size="12" font-weight="400">5 innocent people who match by chance</text>
<text x="300" y="188" text-anchor="middle" font-size="14" font-weight="600">1 guilty out of 6 matches: about 17%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">With no other evidence, a one-in-a-million match in a big city is nowhere near proof.</figcaption>
</figure>

Here's the same thing as a picture of the two questions side by side:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Two bars: among innocent people almost nobody matches, but among people who match, five out of six are innocent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="20" y="30" text-anchor="start" font-size="13" font-weight="600">Question 1: of all innocent people, how many match?</text>
<rect x="20" y="44" width="540" height="30" rx="2" style="fill:var(--blue)" opacity="0.85"/>
<rect x="556" y="44" width="4" height="30" rx="2" style="fill:var(--red)"/>
<text x="20" y="92" text-anchor="start" font-size="12" font-weight="400">5 out of about 5,000,000. One in a million. This is what the lab measures.</text>
<text x="20" y="132" text-anchor="start" font-size="13" font-weight="600">Question 2: of all people who match, how many are innocent?</text>
<rect x="20" y="146" width="450" height="30" rx="2" style="fill:var(--blue)" opacity="0.85"/>
<rect x="470" y="146" width="90" height="30" rx="2" style="fill:var(--red)"/>
<line x1="110" y1="146" x2="110" y2="176" style="stroke:var(--bg);stroke-width:2"/><line x1="200" y1="146" x2="200" y2="176" style="stroke:var(--bg);stroke-width:2"/><line x1="290" y1="146" x2="290" y2="176" style="stroke:var(--bg);stroke-width:2"/><line x1="380" y1="146" x2="380" y2="176" style="stroke:var(--bg);stroke-width:2"/><line x1="470" y1="146" x2="470" y2="176" style="stroke:var(--bg);stroke-width:2"/>
<text x="245" y="166" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--bg)">5 innocent</text>
<text x="515" y="166" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--bg)">1 guilty</text>
<text x="20" y="196" text-anchor="start" font-size="12" font-weight="400">5 out of 6, about 83%. This is what the jury needs to know.</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same facts, two different questions. Swapping them is the prosecutor’s fallacy.</figcaption>
</figure>

In odds form, which we met two posts ago, it's even cleaner. The match has a likelihood ratio of one million. The prior odds that this particular person is guilty, before the DNA, with no other evidence, are about 1 to 5 million. Multiply:

$$\text{posterior odds} = 10^{6} \times \frac{1}{5 \times 10^{6}} = \frac{1}{5}$$

One to five, so one in six. Same answer.

## The opposite mistake: the defense attorney's fallacy

Now, before you conclude "DNA evidence is useless", hold on. Thompson and Schumann also described the mirror-image error, which they called the **defense attorney's fallacy**. The defense says: "There are five other people in this city who match. So the match only means a 1 in 6 chance. It's basically irrelevant!"

That's also wrong. The match took this person from 1 in 5 million to 1 in 6. That's a *massive* jump, a likelihood ratio of a million. In real cases there's almost never zero other evidence. Suppose the suspect was also seen near the scene, and that alone makes him, say, one of about 1,000 plausible people. Prior odds of 1 to 1,000. Now multiply by the DNA's million:

$$10^{6} \times \frac{1}{1000} = 1000 \text{ to } 1$$

That's 99.9%. The DNA evidence is incredibly strong. It just isn't strong *alone* in a city of millions. Both fallacies make the same underlying mistake: talking about the evidence without talking about the prior.

## It really happened: Sally Clark

In 1999 in England, a solicitor named Sally Clark was convicted of murdering her two baby sons, who had died suddenly weeks apart. A paediatrician, Sir Roy Meadow, told the jury that the chance of two cot deaths (sudden infant death syndrome) in an affluent non-smoking family like hers was about 1 in 73 million.

There were two huge problems with that number.

**Problem one: independence.** He got it by taking a figure of about 1 in 8,500 for one cot death and squaring it, as if the two deaths were independent coin flips. But cot deaths can share genetic and environmental causes. If one child died that way, a sibling's risk is plausibly much higher than average. You can't just square it.

**Problem two: the transposed conditional.** Even if 1 in 73 million had been correct, it's $P(\text{two deaths} \mid \text{innocent})$. The jury needed $P(\text{innocent} \mid \text{two deaths})$. And double murder of babies by a mother is *also* extraordinarily rare. The real question is: given that two babies in one family died suddenly, which rare explanation is less rare? The mathematician Ray Hill later analyzed exactly this comparison and concluded that, for a family like hers, a second natural death was actually more likely than a double murder.

The Royal Statistical Society took the unusual step of issuing a public statement in 2001 saying the figure had no statistical basis and warning about this exact fallacy. Sally Clark's conviction was overturned on appeal in 2003, after she had spent over three years in prison. She died in 2007. I can't read about this case without feeling a bit sick. A conditional probability written the wrong way round contributed to destroying a family.

## Science does it too: p-values

This isn't just a courtroom thing. It's also probably the most common misreading of statistics in science.

A p-value is roughly $P(\text{data this extreme} \mid \text{no real effect})$. People constantly read it as $P(\text{no real effect} \mid \text{data})$. "p = 0.05, so there's a 5% chance the finding is false." Nope. That's transposed.

In 2005, John Ioannidis published a famous paper with the title *Why Most Published Research Findings Are False*, and the core of it is just Bayes' theorem. If $R$ is the prior odds that a tested hypothesis is true, $\alpha$ is the false positive rate (often 0.05) and $1-\beta$ is the study's power, then the chance that a "significant" finding is real is:

$$\text{PPV} = \frac{(1-\beta)\,R}{(1-\beta)\,R + \alpha}$$

Look familiar? It's the medical-test formula from the very first post wearing a lab coat. If a field tests ideas where 1 in 10 is true ($R = 1/9$, roughly) with 80% power, about 64% of significant results are real. If it's a field full of long shots, where 1 in 100 ideas is true, it drops to around 14%. Most "discoveries" would be false alarms, even with everyone doing the statistics correctly. Base rates again.

## You do this too (so do I)

The courtroom version is dramatic, but the everyday version has the exact same shape:

- "Most successful founders dropped out of college" (debatable, but suppose it's true) does not mean "most dropouts become successful founders". Not even close. There are a lot of dropouts.
- "Almost everyone with this illness has headaches" does not mean "almost everyone with headaches has this illness". Thank goodness. Please, if you take one thing from this post into your next symptom search online, take this.
- "Liars often avoid eye contact" (even if true) does not mean "people who avoid eye contact are often lying". Shy people, tired people, people from cultures where direct eye contact is rude, all avoid eye contact.
- "Most car accidents happen close to home" does not mean home is dangerous. Most *driving* happens close to home.
- "Most people in this hospital ward are sick" does not mean hospitals make you sick. (Well. Mostly not.)

Every time, someone flipped the conditional and forgot how big the innocent, healthy, boring group is.

## How to catch it

Here's my little mental routine. Whenever I hear a statistic of the form "X is very likely given Y" or "X is very unlikely given Y", I do three things:

1. **Say out loud which way the bar goes.** "That's the probability of the evidence given the explanation, not the other way around."
2. **Ask how big the other group is.** How many innocent people, healthy people, non-founders, non-liars are out there who could also produce this evidence?
3. **Ask about the competing explanation.** If the evidence is rare under my story, is it also rare under the other story? Rare evidence only matters if it's rarer under one explanation than the other.

That third question is what the Sally Clark jury needed. Two deaths are rare under innocence. They're also rare under guilt. The question was always which was *less* rare.

## Habit

When you hear "the chance of seeing this if X is false is tiny", say back to yourself: "Okay. And how many not-X cases are out there?" If that number is huge, tiny times huge can still be a crowd.

**References**

1. Thompson, W. C., and Schumann, E. L. (1987). Interpretation of statistical evidence in criminal trials: The prosecutor's fallacy and the defense attorney's fallacy. *Law and Human Behavior*, 11(3), 167-187.
2. Royal Statistical Society (2001). Statement regarding statistical issues in the Sally Clark case. News release, 23 October 2001.
3. Hill, R. (2004). Multiple sudden infant deaths: Coincidence or beyond coincidence? *Paediatric and Perinatal Epidemiology*, 18(5), 320-326.
4. Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLoS Medicine*, 2(8), e124.
5. Aitken, C. G. G., and Taroni, F. (2004). *Statistics and the Evaluation of Evidence for Forensic Scientists* (2nd ed.). Wiley.
