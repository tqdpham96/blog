[category]: <> (Probability)
[date]: <> (2026/04/09)
[title]: <> (Inverse Problems, Ill-Posedness and Regularization as a Prior (Working backwards from blurry evidence))
[pandoc]: <> (--mathjax)

Here's a distinction that I think quietly explains a huge amount of confusion, in science and in life.

A **forward problem** goes from cause to effect. If I know you have the flu, I can tell you roughly what symptoms you'll have. If I know the shape of an object, I can predict exactly what its blurry photo will look like. If I know a person's intentions, I can guess what they'll do. Forward problems are usually stable and well-behaved.

An **inverse problem** goes the other way: from effects back to causes. You have a headache, so what caused it? Here's a blurry photo, so what did the scene actually look like? Here's what someone did, so what were they thinking? Inverse problems are, in a precise mathematical sense, *nasty*. And almost every interesting question we ask in life is an inverse problem.

The good news is that Bayesian thinking turns out to be the natural cure, and it gives a beautiful explanation of a trick that engineers had been using for decades.

## What makes a problem well-posed

In the early 1900s, the French mathematician Jacques Hadamard said a problem is **well-posed** if:

1. **A solution exists.**
2. **The solution is unique.**
3. **The solution depends stably on the data**: small changes in what you measure cause only small changes in the answer.

Inverse problems typically break the last two. Many different causes can produce the same effect, so uniqueness fails. And tiny bits of noise in the observations can produce gigantic changes in the reconstructed cause, so stability fails. Hadamard called such problems **ill-posed**, and for a while he thought they weren't physically meaningful. It turns out they're everywhere: medical imaging, seismology, astronomy, and, in their own fuzzy way, every time you try to understand why something happened.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 225" role="img" aria-label="Several different causes all lead forward to the same effect, so going backwards from the effect is ambiguous" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="15" width="170" height="44" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="105" y="42" text-anchor="middle" font-size="14" font-weight="600">Flu</text>
<rect x="20" y="80" width="170" height="44" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="105" y="107" text-anchor="middle" font-size="14" font-weight="600">Stress</text>
<rect x="20" y="145" width="170" height="44" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="105" y="172" text-anchor="middle" font-size="14" font-weight="600">Bad sleep</text>
<line x1="190" y1="37" x2="398" y2="96" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="190" y1="102" x2="398" y2="102" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="190" y1="167" x2="398" y2="108" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="400" y="74" width="180" height="56" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="490" y="99" text-anchor="middle" font-size="14" font-weight="600">Headache</text><text x="490" y="117" text-anchor="middle" font-size="12" font-weight="400">the one thing you see</text>
<text x="295" y="35" text-anchor="middle" font-size="12" font-weight="600">forward: easy</text>
<path d="M490 132 C490 205 320 212 205 202" style="fill:none;stroke:var(--muted);stroke-width:1.5" stroke-dasharray="6 4"/>
<line x1="210" y1="202" x2="198" y2="201" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="345" y="220" text-anchor="middle" font-size="12" font-weight="600">inverse: which one? (many answers fit)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Forward problems go from cause to effect. Inverse problems go back, and many causes can produce the same effect.</figcaption>
</figure>

## The math of blur

Let's make it concrete. Say there's a true signal $x$ (a row of numbers, like brightness along a line in a photo). Your camera blurs it, and the sensor adds a little noise. In linear-algebra form:

$$y = A\,x + \varepsilon$$

$A$ is the blurring operation, $\varepsilon$ is noise, and $y$ is what you observe. The forward problem, computing $y$ from $x$, is easy. The inverse problem, recovering $x$ from $y$, looks easy too. Just invert the matrix:

$$\hat{x}_{\text{naive}} = A^{-1} y = x + A^{-1}\varepsilon$$

And there's the trap. Blurring smooths out fine details, which means $A$ squashes some patterns (the fast wiggly ones) almost to zero. Inverting $A$ has to un-squash them, multiplying them by huge numbers. And the noise $\varepsilon$ contains a bit of every pattern, including the wiggly ones. So $A^{-1}\varepsilon$ explodes.

In the language of linear algebra: if $A$ has singular values $s_1 \ge s_2 \ge \dots \ge s_n$, the naive inverse amplifies the noise along each direction by $1/s_k$. Blurring makes the smallest $s_k$ tiny, so $1/s_k$ is enormous. Mathematicians say the matrix is **ill-conditioned**.

I simulated this: a signal with a block, a sharp spike and a smooth bump, blurred, with a tiny amount of noise added (about 1% of the signal's height):

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 265" role="img" aria-label="Four panels: the true signal, the blurred and noisy measurement, a naive inversion that explodes into noise, and a regularized reconstruction close to the truth" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="15" y="15" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<clipPath id="cp15x15"><rect x="15" y="37" width="270" height="78"/></clipPath>
<line x1="15" y1="96.3" x2="285" y2="96.3" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<g clip-path="url(#cp15x15)"><path d="M15 96.3L18.4 96.3L21.8 96.3L25.3 96.3L28.7 96.3L32.1 96.3L35.5 96.3L38.9 96.3L42.3 96.3L45.8 96.3L49.2 96.3L52.6 96.3L56 96.3L59.4 96.3L62.8 96.3L66.3 65.1L69.7 65.1L73.1 65.1L76.5 65.1L79.9 65.1L83.4 65.1L86.8 65.1L90.2 65.1L93.6 65.1L97 65.1L100.4 65.1L103.9 65.1L107.3 65.1L110.7 65.1L114.1 96.3L117.5 96.3L120.9 96.3L124.4 96.3L127.8 96.3L131.2 96.3L134.6 96.3L138 96.3L141.5 96.3L144.9 96.3L148.3 96.3L151.7 96.3L155.1 96L158.5 92.6L162 75.9L165.4 53.8L168.8 63.5L172.2 86.8L175.6 95.3L179.1 96.2L182.5 96.3L185.9 96.2L189.3 96.1L192.7 95.9L196.1 95.4L199.6 94.4L203 92.7L206.4 90.2L209.8 86.6L213.2 82.4L216.6 77.9L220.1 74.1L223.5 71.7L226.9 71.5L230.3 73.3L233.7 76.9L237.2 81.3L240.6 85.7L244 89.4L247.4 92.2L250.8 94.1L254.2 95.2L257.7 95.8L261.1 96.1L264.5 96.2L267.9 96.3L271.3 96.3L274.7 96.3L278.2 96.3L281.6 96.3L285 96.3" style="fill:none;stroke:var(--green);stroke-width:2.2"/></g>
<text x="23" y="31" text-anchor="start" font-size="12" font-weight="600">1. the truth (hidden)</text>
<rect x="315" y="15" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<clipPath id="cp315x15"><rect x="315" y="37" width="270" height="78"/></clipPath>
<line x1="315" y1="96.3" x2="585" y2="96.3" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<g clip-path="url(#cp315x15)"><path d="M315 96.1L318.4 96.5L321.8 95.8L325.3 96.4L328.7 95.7L332.1 95.8L335.5 96.6L338.9 95.8L342.3 96L345.8 94.9L349.2 93.9L352.6 92L356 89.9L359.4 86.3L362.8 82L366.3 78.6L369.7 75.1L373.1 72.1L376.5 69.5L379.9 67.8L383.4 66.5L386.8 66.3L390.2 65.9L393.6 66.4L397 67.7L400.4 69.6L403.9 71.8L407.3 74.7L410.7 79.2L414.1 83L417.5 86.3L420.9 89.9L424.4 92.1L427.8 94.2L431.2 94.9L434.6 95.9L438 95.4L441.5 94.9L444.9 94.3L448.3 92.7L451.7 89.9L455.1 87.8L458.5 85.8L462 84.1L465.4 83.2L468.8 83.3L472.2 84.4L475.6 86.3L479.1 89.1L482.5 91.3L485.9 92.4L489.3 92.7L492.7 94L496.1 92.6L499.6 91.5L503 89.8L506.4 87.9L509.8 84.7L513.2 82.9L516.6 80.8L520.1 79.6L523.5 78.4L526.9 78.1L530.3 78.7L533.7 79.9L537.2 82.7L540.6 84.4L544 87L547.4 89.2L550.8 91.1L554.2 92.8L557.7 94.1L561.1 94.6L564.5 95.1L567.9 95.1L571.3 96L574.7 96L578.2 96.1L581.6 96.2L585 96.1" style="fill:none;stroke:var(--blue);stroke-width:2.2"/></g>
<text x="323" y="31" text-anchor="start" font-size="12" font-weight="600">2. what you measure: blurred + noise</text>
<rect x="15" y="140" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<clipPath id="cp15x140"><rect x="15" y="162" width="270" height="78"/></clipPath>
<line x1="15" y1="221.3" x2="285" y2="221.3" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<g clip-path="url(#cp15x140)"><path d="M15 240L18.4 162L21.8 240L25.3 240L28.7 162L32.1 240L35.5 162L38.9 240L42.3 162L45.8 240L49.2 162L52.6 240L56 162L59.4 240L62.8 162L66.3 240L69.7 162L73.1 240L76.5 162L79.9 240L83.4 162L86.8 162L90.2 240L93.6 162L97 240L100.4 162L103.9 162L107.3 240L110.7 162L114.1 240L117.5 162L120.9 240L124.4 162L127.8 240L131.2 162L134.6 162L138 240L141.5 162L144.9 240L148.3 162L151.7 240L155.1 162L158.5 240L162 162L165.4 240L168.8 162L172.2 240L175.6 162L179.1 240L182.5 162L185.9 240L189.3 162L192.7 240L196.1 162L199.6 240L203 162L206.4 240L209.8 162L213.2 240L216.6 162L220.1 240L223.5 162L226.9 162L230.3 240L233.7 162L237.2 240L240.6 162L244 240L247.4 162L250.8 240L254.2 162L257.7 240L261.1 162L264.5 240L267.9 162L271.3 240L274.7 162L278.2 240L281.6 162L285 240" style="fill:none;stroke:var(--red);stroke-width:2.2"/></g>
<text x="23" y="156" text-anchor="start" font-size="12" font-weight="600">3. naive inverse: noise blows up</text>
<rect x="315" y="140" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<clipPath id="cp315x140"><rect x="315" y="162" width="270" height="78"/></clipPath>
<line x1="315" y1="221.3" x2="585" y2="221.3" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<g clip-path="url(#cp315x140)"><path d="M315 221.1L318.4 222L321.8 221.7L325.3 220.9L328.7 220.4L332.1 220.3L335.5 220.5L338.9 220.6L342.3 221L345.8 222.4L349.2 224.4L352.6 225.1L356 222.6L359.4 216.3L362.8 207.7L366.3 199.6L369.7 193.8L373.1 190.7L376.5 189.5L379.9 189.3L383.4 189.7L386.8 190.4L390.2 191L393.6 190.5L397 189L400.4 187.5L403.9 188.3L407.3 192.9L410.7 201.1L414.1 210.8L417.5 219L420.9 223.5L424.4 224.2L427.8 222.4L431.2 220.2L434.6 219.5L438 220.7L441.5 223L444.9 224.7L448.3 224.3L451.7 221.1L455.1 215.3L458.5 207.8L462 200.4L465.4 195.7L468.8 195.8L472.2 201.6L475.6 210.8L479.1 219.6L482.5 224.5L485.9 224.8L489.3 222.5L492.7 220.5L496.1 220L499.6 219.8L503 218.2L506.4 214.5L509.8 209.9L513.2 205.9L516.6 203.1L520.1 201L523.5 198.8L526.9 197.2L530.3 197.2L533.7 199.7L537.2 204.3L540.6 209.7L544 214.6L547.4 218.4L550.8 220.9L554.2 221.9L557.7 221.2L561.1 219.6L564.5 218.5L567.9 219L571.3 221.1L574.7 223.3L578.2 223.8L581.6 221.8L585 218.2" style="fill:none;stroke:var(--yellow);stroke-width:2.2"/></g>
<text x="323" y="156" text-anchor="start" font-size="12" font-weight="600">4. with a prior (regularized)</text>
<text x="150" y="257" text-anchor="middle" font-size="11" font-weight="400">(clipped: the real values reach hundreds of trillions)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Simulated deconvolution. The naive answer fits the data perfectly and is garbage. Adding a mild prior recovers the shape. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/16_inverse_problem.py">See the code</a></figcaption>
</figure>

Panel 3 is the naive inverse. It's not slightly wrong. It's completely useless, swinging into the hundreds of trillions when the true signal never goes above 1.4. And here's the kicker: that garbage answer fits the measured data *perfectly*. It's an exact solution of $A\hat{x} = y$. It just achieves that by "explaining" every speck of noise with wild structure.

That should remind you of something. It's overfitting. It's the conspiracy theory that explains every detail. It's the flexible model from the Occam's razor post.

## The Bayesian fix: add a prior

The problem is that the data alone allows too many answers, including crazy ones. So let's say what we believed *before* seeing the data. Something mild, like "the true signal values are probably not enormous". As a Gaussian prior: $x \sim \mathcal{N}(0, \sigma_x^2 I)$. With Gaussian noise $\varepsilon \sim \mathcal{N}(0, \sigma^2 I)$, Bayes' theorem gives a posterior whose most likely value (the **MAP estimate**) minimizes:

$$\hat{x} = \arg\min_x\ \|y - A x\|^2 + \lambda\,\|x\|^2, \qquad \lambda = \frac{\sigma^2}{\sigma_x^2}$$

The first term says "fit the data". The second term says "but don't go crazy". And it has a closed-form answer:

$$\hat{x} = (A^{\top}A + \lambda I)^{-1} A^{\top} y$$

That little $+\lambda I$ is the whole fix. It stops the inversion from dividing by tiny numbers: each direction now gets multiplied by $s_k / (s_k^2 + \lambda)$ instead of $1/s_k$, which stays small when $s_k$ is small. Panel 4 shows the result (I tried a handful of values of $\lambda$ and kept the best one, about 0.0003). It's not perfect: the sharp spike gets rounded, and the flat block picks up some ripples, which are the price of this very simple prior (a prior that prefers smooth signals would reduce them). The blur genuinely destroyed some information, and no method can bring back information that isn't there. But the block, the spike and the bump are all clearly back where they belong.

## Regularization is a prior in disguise

Here's the punchline. Engineers had been using this trick for decades under the name **Tikhonov regularization**, after Andrey Tikhonov, who developed it in the 1960s. In machine learning the same idea is called ridge regression or "weight decay". People often think of it as a hack: "add a penalty term to make the math behave".

The Bayesian view says it isn't a hack at all. **Every regularizer is a prior.** The penalty $\lambda\|x\|^2$ is exactly the statement "I believe large values are unlikely". And the strength $\lambda$ has a clear meaning: it's the ratio of how noisy you think the data is to how big you expect the truth to be. Noisier data, stronger prior. Exactly like the precision weighting in the Kalman post.

Different priors give different regularizers:

- Prefer small values: penalize $\|x\|^2$ (ridge).
- Prefer smooth signals: penalize the differences between neighbouring values.
- Prefer sparse signals, a few big things and lots of zeros: penalize $\|x\|_1$, the sum of absolute values (the lasso, and the core idea of compressed sensing, which is part of how modern MRI scans can be made faster).

How do you choose $\lambda$? Engineers use tricks like Per Christian Hansen's **L-curve**, which plots how well you fit against how big the solution is, and looks for the corner. Bayesians can treat $\lambda$ as one more unknown and infer it from the data, using the hierarchical ideas from the school post. Either way, you're making the prior explicit.

## Where inverse problems live

- **Medical imaging.** A CT scanner measures how much X-ray gets absorbed along many lines through your body, and has to reconstruct the interior. That's an inverse problem, and practical scanners rely on regularization or priors.
- **Astronomy and microscopy.** Sharpening blurry images of stars or cells is deconvolution, exactly the toy problem above.
- **Earthquakes and oil.** Seismologists reconstruct what's underground from vibrations measured at the surface. Albert Tarantola's book *Inverse Problem Theory* is basically a Bayesian manifesto for geophysics.
- **Doctors.** Diagnosis is an inverse problem: symptoms are effects, diseases are causes. A good diagnostician's experience about what's common is the prior that keeps them from overfitting every symptom.

## Inverse problems in everyday life

This is where I find the idea most useful.

**Reading people.** Someone's behaviour is a blurry, noisy measurement of their inner state. If you try to "invert" every detail (she used a full stop instead of an exclamation mark, he looked at his phone during my story), you get the naive inverse: a wild, detailed theory of their feelings that fits every observation perfectly and is mostly noise. A sensible prior, "people are mostly fine, mostly busy, and mostly not thinking about me", is regularization. Hanlon's razor ("never attribute to malice what can be explained by carelessness") is a regularizer too.

**Post-mortems.** Why did the project fail? Why did the relationship end? Many causes map to the same outcome, and in hindsight it's very easy to build a detailed story that explains everything. That story usually overfits. A good post-mortem names a few big likely causes and admits that the rest is noise.

**Self-diagnosis online.** Symptoms in, dramatic rare disease out. That's a naive inverse with no prior. The doctor's "it's probably a virus, come back if it's not better in a week" is a strong prior doing its job.

**Understanding yourself.** "Why did I procrastinate today?" You can build an elaborate psychological theory for every bad day, or you can notice that you slept five hours. Prefer the boring, stable explanation unless the data keeps insisting otherwise.

## Habit

When you're working backwards from an effect to a cause, notice that you're solving an inverse problem. Ask two questions: *how many different causes could have produced this?* and *what's my prior, what's normally true in situations like this?* If your explanation is very detailed and fits every little thing perfectly, be suspicious. You might be fitting the noise.

<p class="code-note"><span class="code-tag">Code</span> The charts and numbers in this post that come from a calculation or a simulation can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/16_inverse_problem.py"><code>16_inverse_problem.py</code></a> in this blog's GitHub repo. It uses the same random seeds, so you get the same numbers.</p>

**References**

1. Hadamard, J. (1923). *Lectures on Cauchy's Problem in Linear Partial Differential Equations*. Yale University Press.
2. Tikhonov, A. N. (1963). Solution of incorrectly formulated problems and the regularization method. *Soviet Mathematics Doklady*, 4, 1035-1038.
3. Tarantola, A. (2005). *Inverse Problem Theory and Methods for Model Parameter Estimation*. SIAM.
4. Kaipio, J., and Somersalo, E. (2005). *Statistical and Computational Inverse Problems*. Springer.
5. Hansen, P. C. (1992). Analysis of discrete ill-posed problems by means of the L-curve. *SIAM Review*, 34(4), 561-580.
