[category]: <> (Toolbox)
[date]: <> (2025/05/08)
[title]: <> (Why the best small school is not the best)
[pandoc]: <> (--mathjax)

Here's a fun fact that fooled some very serious people. When you rank schools by test scores, the top of the list is full of small schools. So small schools are better, right? Some big foundations spent real money on that idea.

Then somebody looked at the bottom of the list. Also full of small schools.

Small schools aren't better or worse. They're just *noisier*. With 20 students, two brilliant kids (or two kids having a bad day) swing the whole average.

## The fix: shrink toward the average

Last post I added "imaginary reviews" to a restaurant. This is the grown-up version. For each school, blend its own average $\bar{x}_i$ with the overall average $\mu$:

$$\hat\theta_i = w_i\,\bar{x}_i + (1 - w_i)\,\mu, \qquad w_i = \frac{n_i}{n_i + \sigma^2/\tau^2}$$

Don't panic about the symbols. $\sigma^2$ is how noisy one student is, $\tau^2$ is how much schools truly differ, and $n_i$ is the school's size. The weight $w_i$ says how much to trust the school's own number.

Say $\sigma^2/\tau^2 = 50$. Then:

- A school with 20 students: $w = 20/70 \approx 0.29$. Mostly trust the overall average.
- A school with 2,000 students: $w = 2000/2050 \approx 0.98$. Trust its own number.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 210" role="img" aria-label="Raw scores on the top row are pulled toward the overall average on the bottom row; small schools move a lot, big schools barely move" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="300" y1="20" x2="300" y2="180" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="300" y="200" text-anchor="middle" font-size="12" font-weight="400">overall average</text>
<text x="20" y="64" text-anchor="start" font-size="12" font-weight="400">raw</text>
<text x="20" y="154" text-anchor="start" font-size="12" font-weight="400">adjusted</text>
<line x1="90" y1="68" x2="236" y2="142" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="520" y1="68" x2="366" y2="142" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="200" y1="68" x2="202" y2="142" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="400" y1="68" x2="398" y2="142" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<circle cx="90" cy="60" r="8" style="fill:var(--bg);stroke:var(--red);stroke-width:2"/>
<circle cx="520" cy="60" r="8" style="fill:var(--bg);stroke:var(--red);stroke-width:2"/>
<circle cx="200" cy="60" r="8" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<circle cx="400" cy="60" r="8" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<circle cx="239" cy="150" r="8" style="fill:var(--bg);stroke:var(--red);stroke-width:2"/>
<circle cx="364" cy="150" r="8" style="fill:var(--bg);stroke:var(--red);stroke-width:2"/>
<circle cx="202" cy="150" r="8" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<circle cx="398" cy="150" r="8" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="90" y="40" text-anchor="middle" font-size="12" font-weight="400">small school</text>
<text x="520" y="40" text-anchor="middle" font-size="12" font-weight="400">small school</text>
<text x="200" y="40" text-anchor="middle" font-size="12" font-weight="400">big</text>
<text x="400" y="40" text-anchor="middle" font-size="12" font-weight="400">big</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Open dots are small schools, filled dots are big ones. Extreme results from small samples get pulled in hard.</figcaption>
</figure>

Statisticians call this shrinkage. Efron and Morris wrote a lovely article about it in 1977 using baseball: they took players' batting averages from the first few weeks of a season, shrank them toward the league average, and predicted the rest of the season much better than the raw numbers did.

## Regression to the mean is the same thing

Galton noticed in the 1880s that very tall parents tend to have children who are tall, but less extreme. Nothing is pulling the kids down. An extreme result is usually part real difference, part luck, and the luck doesn't repeat.

Which explains a lot of life:

- The fund manager with one amazing year is usually less amazing next year.
- An athlete on a hot streak cools off. The "curse" of appearing on a magazine cover is just this.
- Your best-ever first date, your worst-ever job interview: the next one will probably be more ordinary.
- You criticize someone after a terrible performance and they improve; you praise them after a great one and they get worse. Kahneman tells this story about flight instructors, who wrongly concluded that shouting works. The performances were going back to normal on their own.

## Habit

When something looks extreme, ask two questions. How big was the sample? And what's normal for things like this? Then mentally drag the result toward normal, more for small samples and less for big ones.

**References**

1. Efron, B., and Morris, C. (1977). Stein's paradox in statistics. *Scientific American*, 236(5), 119-127.
2. Galton, F. (1886). Regression towards mediocrity in hereditary stature. *Journal of the Anthropological Institute*, 15, 246-263.
3. Kahneman, D. (2011). *Thinking, Fast and Slow*, chapter 17. Farrar, Straus and Giroux.
