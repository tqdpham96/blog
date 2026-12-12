[category]: <> (Dynamics)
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
<line x1="15" y1="90" x2="285" y2="90" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<path d="M15 90L18.4 90L21.8 90L25.3 90L28.7 90L32.1 90L35.5 90L38.9 90L42.3 90L45.8 90L49.2 90L52.6 90L56 90L59.4 90L62.8 90L66.3 48.3L69.7 48.3L73.1 48.3L76.5 48.3L79.9 48.3L83.4 48.3L86.8 48.3L90.2 48.3L93.6 48.3L97 48.3L100.4 48.3L103.9 48.3L107.3 48.3L110.7 48.3L114.1 90L117.5 90L120.9 90L124.4 90L127.8 90L131.2 90L134.6 90L138 90L141.5 90L144.9 90L148.3 90L151.7 90L155.1 89.7L158.5 85.1L162 62.7L165.4 33.3L168.8 46.2L172.2 77.4L175.6 88.6L179.1 89.9L182.5 90L185.9 89.9L189.3 89.8L192.7 89.5L196.1 88.8L199.6 87.5L203 85.3L206.4 81.8L209.8 77.1L213.2 71.4L216.6 65.4L220.1 60.3L223.5 57.2L226.9 56.9L230.3 59.4L233.7 64.1L237.2 70L240.6 75.8L244 80.8L247.4 84.6L250.8 87L254.2 88.5L257.7 89.3L261.1 89.7L264.5 89.9L267.9 90L271.3 90L274.7 90L278.2 90L281.6 90L285 90" style="fill:none;stroke:var(--green);stroke-width:2.2"/>
<text x="23" y="33" text-anchor="start" font-size="12" font-weight="600">1. the truth (hidden)</text>
<rect x="315" y="15" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<line x1="315" y1="90" x2="585" y2="90" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<path d="M315 89.8L318.4 90.2L321.8 89.4L325.3 90.1L328.7 89.3L332.1 89.4L335.5 90.4L338.9 89.4L342.3 89.7L345.8 88.1L349.2 86.9L352.6 84.3L356 81.5L359.4 76.6L362.8 71L366.3 66.4L369.7 61.8L373.1 57.7L376.5 54.3L379.9 51.9L383.4 50.2L386.8 49.9L390.2 49.4L393.6 50.1L397 51.9L400.4 54.3L403.9 57.3L407.3 61.2L410.7 67.2L414.1 72.2L417.5 76.7L420.9 81.4L424.4 84.4L427.8 87.2L431.2 88.2L434.6 89.5L438 88.8L441.5 88.1L444.9 87.4L448.3 85.2L451.7 81.5L455.1 78.7L458.5 76.1L462 73.7L465.4 72.5L468.8 72.7L472.2 74.2L475.6 76.6L479.1 80.4L482.5 83.3L485.9 84.8L489.3 85.2L492.7 86.9L496.1 85L499.6 83.6L503 81.3L506.4 78.8L509.8 74.6L513.2 72.1L516.6 69.3L520.1 67.7L523.5 66.1L526.9 65.7L530.3 66.5L533.7 68.1L537.2 71.8L540.6 74.2L544 77.6L547.4 80.6L550.8 83.1L554.2 85.3L557.7 87.1L561.1 87.8L564.5 88.4L567.9 88.4L571.3 89.7L574.7 89.6L578.2 89.7L581.6 89.8L585 89.7" style="fill:none;stroke:var(--blue);stroke-width:2.2"/>
<text x="323" y="33" text-anchor="start" font-size="12" font-weight="600">2. what you measure: blurred + noise</text>
<rect x="15" y="140" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<line x1="15" y1="215" x2="285" y2="215" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<path d="M15 240L18.4 140L21.8 240L25.3 240L28.7 140L32.1 240L35.5 140L38.9 240L42.3 140L45.8 240L49.2 140L52.6 240L56 140L59.4 240L62.8 140L66.3 240L69.7 140L73.1 240L76.5 140L79.9 240L83.4 140L86.8 140L90.2 240L93.6 140L97 240L100.4 140L103.9 140L107.3 240L110.7 140L114.1 240L117.5 140L120.9 240L124.4 140L127.8 240L131.2 140L134.6 140L138 240L141.5 140L144.9 240L148.3 140L151.7 240L155.1 140L158.5 240L162 140L165.4 240L168.8 140L172.2 240L175.6 140L179.1 240L182.5 140L185.9 240L189.3 140L192.7 240L196.1 140L199.6 240L203 140L206.4 240L209.8 140L213.2 240L216.6 140L220.1 240L223.5 140L226.9 140L230.3 240L233.7 140L237.2 240L240.6 140L244 240L247.4 140L250.8 240L254.2 140L257.7 240L261.1 140L264.5 240L267.9 140L271.3 240L274.7 140L278.2 240L281.6 140L285 240" style="fill:none;stroke:var(--red);stroke-width:2.2"/>
<text x="23" y="158" text-anchor="start" font-size="12" font-weight="600">3. naive inverse: noise blows up</text>
<rect x="315" y="140" width="270" height="100" rx="6" style="fill:var(--surface);stroke:var(--divider)"/>
<line x1="315" y1="215" x2="585" y2="215" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<path d="M315 214.7L318.4 216L321.8 215.6L325.3 214.5L328.7 213.8L332.1 213.7L335.5 213.9L338.9 214L342.3 214.7L345.8 216.6L349.2 219.1L352.6 220L356 216.7L359.4 208.3L362.8 196.9L366.3 186L369.7 178.2L373.1 174.2L376.5 172.6L379.9 172.3L383.4 172.8L386.8 173.8L390.2 174.5L393.6 173.9L397 171.8L400.4 169.9L403.9 170.9L407.3 177.1L410.7 188.1L414.1 201L417.5 212L420.9 218L424.4 218.9L427.8 216.4L431.2 213.6L434.6 212.6L438 214.2L441.5 217.2L444.9 219.5L448.3 219L451.7 214.8L455.1 207L458.5 197L462 187.1L465.4 180.8L468.8 181L472.2 188.7L475.6 201L479.1 212.8L482.5 219.3L485.9 219.6L489.3 216.6L492.7 214L496.1 213.3L499.6 213L503 210.8L506.4 205.9L509.8 199.8L513.2 194.5L516.6 190.8L520.1 187.9L523.5 185L526.9 182.8L530.3 182.9L533.7 186.2L537.2 192.4L540.6 199.5L544 206L547.4 211.1L550.8 214.5L554.2 215.8L557.7 214.9L561.1 212.8L564.5 211.3L567.9 211.9L571.3 214.7L574.7 217.6L578.2 218.3L581.6 215.7L585 210.8" style="fill:none;stroke:var(--yellow);stroke-width:2.2"/>
<text x="323" y="158" text-anchor="start" font-size="12" font-weight="600">4. with a prior (regularized)</text>
<text x="150" y="257" text-anchor="middle" font-size="11" font-weight="400">(clipped: the real values reach hundreds of trillions)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Simulated deconvolution. The naive answer fits the data perfectly and is garbage. Adding a mild prior recovers the shape.</figcaption>
</figure>

Panel 3 is the naive inverse. It's not slightly wrong. It's completely useless, swinging into the hundreds of trillions when the true signal never goes above 1.4. And here's the kicker: that garbage answer fits the measured data *perfectly*. It's an exact solution of $A\hat{x} = y$. It just achieves that by "explaining" every speck of noise with wild structure.

That should remind you of something. It's overfitting. It's the conspiracy theory that explains every detail. It's the flexible model from the Occam's razor post.

## The Bayesian fix: add a prior

The problem is that the data alone allows too many answers, including crazy ones. So let's say what we believed *before* seeing the data. Something mild, like "the true signal values are probably not enormous". As a Gaussian prior: $x \sim \mathcal{N}(0, \sigma_x^2 I)$. With Gaussian noise $\varepsilon \sim \mathcal{N}(0, \sigma^2 I)$, Bayes' theorem gives a posterior whose most likely value (the **MAP estimate**) minimizes:

$$\hat{x} = \arg\min_x\ \|y - A x\|^2 + \lambda\,\|x\|^2, \qquad \lambda = \frac{\sigma^2}{\sigma_x^2}$$

The first term says "fit the data". The second term says "but don't go crazy". And it has a closed-form answer:

$$\hat{x} = (A^{\top}A + \lambda I)^{-1} A^{\top} y$$

That little $+\lambda I$ is the whole fix. It stops the inversion from dividing by tiny numbers: each direction now gets multiplied by $s_k / (s_k^2 + \lambda)$ instead of $1/s_k$, which stays small when $s_k$ is small. Panel 4 shows the result (I tried a handful of values of $\lambda$ and kept the best one, about 0.0003). It's not perfect: the sharp spike gets rounded, because the blur genuinely destroyed some of that information, and no method can bring back information that isn't there. But the shape is clearly right.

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

**References**

1. Hadamard, J. (1923). *Lectures on Cauchy's Problem in Linear Partial Differential Equations*. Yale University Press.
2. Tikhonov, A. N. (1963). Solution of incorrectly formulated problems and the regularization method. *Soviet Mathematics Doklady*, 4, 1035-1038.
3. Tarantola, A. (2005). *Inverse Problem Theory and Methods for Model Parameter Estimation*. SIAM.
4. Kaipio, J., and Somersalo, E. (2005). *Statistical and Computational Inverse Problems*. Springer.
5. Hansen, P. C. (1992). Analysis of discrete ill-posed problems by means of the L-curve. *SIAM Review*, 34(4), 561-580.
