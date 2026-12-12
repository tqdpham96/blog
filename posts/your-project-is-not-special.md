[category]: <> (Toolbox)
[date]: <> (2025/06/14)
[title]: <> (Your project is not special, sorry)
[pandoc]: <> (--mathjax)

We've talked a lot about priors. Fair question from a reader's point of view: okay, but where do I *get* one? I can't just make up a number.

You mostly can't, and you shouldn't. The best trick I know is called the **outside view**.

## Inside view vs outside view

Say you're renovating your kitchen. You think it through: order cabinets, one week for demolition, two for installation, a week for painting... you land on 6 weeks. That's the inside view. You built the estimate from the details of *your* case.

The outside view ignores your details completely. It asks: how long do kitchen renovations like this usually take? Suppose you ask around and the typical answer is about 12 weeks.

Ouch. But which number is closer to the truth, usually? The outside one, and it isn't close. Kahneman and Tversky named the gap the planning fallacy, and Flyvbjerg has spent a career showing it on huge projects: rail lines, bridges, IT systems. Late and over budget is the norm, not the exception.

## How to mix the two

You don't throw away your own estimate. You start from the base rate and move toward your gut only as far as your gut has earned:

$$\text{estimate} = \text{base rate} + r \times (\text{gut feeling} - \text{base rate})$$

Here $r$ is how well gut estimates of this kind track reality, from 0 (worthless) to 1 (perfect). Be honest, for home projects it's maybe 0.3.

$$12 + 0.3 \times (6 - 12) \approx 10 \text{ weeks}$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="A histogram of how long similar projects took, with the gut estimate at 6 weeks, the typical result at 12 and the blended estimate at 10" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="180" x2="560" y2="180" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="80" y="166" width="50" height="14" rx="3" style="fill:var(--blue)"/>
<rect x="145" y="126" width="50" height="54" rx="3" style="fill:var(--blue)"/>
<rect x="210" y="72" width="50" height="108" rx="3" style="fill:var(--blue)"/>
<rect x="275" y="54" width="50" height="126" rx="3" style="fill:var(--blue)"/>
<rect x="340" y="81" width="50" height="99" rx="3" style="fill:var(--blue)"/>
<rect x="405" y="117" width="50" height="63" rx="3" style="fill:var(--blue)"/>
<rect x="470" y="144" width="50" height="36" rx="3" style="fill:var(--blue)"/>
<text x="105" y="198" text-anchor="middle" font-size="13" font-weight="400">6</text>
<text x="170" y="198" text-anchor="middle" font-size="13" font-weight="400">8</text>
<text x="235" y="198" text-anchor="middle" font-size="13" font-weight="400">10</text>
<text x="300" y="198" text-anchor="middle" font-size="13" font-weight="400">12</text>
<text x="365" y="198" text-anchor="middle" font-size="13" font-weight="400">14</text>
<text x="430" y="198" text-anchor="middle" font-size="13" font-weight="400">16</text>
<text x="495" y="198" text-anchor="middle" font-size="13" font-weight="400">18</text>
<text x="310" y="220" text-anchor="middle" font-size="12" font-weight="400">weeks that similar projects really took</text>
<line x1="105" y1="30" x2="105" y2="164" style="stroke:var(--red);stroke-width:2.5"/>
<text x="105" y="22" text-anchor="middle" font-size="12" font-weight="600">your gut: 6</text>
<line x1="235" y1="50" x2="235" y2="70" style="stroke:var(--green);stroke-width:2.5"/>
<text x="222" y="42" text-anchor="end" font-size="12" font-weight="600">blended: 10</text>
<line x1="300" y1="30" x2="300" y2="52" style="stroke:var(--yellow);stroke-width:2.5"/>
<text x="318" y="22" text-anchor="start" font-size="12" font-weight="600">typical: 12</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Your gut says 6 weeks. The record of similar projects says that almost never happens.</figcaption>
</figure>

## The hard part is picking the reference class

"Things like this" can be sliced many ways. Kitchen renovations in general? Ones done by this contractor? Ones in old houses? There's no perfect answer. What works for me:

- Try two or three reasonable classes. If they agree, great.
- If they disagree a lot, that itself is information: your uncertainty is big, so plan for a wide range.

## Beyond kitchens

- **Starting a business.** Your plan is brilliant, sure. What share of new businesses in this field are alive after five years?
- **Marriage.** Nearly every couple on their wedding day puts their own divorce chance near zero. The base rate disagrees.
- **A new diet or habit.** How many of your past attempts lasted three months? That's your reference class, like it or not.
- **Writing a thesis.** However long you think it'll take... yeah.

Tetlock found that the best forecasters do this almost as a reflex. Base rate first, details second.

## Habit

Before estimating anything, finish this sentence: "Things like this usually..." Then, and only then, adjust for what makes your case different. Your case is different, sure. Everyone's is. That's exactly why the average already includes people like you.

**References**

1. Kahneman, D., and Tversky, A. (1979). Intuitive prediction: Biases and corrective procedures. *TIMS Studies in Management Science*, 12, 313-327.
2. Flyvbjerg, B. (2006). From Nobel Prize to project management: Getting risks right. *Project Management Journal*, 37(3), 5-15.
3. Tetlock, P. E., and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown.
