[category]: <> (Psychology)
[date]: <> (2026/03/18)
[title]: <> (The Principle of Rhythm, Regression to the Mean and Hedonic Adaptation (The pendulum swings, so stop chasing it))
[pandoc]: <> (--mathjax)

Every team I've worked in has had a version of this story. Someone has a brilliant quarter. They get praised, maybe promoted, held up as an example. The next quarter is merely fine, and people start whispering that success went to their head. Meanwhile someone else has a terrible quarter, gets a stern talk, and the next quarter they bounce back, and the manager quietly concludes that the stern talk worked.

Both conclusions are probably wrong. And a book from 1908 had a strangely good intuition about why.

This is the third and last post in my little Kybalion series. The first gave the book a scorecard, the second dug into Polarity and the anxiety-excitement trick. Today: the **Principle of Rhythm**, which is half statistics and half psychology, and which happens to connect beautifully to the probability posts I wrote on this blog a while ago.

## What the book says

> "Everything flows, out and in; everything has its tides; all things rise and fall; the pendulum-swing manifests in everything; the measure of the swing to the right is the measure of the swing to the left; rhythm compensates."

The book applies this to nations, seasons, and, most usefully, to moods. A burst of elation is followed by a dip. A dark period eventually lifts. Its advice isn't to stop the pendulum (you can't), but to stop being thrown around by it, using what it calls the **Law of Neutralization**: rising "above" the swing, so that you notice it happening without being carried all the way to each extreme.

As a law of the universe, "the swing to the right equals the swing to the left" is false. Plenty of things trend, crash, or stay broken. But as a description of what we *observe* in noisy measurements of people, it captures something real, and the something has a name.

## Regression to the mean

In the 1880s, Francis Galton measured the heights of parents and their adult children. Very tall parents tended to have children who were tall, but less extremely tall. Very short parents had short children, but less extremely short. He called it "regression towards mediocrity". Today we call it **regression to the mean**, and it shows up any time you measure something twice and the two measurements aren't perfectly correlated.

Here's the cleanest way to say it. If your performance on two days has an average $\mu$ and the two days are correlated with coefficient $\rho$ (between 0 and 1), then the best prediction for day 2 given day 1 is

$$\mathbb{E}[X_2 \mid X_1 = x] = \mu + \rho\,(x - \mu)$$

If $\rho = 1$ (performance is pure skill, no luck), day 2 equals day 1. If $\rho = 0$ (pure luck), the best guess for day 2 is just your average, however amazing day 1 was. Real life is in between, so extreme days are followed, on average, by less extreme ones.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 310" role="img" aria-label="Expected second score against first score, both in standard deviation units, with correlation 0.5: the identity line has slope 1, the regression line has slope 0.5, so a first score of plus 2 predicts plus 1 next time and a first score of minus 2 predicts minus 1" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="90" y1="240" x2="530" y2="240" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="90" y1="20" x2="90" y2="240" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="163.3" y1="240" x2="163.3" y2="245" style="stroke:var(--muted);stroke-width:1.5"/><text x="163.3" y="259" text-anchor="middle" font-size="11" font-weight="400">-2</text><line x1="85" y1="203.3" x2="90" y2="203.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="207.3" text-anchor="end" font-size="11" font-weight="400">-2</text><line x1="236.7" y1="240" x2="236.7" y2="245" style="stroke:var(--muted);stroke-width:1.5"/><text x="236.7" y="259" text-anchor="middle" font-size="11" font-weight="400">-1</text><line x1="85" y1="166.7" x2="90" y2="166.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="170.7" text-anchor="end" font-size="11" font-weight="400">-1</text><line x1="310" y1="240" x2="310" y2="245" style="stroke:var(--muted);stroke-width:1.5"/><text x="310" y="259" text-anchor="middle" font-size="11" font-weight="400">0</text><line x1="85" y1="130" x2="90" y2="130" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="134" text-anchor="end" font-size="11" font-weight="400">0</text><line x1="383.3" y1="240" x2="383.3" y2="245" style="stroke:var(--muted);stroke-width:1.5"/><text x="383.3" y="259" text-anchor="middle" font-size="11" font-weight="400">+1</text><line x1="85" y1="93.3" x2="90" y2="93.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="97.3" text-anchor="end" font-size="11" font-weight="400">+1</text><line x1="456.7" y1="240" x2="456.7" y2="245" style="stroke:var(--muted);stroke-width:1.5"/><text x="456.7" y="259" text-anchor="middle" font-size="11" font-weight="400">+2</text><line x1="85" y1="56.7" x2="90" y2="56.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="82" y="60.7" text-anchor="end" font-size="11" font-weight="400">+2</text>
<text x="310" y="278" text-anchor="middle" font-size="12" font-weight="400">how good was day 1? (standard deviations from your average)</text>
<text x="0" y="0" transform="translate(46 130) rotate(-90)" text-anchor="middle" font-size="12">expected day 2</text>
<line x1="90" y1="240" x2="530" y2="20" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<line x1="90" y1="185" x2="530" y2="75" style="stroke:var(--blue);stroke-width:3"/>
<line x1="456.7" y1="60.7" x2="456.7" y2="87.3" marker-end="url(#ah)" style="stroke:var(--red);stroke-width:2"/>
<circle cx="456.7" cy="93.3" r="5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="446.7" y="39.2" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">best day: expect a drop</text>
<line x1="163.3" y1="199.3" x2="163.3" y2="172.7" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:2"/>
<circle cx="163.3" cy="166.7" r="5" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="183.3" y="216.8" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">worst day: expect a rebound</text>
<text x="472.7" y="34.7" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">no pull (rho = 1)</text>
<text x="522.7" y="113.5" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">rho = 0.5</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Regression to the mean in one picture. Nothing about day 1 causes the swing back; extreme days are partly luck, and luck does not repeat on schedule.</figcaption>
</figure>

With $\rho = 0.5$, a day two standard deviations above your average predicts a day only one standard deviation above. The worst days predict a rebound of the same size. Nothing *caused* the swing back. An extreme day is extreme partly because of skill and partly because of luck, and luck doesn't repeat on schedule.

That's "the measure of the swing to the right is the measure of the swing to the left", restated as statistics: the expected pull back is proportional to how far you swung, and it's symmetric.

## The flight instructors

Daniel Kahneman tells a story, in *Thinking, Fast and Slow*, about teaching Israeli Air Force flight instructors that praise works better than punishment. One instructor pushed back: whenever he praised a cadet for an excellent manoeuvre, the next attempt was usually worse; whenever he shouted at a cadet for a bad one, the next was usually better. So, he concluded, shouting works and praise doesn't.

Kahneman realised the instructor was watching regression to the mean. Cadets got praised after unusually good attempts and yelled at after unusually bad ones, and both were naturally followed by more average attempts. The instructor's feedback might have had no effect at all, and he'd still have seen exactly this pattern. Worse, he was being *rewarded* for punishing and *punished* for rewarding, by pure statistics.

Once you see this, it's everywhere. The "Sports Illustrated cover jinx" (athletes appear on the cover after an exceptional season, then do worse). The new manager who takes over a team after its worst year and "turns it around". The medicine you took on the worst day of your cold. My banking version: the fund that tops the league table one year and disappoints the next, or the risk model that gets "fixed" right after an extreme loss and then appears to work beautifully, mostly because the next period was calmer anyway.

## The emotional pendulum: hedonic adaptation

The Kybalion was mostly talking about moods, and there's a psychological version of Rhythm too. In 1978, Philip Brickman and colleagues interviewed lottery winners and people who had recently become paralysed in accidents, and compared them with a control group. The lottery winners weren't much happier than the controls; the accident victims were less happy, but not nearly as unhappy as people expected. They proposed that we're on a **hedonic treadmill**: after good or bad events, we tend to drift back towards a personal baseline.

This study is famous, small, and frequently over-quoted, so let me add the caveats research has added since. Richard Lucas, using large datasets that followed people for years, found in 2007 that adaptation is real but often *incomplete*. People mostly adapt to marriage and to many positive events, but disability, long-term unemployment and divorce can lower life satisfaction for years. The pendulum swings back, but not always all the way. The Kybalion's "rhythm compensates" is too neat.

What *is* robust is that we're bad at predicting this. Timothy Wilson and Daniel Gilbert showed, in research on **affective forecasting**, that people consistently overestimate how intense and how long-lasting their feelings about future events will be, the "impact bias". We imagine the promotion will make us happy for years and the rejection will crush us for months. Both usually fade faster than we predict, partly because we focus on the one event and forget all the other ordinary things that will fill our days.

## Neutralization, or: watch the swing from one level up

So what does the book actually tell you to do? Not to stop the pendulum, and not to avoid feeling the highs and lows. Its "Law of Neutralization" says to raise your awareness to a level where you can watch the swing happen, so that the backward swing passes "below" you instead of dragging you with it.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Diagram of a pendulum swinging between elation and despair, with an observer standing above it on a higher level watching the swing rather than riding it, labelled neutralization or self-distancing" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="300" y1="40" x2="300" y2="40" style="stroke:var(--muted);stroke-width:1.5"/>
<circle cx="300" cy="40" r="4" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/>
<line x1="300" y1="40" x2="190" y2="170" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="3 3"/>
<line x1="300" y1="40" x2="410" y2="170" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="3 3"/>
<line x1="300" y1="40" x2="300" y2="190" style="stroke:var(--muted);stroke-width:2"/>
<circle cx="300" cy="190" r="14" style="fill:var(--yellow);stroke:var(--yellow);stroke-width:2"/>
<path d="M180 172 Q300 230 420 172" style="fill:none;stroke:var(--muted);stroke-width:1.5" stroke-dasharray="4 4"/>
<text x="165" y="192" text-anchor="end" font-size="13" font-weight="600" style="fill:var(--green)">elation</text>
<text x="435" y="192" text-anchor="start" font-size="13" font-weight="600" style="fill:var(--red)">despair</text>
<rect x="400" y="30" width="180" height="52" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="490" y="53" text-anchor="middle" font-size="14" font-weight="600">the observer</text><text x="490" y="71" text-anchor="middle" font-size="12" font-weight="400">"here comes a swing"</text>
<line x1="400" y1="56" x2="318" y2="56" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<text x="300" y="238" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">riding the swing vs. watching it from one level up</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The Kybalion's "law of neutralization" asks you to rise above the swing rather than stop it. Psychologists call something very similar self-distancing.</figcaption>
</figure>

Strip out the metaphysics and that's remarkably close to what psychologist Ethan Kross calls **self-distancing**. In a series of studies, Kross and Özlem Ayduk found that when people reflect on painful experiences from a distanced perspective (imagining watching themselves like a fly on the wall, or even just talking to themselves using their own name or "you" instead of "I"), they get less caught up in rumination and recover faster, without suppressing the feeling. "Why is Thinh so stressed about this deadline?" turns out to be a calmer question than "Why am I so stressed?" It sounds silly. It works.

Combine that with regression to the mean and you get a pretty practical philosophy:

- **After a great day**, enjoy it, but don't rebuild your self-image around it. Some of it was luck.
- **After a terrible day**, don't rebuild your self-image around that either. Some of *that* was luck too, and the swing back is coming whether or not you panic.
- **When judging others** (or a strategy, or a model), compare against their own average over time, not against their last extreme. And be very suspicious of any intervention whose only evidence is "things got better right after we did it".

## Where the metaphor breaks

To keep this honest: not everything regresses. If you change something real (you learn a skill, fix a broken process, recover from depression with treatment), your *average* moves, and the pendulum swings around a new centre. Regression to the mean doesn't say nothing ever changes; it says that single extreme observations are a bad guide to whether anything changed. And some feedback loops push things *away* from the middle (compound interest, addiction, burnout) rather than back. Rhythm is a good default expectation, not a law.

## What I take from this

**Extremes are partly luck, so expect them to fade.** That single idea has saved me from a lot of bad conclusions, at work and outside it. It's also the most useful sentence I know for reading performance reviews.

**We adapt more than we expect, but not to everything.** The emotional pendulum is real, which is a comfort on bad days, but it's not a guarantee. Some situations genuinely need changing, not waiting out.

**Watch the swing instead of riding it.** The Kybalion's "neutralization" and Kross's self-distancing are the same move: step one level up and see the pattern. You can't stop the pendulum, but you can stop mistaking each swing for the whole story.

That wraps up my little detour into a strange old book. Three posts, three principles, and a lot more real psychology hiding inside it than I expected when I first opened it with a raised eyebrow.

**References**

1. Three Initiates (1908). *The Kybalion*. Chicago: Yogi Publication Society. Chapters on Rhythm and Mental Transmutation.
2. Galton, F. (1886). Regression towards mediocrity in hereditary stature. *Journal of the Anthropological Institute*, 15, 246-263.
3. Kahneman, D. (2011). *Thinking, Fast and Slow*. New York: Farrar, Straus and Giroux. Chapter 17.
4. Brickman, P., Coates, D., and Janoff-Bulman, R. (1978). Lottery winners and accident victims: Is happiness relative? *Journal of Personality and Social Psychology*, 36(8), 917-927.
5. Lucas, R. E. (2007). Adaptation and the set-point model of subjective well-being: Does happiness change after major life events? *Current Directions in Psychological Science*, 16(2), 75-79.
6. Wilson, T. D., and Gilbert, D. T. (2005). Affective forecasting: Knowing what to want. *Current Directions in Psychological Science*, 14(3), 131-134.
7. Kross, E., and Ayduk, O. (2017). Self-distancing: Theory, research, and current directions. *Advances in Experimental Social Psychology*, 55, 81-136.
8. Kross, E., Bruehlman-Senecal, E., Park, J., et al. (2014). Self-talk as a regulatory mechanism: How you do it matters. *Journal of Personality and Social Psychology*, 106(2), 304-324.
