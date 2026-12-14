[category]: <> (LLMs)
[date]: <> (2025/04/02)
[title]: <> (In-Context Learning as Implicit Bayesian Inference (Learning without changing a single weight))
[pandoc]: <> (--mathjax)

Here's a thing that still feels slightly magical to me, even after reading a stack of papers about it. You paste a few examples into a prompt:

> cheval → horse, chien → dog, chat → ?

and the model answers "cat". Nobody updated its weights. No gradient descent happened. Yet it picked up the task from three lines and applied it. The GPT-3 paper in 2020 called this **in-context learning**, and it's arguably the capability that made LLMs useful as general tools rather than things you have to fine-tune for every job.

So what's going on? Where does the "learning" happen if the parameters are frozen? I think there are two answers, and they're secretly the same answer, and both connect beautifully to the probability posts I wrote last year.

## Answer one: it's Bayesian inference over tasks

In 2021, Sang Michael Xie and colleagues at Stanford proposed a clean way to think about it. Pre-training text is a mixture of many different "concepts" or generating processes: a French–English glossary, a recipe, a Python file, a list of capital cities. Each document is produced by some latent concept $\theta$. A model that predicts the next token as well as possible must, implicitly, compute

$$p(y \mid \text{prompt}) = \int p(y \mid \theta, \text{prompt}) \; p(\theta \mid \text{prompt}) \, d\theta$$

That's just the law of total probability with a posterior over concepts. The prompt is evidence. Each example in it updates the posterior $p(\theta \mid \text{prompt})$, and once the posterior concentrates on "this is a translation task", the prediction follows. The model isn't learning a new task so much as **locating** a task it already knows about, using Bayes.

I simulated a tiny version. There are four hidden concepts, each a different distribution over four tokens: one mostly emits A, one mostly B, one emits A and B equally, and one is uniform. The true concept is the third. Here's the posterior as the prompt arrives:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Posterior probability over four hidden concepts as twenty prompt tokens arrive: the concept that mostly emits A leads early, but by ten tokens the true concept, which emits A and B equally, has 90 percent and by twenty it has 99.5 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="187.5" y1="210" x2="187.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="187.5" y="229" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="305" y1="210" x2="305" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="305" y="229" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="422.5" y1="210" x2="422.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="422.5" y="229" text-anchor="middle" font-size="11" font-weight="400">15</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">20</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">tokens seen</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="115" x2="70" y2="115" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="119" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="65" y1="20" x2="70" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="24" text-anchor="end" font-size="11" font-weight="400">1</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">posterior</text>
<text x="93.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="117" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="140.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">C</text><text x="164" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="187.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="211" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="234.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="258" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="281.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="305" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="328.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="352" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="375.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="399" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="422.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="446" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">D</text><text x="469.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text><text x="493" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="516.5" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">B</text><text x="540" y="14" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">A</text>
<path d="M70 162.5L93.5 118.2L117 81.2L140.5 96L164 151.5L187.5 117.5L211 170.7L234.5 197.8L258 188L281.5 203.9L305 199L328.5 191.2L352 204.9L375.5 208.7L399 209.6L422.5 210L446 210L469.5 209.8L493 210L516.5 210L540 210" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><path d="M70 162.5L93.5 196.9L117 207.3L140.5 207.7L164 201.6L187.5 208.1L211 204.3L234.5 197.8L258 206.8L281.5 203.9L305 208.5L328.5 209.6L352 209.2L375.5 208.7L399 207.7L422.5 206L446 206L469.5 209.1L493 208.3L516.5 207L540 209.2" style="fill:none;stroke:var(--red);stroke-width:2.5"/><path d="M70 162.5L93.5 157.6L117 168L140.5 172.8L164 133.6L187.5 140.8L211 92.8L234.5 65.6L258 59.3L281.5 42L305 38.8L328.5 43L352 28.4L375.5 24.2L399 23.6L422.5 24.8L446 25.7L469.5 22.1L493 22.5L516.5 23.4L540 20.9" style="fill:none;stroke:var(--green);stroke-width:2.5"/><path d="M70 162.5L93.5 177.3L117 193.5L140.5 173.7L164 163.3L187.5 183.6L211 182.1L234.5 188.5L258 195.9L281.5 200.3L305 203.7L328.5 206.2L352 207.3L375.5 208.3L399 209.1L422.5 209.4L446 208.5L469.5 209.1L493 209.4L516.5 209.6L540 209.8" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">mostly A</text><line x1="195" y1="268" x2="217" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="223" y="272" text-anchor="start" font-size="12" font-weight="400">mostly B</text><line x1="315" y1="268" x2="337" y2="268" style="stroke:var(--green);stroke-width:3"/><text x="343" y="272" text-anchor="start" font-size="12" font-weight="400">A and B (true)</text><line x1="435" y1="268" x2="457" y2="268" style="stroke:var(--yellow);stroke-width:3"/><text x="463" y="272" text-anchor="start" font-size="12" font-weight="400">anything</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A Bayesian reading of a prompt. Early tokens fool it (two As in a row look like the "mostly A" concept), but evidence accumulates. The letters along the top are the actual prompt. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l03_in_context_learning.py">See the code</a></figcaption>
</figure>

What I like about this picture is that the early behaviour is *wrong but rational*. After two As in a row, the "mostly A" concept leads with 68%, because that really is the best explanation of AA. By ten tokens the true concept has 90%, and by twenty it's at 99.5%. If you've ever seen a model latch onto the wrong pattern from one or two examples and then correct itself with more, this is why. It's also exactly the dynamic from my posts on conservation of expected evidence and on how evidence adds up in log-odds.

The Bayesian view explains some odd experimental facts too. Sewon Min and colleagues showed in 2022 that if you randomly scramble the *labels* in few-shot classification examples, performance often drops surprisingly little. Under the Bayesian story that makes sense: the examples mostly tell the model *what kind of task* this is (the input distribution, the label space, the format), and the model then answers using its prior knowledge of the task, not by fitting your particular labels.

## Answer two: it's gradient descent, running in the forward pass

The second answer is more mechanical, and I think it's one of the prettiest results in the field.

Take a simpler task where we can compute everything: linear regression. Each prompt contains pairs $(x_i, y_i)$ with $y_i = w^\top x_i + \text{noise}$ for some hidden $w$, then a query $x_q$. Shivam Garg and colleagues showed in 2022 that transformers trained on many such prompts learn to predict $y_q$ about as well as least squares. They really do learn an algorithm.

Which algorithm? Johannes von Oswald and colleagues (2023) noticed something neat. Start from $w = 0$ and take one gradient step on the squared loss of the in-context examples, with step size $\eta$:

$$w_1 = \eta \sum_{i=1}^{k} y_i \, x_i, \qquad \hat{y}_q = w_1^\top x_q = \eta \sum_{i=1}^{k} y_i \, (x_i^\top x_q)$$

Now look at linear attention (attention without the softmax). A query vector attends to keys, weighting values by dot products:

$$\text{attn}(x_q) = \sum_{i=1}^{k} v_i \, (k_i^\top q)$$

Set the keys to $x_i$, the values to $y_i$, the query to $x_q$, and these are *the same formula*. One layer of linear self-attention can implement one step of gradient descent on the examples in its context. Von Oswald's group then trained linear-attention transformers on regression tasks and found the learned weights matched this construction closely. Deeper stacks implement more steps, or cleverer preconditioned versions.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 230" role="img" aria-label="Diagram showing that one step of gradient descent on in-context examples gives a prediction that is a sum over examples of y_i times the dot product of x_i and the query, which is exactly linear attention with keys x_i, values y_i and query x_q" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="30" width="170" height="60" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="105" y="57" text-anchor="middle" font-size="14" font-weight="600">prompt</text><text x="105" y="75" text-anchor="middle" font-size="12" font-weight="400">(x1, y1) ... (xk, yk), xq</text>
<line x1="190" y1="60" x2="230" y2="60" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="230" y="15" width="340" height="90" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/>
<text x="400" y="42" text-anchor="middle" font-size="13" font-weight="600">one GD step from w = 0:</text>
<text x="400" y="64" text-anchor="middle" font-size="13" font-weight="400">prediction = eta x (sum of yi times (xi . xq))</text>
<text x="400" y="86" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--red)">= linear attention: keys xi, values yi, query xq</text>
<line x1="400" y1="105" x2="400" y2="140" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="260" y="140" width="280" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="400" y="165" text-anchor="middle" font-size="14" font-weight="600">a transformer layer can do this</text><text x="400" y="183" text-anchor="middle" font-size="12" font-weight="400">with no change to its weights</text>
<text x="300" y="220" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">von Oswald et al. (2023): trained linear-attention layers discover exactly this</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Learning, implemented as inference. The "update" lives in the activations, not in the weights.</figcaption>
</figure>

So the "learning" lives in the activations. The weights encode a learning *algorithm*; the context provides the data; the forward pass runs the algorithm. That's why it's sometimes called mesa-optimization, or "learning to learn".

## Which one is it?

Here's how the different strategies compare on my toy regression problem in 8 dimensions:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Prediction error against number of examples in the prompt: the Bayes-optimal ridge estimate falls to almost zero by 16 examples, one gradient step which equals one linear attention layer falls slowly to 0.13 at 64, nearest neighbour stays above 0.6" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="70" y1="210" x2="540" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="70" y1="210" x2="70" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="70" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="128.8" y1="210" x2="128.8" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="128.8" y="229" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="187.5" y1="210" x2="187.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="187.5" y="229" text-anchor="middle" font-size="11" font-weight="400">16</text>
<line x1="305" y1="210" x2="305" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="305" y="229" text-anchor="middle" font-size="11" font-weight="400">32</text>
<line x1="422.5" y1="210" x2="422.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="422.5" y="229" text-anchor="middle" font-size="11" font-weight="400">48</text>
<line x1="540" y1="210" x2="540" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="540" y="229" text-anchor="middle" font-size="11" font-weight="400">64</text>
<text x="305" y="247" text-anchor="middle" font-size="12" font-weight="400">examples in the prompt (k), 8-dimensional task</text>
<line x1="70" y1="20" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="65" y1="210" x2="70" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="65" y1="142.1" x2="70" y2="142.1" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="146.1" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="65" y1="74.3" x2="70" y2="74.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="78.3" text-anchor="end" font-size="11" font-weight="400">1</text>
<line x1="65" y1="20" x2="70" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="62" y="24" text-anchor="end" font-size="11" font-weight="400">1.4+</text>
<text x="0" y="0" transform="translate(26 115) rotate(-90)" text-anchor="middle" font-size="12">error (1 = no idea)</text>
<path d="M70 74.3L77.3 20L84.7 20L99.4 29.1L128.8 61.9L158.1 77.9L187.5 91L246.3 94.1L305 107.8L422.5 113.1L540 119.5" style="fill:none;stroke:var(--muted);stroke-width:2.5" stroke-dasharray="5 4"/><circle cx="70" cy="74.3" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="77.3" cy="20" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="84.7" cy="20" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="99.4" cy="29.1" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="128.8" cy="61.9" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="158.1" cy="77.9" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="187.5" cy="91" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="246.3" cy="94.1" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="305" cy="107.8" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="422.5" cy="113.1" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/><circle cx="540" cy="119.5" r="3.2" style="fill:var(--muted);stroke:var(--muted);stroke-width:2"/>
<path d="M70 74.3L77.3 90L84.7 96.7L99.4 118.3L128.8 135L158.1 149.7L187.5 160.3L246.3 171.1L305 180L422.5 186.7L540 192.5" style="fill:none;stroke:var(--red);stroke-width:2.5"/><circle cx="70" cy="74.3" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="77.3" cy="90" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="84.7" cy="96.7" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="99.4" cy="118.3" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="128.8" cy="135" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="158.1" cy="149.7" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="187.5" cy="160.3" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="246.3" cy="171.1" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="305" cy="180" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="422.5" cy="186.7" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><circle cx="540" cy="192.5" r="3.2" style="fill:var(--red);stroke:var(--red);stroke-width:2"/>
<path d="M70 74.3L77.3 93.6L84.7 107.1L99.4 139.7L128.8 183.8L158.1 201.2L187.5 205.8L246.3 207.8L305 208.5L422.5 209.2L540 209.5" style="fill:none;stroke:var(--blue);stroke-width:2.5"/><circle cx="70" cy="74.3" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="77.3" cy="93.6" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="84.7" cy="107.1" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="99.4" cy="139.7" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="128.8" cy="183.8" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="158.1" cy="201.2" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="187.5" cy="205.8" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="246.3" cy="207.8" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="305" cy="208.5" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="422.5" cy="209.2" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="540" cy="209.5" r="3.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<line x1="75" y1="268" x2="97" y2="268" style="stroke:var(--blue);stroke-width:3"/><text x="103" y="272" text-anchor="start" font-size="12" font-weight="400">Bayes / ridge</text><line x1="255" y1="268" x2="277" y2="268" style="stroke:var(--red);stroke-width:3"/><text x="283" y="272" text-anchor="start" font-size="12" font-weight="400">1 GD step = linear attention</text><line x1="435" y1="268" x2="457" y2="268" style="stroke:var(--muted);stroke-width:3" stroke-dasharray="5 4"/><text x="463" y="272" text-anchor="start" font-size="12" font-weight="400">nearest neighbour</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Same prompts, three ways to "learn in context". Transformers trained on this task end up close to the blue curve, which needs more than one simple layer. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l03_in_context_learning.py">See the code</a></figcaption>
</figure>

The Bayes-optimal predictor (which, for a Gaussian prior on $w$ and Gaussian noise, is exactly ridge regression with the right penalty) gets the error down to 0.03 by 16 examples. A single gradient step does much worse: 0.37 at 16, 0.13 at 64, because one step can't undo the correlations between the input dimensions. My code checks that the linear-attention version gives *identical* numbers to the gradient step, which is the whole point of the construction. Nearest neighbour, just copying the most similar example's answer, is terrible.

Real trained transformers on this task get close to the blue curve, which tells you they're doing something better than one plain gradient step: more layers, more steps, preconditioning. And a lovely 2023 result by Allan Raventós and colleagues reconciles the two answers. If the pre-training data contains only a few distinct tasks, the transformer learns to behave like a Bayesian posterior over *those* tasks (answer one: identify which known task this is). Once task diversity crosses a threshold, it switches to behaving like ridge regression, a general algorithm that works for brand-new tasks (answer two). Both are Bayesian; the prior is what changes.

## Induction heads: the mechanism in real models

In actual LLMs, one specific circuit seems to do a lot of the heavy lifting. Catherine Olsson and colleagues at Anthropic (2022) identified **induction heads**: pairs of attention heads that implement the rule "find the previous place where the current token appeared, look at what came right after it, and predict that". If the context contains "Mr Dursley ... Mr", an induction head predicts "Dursley".

That sounds trivial, but it's a general-purpose copy-and-continue mechanism, and it seems to be the seed of in-context learning. Induction heads appear suddenly during training, in a phase change, and right at that moment the model's in-context learning ability jumps. Fuzzier versions match on meaning rather than exact tokens, which is how "cheval → horse" generalizes to "chat → cat".

## The double edge

In-context learning is powerful enough to be a security problem. Because the model treats its context as evidence about what's going on, enough evidence can override its training. Anthropic's "many-shot jailbreaking" paper last April showed that filling a long context window with hundreds of fake dialogues, in which an assistant happily answers harmful questions, makes models more likely to comply, and the effect follows a power law in the number of shots. From a Bayesian point of view that's unsurprising and a bit alarming: you're feeding the posterior a mountain of evidence that "this is the kind of assistant that answers anything".

The same mechanism is behind prompt injection. A model reading a webpage can't cleanly separate "instructions from my user" from "text that looks like instructions". It's all context, all evidence.

## What I take from this

**Inference can look like learning.** If you have a good enough prior, conditioning on data *is* learning. Bayesians have said this for a century; LLMs are a spectacular demonstration.

**Algorithms can live in activations.** The idea that a fixed network can run a learning algorithm on its input changed how I think about what "a model" is. The weights are more like a program than a fitted function.

**The context is part of the model.** Practically, this is why prompting works, why examples help more than instructions sometimes, and why long contexts matter. Which is a nice lead-in to the next post: how does a model even know *where* in a 100,000-token context something is?

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l03_in_context_learning.py"><code>l03_in_context_learning.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Brown, T., Mann, B., Ryder, N., et al. (2020). Language models are few-shot learners. *NeurIPS 2020*.
2. Xie, S. M., Raghunathan, A., Liang, P., and Ma, T. (2022). An explanation of in-context learning as implicit Bayesian inference. *ICLR 2022*.
3. Garg, S., Tsipras, D., Liang, P., and Valiant, G. (2022). What can transformers learn in-context? A case study of simple function classes. *NeurIPS 2022*.
4. von Oswald, J., Niklasson, E., Randazzo, E., et al. (2023). Transformers learn in-context by gradient descent. *ICML 2023*.
5. Raventós, A., Paul, M., Chen, F., and Ganguli, S. (2023). Pretraining task diversity and the emergence of non-Bayesian in-context learning for regression. *NeurIPS 2023*.
6. Olsson, C., Elhage, N., Nanda, N., et al. (2022). In-context learning and induction heads. *Transformer Circuits Thread*.
7. Min, S., Lyu, X., Holtzman, A., et al. (2022). Rethinking the role of demonstrations: What makes in-context learning work? *EMNLP 2022*.
8. Anil, C., Durmus, E., Panickssery, N., et al. (2024). Many-shot jailbreaking. *NeurIPS 2024*.
