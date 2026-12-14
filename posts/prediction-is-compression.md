[category]: <> (LLMs)
[date]: <> (2025/02/12)
[title]: <> (Cross-Entropy, Arithmetic Coding and Bits per Byte (Predicting the next word is compressing the world))
[pandoc]: <> (--mathjax)

When people first hear how a language model is trained, the reaction is usually some version of "that's it?". You show it text, it guesses the next token, you nudge the weights so the right token gets a bit more probability. Repeat a few trillion times. How does *that* produce something that can write code, explain tax law, or argue about philosophy?

The answer that finally made it click for me is an old one, from Claude Shannon in 1948: **prediction and compression are the same thing**. A model that predicts text well can compress it well, and to compress text well you have to understand whatever produced it. Grammar, facts, arithmetic, the way people argue, the way a function is likely to end. Everything that makes the next word less surprising is something you can exploit to save bits.

This post is about that equivalence, made precise, and about a slightly embarrassing experiment I did with my own blog.

## Bits are surprise

Shannon's key definition: if an event has probability $p$, observing it gives you $-\log_2 p$ bits of information. A fair coin flip is 1 bit. A one-in-a-million event is about 20 bits. The **entropy** of a source is the average surprise:

$$H(P) = -\sum_x P(x) \log_2 P(x)$$

and the source coding theorem says you can't losslessly compress the source below $H(P)$ bits per symbol on average, and you can get arbitrarily close.

But you never know the true distribution $P$ of English. You have a model $Q$. If you build a code using $Q$, your average code length is the **cross-entropy**

$$H(P, Q) = -\sum_x P(x) \log_2 Q(x) = H(P) + D_{\mathrm{KL}}(P \,\|\, Q)$$

That decomposition is the whole story of language-model training in one line. The cross-entropy loss that every LLM minimizes is literally "how many bits would this model need to encode the training text". The irreducible part, $H(P)$, is the $E$ from the scaling-law post. Everything above it is the KL divergence: the wasted bits caused by the model's beliefs being wrong. Training a language model *is* building a better compressor.

A tiny example from my code: if the true distribution over four symbols is $(1/2, 1/4, 1/8, 1/8)$, its entropy is 1.75 bits. Using a uniform model costs 2 bits per symbol. The 0.25-bit difference is exactly the KL divergence, the price of a lazy model.

## Arithmetic coding: from probabilities to actual bits

This isn't just an analogy. There's a concrete algorithm, **arithmetic coding**, that turns any sequence of predictions into an actual compressed file, within a couple of bits of the ideal total.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Arithmetic coding: the interval from 0 to 1 is split by the model probabilities of the first word; choosing the word the shrinks the interval to its half, which is then split again by the probabilities of the next word, and choosing dog leaves an interval of width 0.3" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="40" y="30" text-anchor="start" font-size="12" font-weight="600">step 1: p(first word)</text>
<rect x="40" y="50" width="260" height="40" style="fill:var(--yellow-soft);stroke:var(--divider);stroke-width:1.5"/><text x="170" y="75" text-anchor="middle" font-size="12" font-weight="600">the 0.5</text><rect x="300" y="50" width="156" height="40" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="378" y="75" text-anchor="middle" font-size="12" font-weight="400">a 0.3</text><rect x="456" y="50" width="104" height="40" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="508" y="75" text-anchor="middle" font-size="12" font-weight="400">cat 0.2</text>
<line x1="40" y1="90" x2="40" y2="130" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<line x1="300" y1="90" x2="560" y2="130" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="3 3"/>
<text x="40" y="150" text-anchor="start" font-size="12" font-weight="600">step 2: p(next word | the), zoomed in</text>
<rect x="40" y="160" width="52" height="40" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="66" y="185" text-anchor="middle" font-size="12" font-weight="400">cat 0.1</text><rect x="92" y="160" width="312" height="40" style="fill:var(--yellow-soft);stroke:var(--divider);stroke-width:1.5"/><text x="248" y="185" text-anchor="middle" font-size="12" font-weight="600">dog 0.6</text><rect x="404" y="160" width="156" height="40" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="482" y="185" text-anchor="middle" font-size="12" font-weight="400">end 0.3</text>
<text x="300" y="235" text-anchor="middle" font-size="13" font-weight="600" style="fill:var(--muted)">final interval width = 0.5 x 0.6 = 0.3, so about -log2(0.3) = 1.7 bits pin it down</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Arithmetic coding turns probabilities into bits. Every word you predicted well costs few bits; every surprise costs many. The total is exactly the model's cross-entropy on the text.</figcaption>
</figure>

Start with the interval $[0, 1)$. Split it according to the model's probabilities for the first symbol, and zoom into the piece for the symbol that actually occurred. Split *that* piece according to the model's prediction for the second symbol, given the first. Keep going. At the end, you have a tiny interval whose width is the product of all the probabilities the model assigned to what actually happened, and you need about $-\log_2(\text{width})$ bits to point to a number inside it.

So the compressed length of a text $x_1, \dots, x_n$ is

$$\text{bits} \approx -\sum_{t=1}^{n} \log_2 Q(x_t \mid x_{<t})$$

which is the model's training loss times the number of tokens (converted to bits). The decoder runs the *same* model, makes the same predictions, and reverses the process. As long as both sides have the model, you can losslessly compress anything it predicts well.

## The experiment with my own blog

I wanted to see this with my own eyes, so I took the twenty probability posts on this blog (about 184 KB of markdown, with the diagrams stripped out) and compressed them two ways. First with standard tools: gzip, bz2 and xz at their maximum settings. Then with tiny adaptive "language models" that predict each character from the previous $k$ characters, learning as they go, and charging $-\log_2 p$ bits for each actual character. That charge is exactly what an arithmetic coder would pay.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="Bits per byte needed to compress twenty probability posts: gzip 3.05, xz 2.70, bz2 2.47, and adaptive context models from 4.85 bits at order 0 down to 2.46 bits at order 4, rising slightly to 2.52 at order 5" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="180" y="32" text-anchor="end" font-size="12" font-weight="400">gzip -9</text><rect x="190" y="19" width="219.3" height="18" rx="2" style="fill:var(--muted)" opacity="0.8"/><text x="415.3" y="32" text-anchor="start" font-size="12" font-weight="600">3.05</text><text x="180" y="58" text-anchor="end" font-size="12" font-weight="400">xz -9</text><rect x="190" y="45" width="194.2" height="18" rx="2" style="fill:var(--muted)" opacity="0.8"/><text x="390.2" y="58" text-anchor="start" font-size="12" font-weight="600">2.70</text><text x="180" y="84" text-anchor="end" font-size="12" font-weight="400">bz2 -9</text><rect x="190" y="71" width="177.5" height="18" rx="2" style="fill:var(--muted)" opacity="0.8"/><text x="373.5" y="84" text-anchor="start" font-size="12" font-weight="600">2.46</text><text x="180" y="110" text-anchor="end" font-size="12" font-weight="400">order 0 (letters only)</text><rect x="190" y="97" width="348.9" height="18" rx="2" style="fill:var(--blue)"/><text x="544.9" y="110" text-anchor="start" font-size="12" font-weight="600">4.85</text><text x="180" y="136" text-anchor="end" font-size="12" font-weight="400">order 1</text><rect x="190" y="123" width="271.1" height="18" rx="2" style="fill:var(--blue)"/><text x="467.1" y="136" text-anchor="start" font-size="12" font-weight="600">3.77</text><text x="180" y="162" text-anchor="end" font-size="12" font-weight="400">order 2</text><rect x="190" y="149" width="216.9" height="18" rx="2" style="fill:var(--blue)"/><text x="412.9" y="162" text-anchor="start" font-size="12" font-weight="600">3.01</text><text x="180" y="188" text-anchor="end" font-size="12" font-weight="400">order 3</text><rect x="190" y="175" width="184.1" height="18" rx="2" style="fill:var(--blue)"/><text x="380.1" y="188" text-anchor="start" font-size="12" font-weight="600">2.56</text><text x="180" y="214" text-anchor="end" font-size="12" font-weight="600">order 4</text><rect x="190" y="201" width="177.4" height="18" rx="2" style="fill:var(--green)"/><text x="373.4" y="214" text-anchor="start" font-size="12" font-weight="600">2.46</text><text x="180" y="240" text-anchor="end" font-size="12" font-weight="400">order 5</text><rect x="190" y="227" width="181.7" height="18" rx="2" style="fill:var(--blue)"/><text x="377.7" y="240" text-anchor="start" font-size="12" font-weight="600">2.52</text>
<line x1="190" y1="255" x2="550" y2="255" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="190" y1="255" x2="190" y2="260" style="stroke:var(--muted);stroke-width:1.5"/><text x="190" y="274" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="262" y1="255" x2="262" y2="260" style="stroke:var(--muted);stroke-width:1.5"/><text x="262" y="274" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="334" y1="255" x2="334" y2="260" style="stroke:var(--muted);stroke-width:1.5"/><text x="334" y="274" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="406" y1="255" x2="406" y2="260" style="stroke:var(--muted);stroke-width:1.5"/><text x="406" y="274" text-anchor="middle" font-size="11" font-weight="400">3</text>
<line x1="478" y1="255" x2="478" y2="260" style="stroke:var(--muted);stroke-width:1.5"/><text x="478" y="274" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="550" y1="255" x2="550" y2="260" style="stroke:var(--muted);stroke-width:1.5"/><text x="550" y="274" text-anchor="middle" font-size="11" font-weight="400">5</text>
<text x="370" y="292" text-anchor="middle" font-size="12" font-weight="400">bits per byte (8 = no compression)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">My twenty probability posts (184 KB of text). A predictor that just looks at the previous four characters already matches bz2. Longer contexts start to hurt: too few examples of each one. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l02_compression.py">See the code</a></figcaption>
</figure>

An order-0 model, which only knows how common each letter is, needs 4.85 bits per byte. Knowing the previous character gets you to 3.77. By order 4 (the previous four characters) the model needs 2.46 bits per byte, which beats gzip (3.05) and xz (2.70) and ties bz2. And at order 5 it gets *worse*, 2.52, because my blog isn't big enough: most 5-character contexts have only been seen a couple of times, so the model can't estimate their next-character distributions well.

That last detail is the whole motivation for neural language models in miniature. A count-based model treats "the posterior" and "the posterior's" as unrelated contexts. A neural network can *generalize*, sharing statistical strength between similar contexts, so it can use long contexts without drowning in sparsity. That's what lets real models get far lower. Shannon's own experiments in 1951, where people guessed the next letter of English text, suggested the entropy of English is somewhere around one bit per character, and large modern models reach well under one bit per byte on ordinary English text.

## A compressor that knows physics

In 2023, Grégoire Delétang and colleagues at DeepMind pushed this to a slightly absurd conclusion. They used Chinchilla 70B, trained only on text, as the predictor inside an arithmetic coder, and compressed *images* and *audio*, feeding the raw bytes in as if they were text. It compressed ImageNet image patches to 43.4% of their size (PNG manages 58.5%) and LibriSpeech audio to 16.4% (FLAC: 30.3%). A model that had never been trained on pixels beat the specialised formats, because it had learned to spot general patterns in byte sequences in context.

The flip side is also true: any compressor is a generative model. You can sample from gzip by decoding random bits. The samples are terrible, because gzip's "beliefs" about text are shallow. The quality of samples and the quality of compression are the same thing, measured differently.

This is why some people (going back to Marcus Hutter's prize for compressing Wikipedia, launched in 2006) argue that compression is a decent operational definition of intelligence. I'm not fully convinced, but I find it a much more useful frame than "it's just autocomplete". Autocomplete that compresses all of human writing to near its entropy has to model an awful lot of the world.

## Tokens make comparisons tricky

One annoying practical detail. LLMs don't predict characters; they predict **tokens**, chunks produced by algorithms like byte-pair encoding (Sennrich and colleagues, 2016), which repeatedly merge the most frequent pairs of symbols. A modern tokenizer might have 100,000 to 200,000 tokens, and a typical English token is around four characters.

That means "loss per token" isn't comparable between models with different tokenizers. A model with bigger tokens has fewer, harder predictions to make. The clean fix is to report **bits per byte**: total bits divided by the number of UTF-8 bytes of the text. That's why I used bits per byte above, and why careful papers do too.

Tokenizers also leave strange fingerprints. Rare tokens that barely appeared in training (the famous "SolidGoldMagikarp" glitch tokens from 2023) can make models behave bizarrely. Numbers chopped into odd chunks make arithmetic harder. And languages that the tokenizer serves badly, like Vietnamese with its diacritics, get split into more tokens, so the same sentence costs more compute and more money. Byte-level models such as Meta's Byte Latent Transformer, from December, try to get rid of the fixed tokenizer by grouping bytes dynamically, spending more compute where the next byte is hard to predict, which is a very compression-flavoured idea.

## What I take from this

**The loss function is a bit count.** Every time you see a training curve for an LLM, you're looking at the size of a compressed file going down. I find that weirdly grounding.

**Understanding is whatever saves bits.** A model doesn't need an explicit goal of learning chemistry. If knowing chemistry makes chemistry papers more predictable, gradient descent will pay for it in saved bits. That's the real answer to "how does next-token prediction produce reasoning": because reasoning is predictive.

**Generalization is the whole game.** My order-5 model got worse with more context, because it couldn't share information between contexts. Every interesting thing about neural language models is, at bottom, a better way to share statistical strength. Which, if you read my post on hierarchical models, is a very Bayesian idea.

Next time: what happens when you put examples *inside* the context, and the model seems to learn from them without changing a single weight.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l02_compression.py"><code>l02_compression.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27, 379-423 and 623-656.
2. Shannon, C. E. (1951). Prediction and entropy of printed English. *Bell System Technical Journal*, 30(1), 50-64.
3. Witten, I. H., Neal, R. M., and Cleary, J. G. (1987). Arithmetic coding for data compression. *Communications of the ACM*, 30(6), 520-540.
4. Delétang, G., Ruoss, A., Duquenne, P.-A., et al. (2024). Language modeling is compression. *ICLR 2024*.
5. Sennrich, R., Haddow, B., and Birch, A. (2016). Neural machine translation of rare words with subword units. *ACL 2016*.
6. Pagnoni, A., Pasunuru, R., Rodriguez, P., et al. (2024). Byte Latent Transformer: Patches scale better than tokens. *arXiv:2412.09871*.
7. Hutter, M. (2005). *Universal Artificial Intelligence*. Springer. (And the Hutter Prize, prize.hutter1.net.)
8. MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.
