[category]: <> (Cryptography)
[date]: <> (2026/02/17)
[title]: <> (Homomorphic Encryption, Secure Multiparty Computation and Private Analytics (Computing on data you cannot see))
[pandoc]: <> (--mathjax)

Here's a question I get asked at work more and more, in different disguises. Three banks want to know if the same people are opening mule accounts at all of them. None of them is allowed to hand its customer list to the others. Can they find the overlap anyway?

Or: a hospital wants a model trained on patient records it can't send to the cloud. Or: an app wants to check your phone number against a spam database without learning who's calling you.

For most of the history of cryptography, the answer was "no". Encryption protected data at rest and in transit, but the moment you wanted to *do* anything with it, you had to decrypt it, and whoever decrypted it saw everything. This last post in my cryptography series (for now) is about the two ideas that changed that answer to "yes, slowly". I think they're the most underrated technologies in the whole field, and the ones that will matter most for anyone working with sensitive data.

## Encryption that respects arithmetic

Start with something that sounds like a bug. Textbook RSA has a funny property: if you multiply two ciphertexts, you get an encryption of the product of the plaintexts.

$$E(m_1) \cdot E(m_2) = m_1^e m_2^e = (m_1 m_2)^e = E(m_1 m_2) \bmod N$$

That's a **homomorphism**: an operation on ciphertexts that corresponds to an operation on plaintexts. Pascal Paillier found a scheme in 1999 that does the same thing for *addition*, which turns out to be much more useful:

$$E(m_1) \cdot E(m_2) = E(m_1 + m_2), \qquad E(m)^k = E(k \cdot m)$$

In my toy Paillier code, three bank balances (1,200, 3,400 and 560) are encrypted separately. Someone who has none of the keys multiplies the ciphertexts together and hands back the result. Decrypted, it's 5,160. Raising one ciphertext to the power 3 gives an encryption of 3,600. The person doing the arithmetic never sees a single number.

Additions plus multiplication by known constants already cover a lot: sums, averages, weighted scores, linear models, voting. But to compute *anything* (comparisons, neural network layers, any program at all) you need both addition and multiplication of encrypted values, as many times as you like. That's **fully homomorphic encryption** (FHE), and for 30 years nobody knew if it was even possible.

## Gentry's trick, and why noise is the whole story

In 2009, Craig Gentry, then a PhD student at Stanford, showed that it is. Today's schemes (BGV, BFV, CKKS, TFHE) are mostly built on Learning With Errors, the lattice problem from my March post. And that brings back our old friend, noise.

Remember: an LWE ciphertext hides the message behind a small error term. Decryption works as long as the error stays below $q/4$. Add two ciphertexts and their errors add too. Multiply them and the errors multiply, which is much worse. Every operation eats into the noise budget:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="Noise in a toy LWE ciphertext grows steadily with the number of additions, crossing the decryption limit of 832 after about 159 additions" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="80" y="20" width="470" height="52.5" style="fill:var(--red-soft)"/>
<line x1="80" y1="210" x2="550" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="210" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="80" y="229" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="197.5" y1="210" x2="197.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="197.5" y="229" text-anchor="middle" font-size="11" font-weight="400">50</text>
<line x1="315" y1="210" x2="315" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="315" y="229" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="432.5" y1="210" x2="432.5" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="432.5" y="229" text-anchor="middle" font-size="11" font-weight="400">150</text>
<line x1="550" y1="210" x2="550" y2="215" style="stroke:var(--muted);stroke-width:1.5"/><text x="550" y="229" text-anchor="middle" font-size="11" font-weight="400">200</text>
<text x="315" y="247" text-anchor="middle" font-size="12" font-weight="400">number of ciphertexts added together</text>
<line x1="80" y1="20" x2="80" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="75" y1="210" x2="80" y2="210" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="214" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="75" y1="143.9" x2="80" y2="143.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="147.9" text-anchor="end" font-size="11" font-weight="400">400</text>
<line x1="75" y1="72.5" x2="80" y2="72.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="76.5" text-anchor="end" font-size="11" font-weight="400">832</text>
<line x1="75" y1="28.3" x2="80" y2="28.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="72" y="32.3" text-anchor="end" font-size="11" font-weight="400">1100</text>
<text x="0" y="0" transform="translate(36 115) rotate(-90)" text-anchor="middle" font-size="12">noise size</text>
<line x1="80" y1="72.5" x2="550" y2="72.5" style="stroke:var(--red);stroke-width:2" stroke-dasharray="6 4"/>
<path d="M82.4 205.5L91.8 208.5L101.2 199.3L110.6 199.8L120 186.9L129.4 180.3L138.8 175.6L148.1 174L157.6 165.1L167 160.9L176.4 160.6L185.8 166.1L195.1 157.8L204.6 154L214 160.8L223.4 144.9L232.8 146.6L242.2 150.2L251.6 156.8L261 153.5L270.4 151.5L279.8 145.6L289.2 138.1L298.6 125.6L308 118.1L317.4 111.7L326.8 112.5L336.2 106.2L345.5 106.4L355 102.4L364.3 101.3L373.8 96.3L383.2 95L392.6 102.1L402 98.8L411.4 83.6L420.8 90.4L430.2 95L439.6 93.7L449 79.6L458.4 69.2L467.8 59.7L477.2 57.7L486.6 51.2L496 44L505.4 38L514.8 38.5L524.2 32.9L533.6 36.4L543 38.7" style="fill:none;stroke:var(--blue);stroke-width:2.2"/>
<circle cx="82.4" cy="205.5" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="91.8" cy="208.5" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="101.2" cy="199.3" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="110.6" cy="199.8" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="120" cy="186.9" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="129.4" cy="180.3" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="138.8" cy="175.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="148.1" cy="174" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="157.6" cy="165.1" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="167" cy="160.9" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="176.4" cy="160.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="185.8" cy="166.1" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="195.1" cy="157.8" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="204.6" cy="154" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="214" cy="160.8" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="223.4" cy="144.9" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="232.8" cy="146.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="242.2" cy="150.2" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="251.6" cy="156.8" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="261" cy="153.5" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="270.4" cy="151.5" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="279.8" cy="145.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="289.2" cy="138.1" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="298.6" cy="125.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="308" cy="118.1" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="317.4" cy="111.7" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="326.8" cy="112.5" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="336.2" cy="106.2" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="345.5" cy="106.4" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="355" cy="102.4" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="364.3" cy="101.3" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="373.8" cy="96.3" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="383.2" cy="95" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="392.6" cy="102.1" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="402" cy="98.8" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="411.4" cy="83.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="420.8" cy="90.4" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="430.2" cy="95" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="439.6" cy="93.7" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="449" cy="79.6" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="458.4" cy="69.2" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="467.8" cy="59.7" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="477.2" cy="57.7" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="486.6" cy="51.2" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="496" cy="44" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="505.4" cy="38" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="514.8" cy="38.5" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="524.2" cy="32.9" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="533.6" cy="36.4" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="543" cy="38.7" r="2.6" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="88" y="36" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">decryption fails up here</text>
<line x1="453.7" y1="210" x2="453.7" y2="72.5" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="2 3"/>
<text x="447.7" y="202" text-anchor="end" font-size="12" font-weight="600">159</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Every operation adds noise. Additions are cheap; multiplications are far worse. Bootstrapping is the trick that resets the noise so you can keep going. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/c7_computing_on_secrets.py">See the code</a></figcaption>
</figure>

In my toy version with a small starting noise, adding ciphertexts together makes the noise climb steadily: about 27 for one ciphertext, 60 after 10, about 300 after 50. (It grows almost in proportion to the number of additions here, because every toy ciphertext reuses the same public error terms, so their errors pile up in the same direction.) Somewhere around 159 additions it crosses the limit of 832, and the result decrypts to garbage. With multiplications, you'd hit the wall after only a handful of steps.

Gentry's real insight was **bootstrapping**. Decryption is itself a computation. So if a scheme can evaluate its own decryption circuit homomorphically, using an *encryption* of the secret key, you can take a noisy ciphertext and produce a fresh one encrypting the same message with low noise. You "refresh" the ciphertext without ever decrypting it. Repeat whenever the noise gets high, and you can compute forever. He called it, beautifully, a way of letting a worker assemble jewellery inside a locked glove box.

The catch is cost. Bootstrapping was originally absurdly slow, something like half an hour per operation in early implementations. It's gotten many orders of magnitude faster since, but FHE is still typically thousands to millions of times slower than computing on plaintext, depending on the task. That's why it's showing up first in narrow, high-value lookups rather than general computing.

## Where it's already running

This isn't a lab curiosity anymore, which still surprises people when I mention it.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Homomorphic encryption flow: the client encrypts its query, the server computes on the ciphertext with its own data without ever decrypting, and only the client can decrypt the answer" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="30" width="150" height="56" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="95" y="55" text-anchor="middle" font-size="14" font-weight="600">your phone</text><text x="95" y="73" text-anchor="middle" font-size="12" font-weight="400">holds the secret key</text>
<rect x="225" y="30" width="150" height="56" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="300" y="55" text-anchor="middle" font-size="14" font-weight="600">encrypted query</text><text x="300" y="73" text-anchor="middle" font-size="12" font-weight="400">Enc(x)</text>
<rect x="430" y="30" width="150" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="505" y="55" text-anchor="middle" font-size="14" font-weight="600">server</text><text x="505" y="73" text-anchor="middle" font-size="12" font-weight="400">has the database f</text>
<line x1="170" y1="58" x2="225" y2="58" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<line x1="375" y1="58" x2="430" y2="58" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<line x1="505" y1="86" x2="505" y2="140" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<rect x="395" y="140" width="190" height="56" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="490" y="165" text-anchor="middle" font-size="14" font-weight="600">compute on ciphertext</text><text x="490" y="183" text-anchor="middle" font-size="12" font-weight="400">Enc(f(x)), never sees x</text>
<line x1="395" y1="168" x2="345" y2="168" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<rect x="195" y="140" width="150" height="56" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="270" y="165" text-anchor="middle" font-size="14" font-weight="600">encrypted answer</text><text x="270" y="183" text-anchor="middle" font-size="12" font-weight="400">Enc(f(x))</text>
<line x1="195" y1="168" x2="170" y2="168" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<rect x="20" y="140" width="150" height="56" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="95" y="165" text-anchor="middle" font-size="14" font-weight="600">decrypt</text><text x="95" y="183" text-anchor="middle" font-size="12" font-weight="400">f(x), only you</text>
<text x="300" y="228" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">the server does real work but learns nothing about x, or about f(x)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">This is roughly what Apple does for Live Caller ID Lookup: the server answers a question about your phone number without learning the number.</figcaption>
</figure>

Apple uses homomorphic encryption in iOS 18 for Live Caller ID Lookup: your phone asks a server about an incoming number, and the server answers without learning the number. The same machinery powers Enhanced Visual Search in Photos, which matches landmarks against a server-side database without the server seeing your photo. Apple open-sourced its Swift implementation of the BFV scheme, and gave a talk about the deployment at Real World Crypto in 2025. Microsoft Edge has used homomorphic encryption since 2021 to check your saved passwords against breach databases without revealing them. Google's open-source libraries and compilers for FHE are aimed at the same kind of private lookups.

In every case the pattern is the same: a small query, a big private database on the other side, and a question whose answer is a few bits. That's exactly where today's FHE is fast enough.

## The other road: splitting secrets

There's a completely different approach that's often far faster: **secure multiparty computation** (MPC). Instead of one party computing on ciphertexts, you split each secret into random-looking shares and let several parties compute together.

The simplest version is additive secret sharing. To share a value $x$ among three parties, pick two random numbers and set the third so they add up:

$$x = x_1 + x_2 + x_3 \bmod p$$

Each share on its own is uniformly random and reveals nothing. But sums are easy: if everyone adds up their shares of different secrets locally, the sums of shares are shares of the sum. In my code, three banks each hold a confidential exposure figure. They split them, exchange shares, add locally, and publish only the final sums. The reconstructed total is exactly right (157,750,000 in the toy example), and every intermediate number anyone saw was indistinguishable from noise. Multiplications need a bit of interaction between the parties, but protocols for that have existed since the 1980s (Yao's garbled circuits, the GMW and BGW protocols).

MPC has a long list of real deployments. Danish farmers used it in 2008 to run a sugar-beet auction without revealing their bids. Boston's Women's Workforce Council used it to measure gender pay gaps across companies that wouldn't share raw salary data. Cryptocurrency custodians use MPC to sign transactions without any single machine ever holding the full key. And private set intersection, the "which customers do we have in common" problem, has become a practical building block for fraud detection and ad measurement.

The trust model is different from FHE. You're assuming that not all the parties collude. That's a real assumption, and in banking it's one regulators would want spelled out. But it's often a reasonable one, and much cheaper computationally.

## What I take from this

**Privacy and utility aren't always a trade-off.** I used to think of data protection as a tax on analysis: more privacy, less insight. These tools break that frame. The question becomes *who* learns *what*, and the answer can be "everyone learns only the result".

**Noise again.** The same thing that made LWE secure in March is what limits FHE now. Noise hides secrets, and noise is what you have to manage to compute on them. I love that the same idea appears on both sides.

**Start narrow.** The successful deployments all compute one small, well-defined function on a big private dataset. That's the lesson I'd give anyone in a bank thinking about this: don't try to encrypt the data warehouse. Find the one question that matters and protect that.

That wraps up this run of cryptography posts: from curves and lattices, through quantum deadlines and broken dice, to backdoors and private computation. Thanks for coming along. I'll probably drift back to probability next, though honestly the two were never that far apart.

<p class="code-note"><span class="code-tag">Code</span> The toy implementations and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/c7_computing_on_secrets.py"><code>c7_computing_on_secrets.py</code></a> in this blog's GitHub repo. Toy sizes only, never for real use.</p>

**References**

1. Gentry, C. (2009). Fully homomorphic encryption using ideal lattices. *Proceedings of the 41st ACM Symposium on Theory of Computing (STOC)*, 169-178.
2. Paillier, P. (1999). Public-key cryptosystems based on composite degree residuosity classes. *EUROCRYPT '99*, 223-238.
3. Brakerski, Z., Gentry, C., and Vaikuntanathan, V. (2014). (Leveled) fully homomorphic encryption without bootstrapping. *ACM Transactions on Computation Theory*, 6(3), 1-36.
4. Yao, A. C. (1986). How to generate and exchange secrets. *27th IEEE Symposium on Foundations of Computer Science*, 162-167.
5. Bogetoft, P., Christensen, D. L., Damgård, I., et al. (2009). Secure multiparty computation goes live. *Financial Cryptography and Data Security*, 325-343.
6. Apple Machine Learning Research (2024). Combining machine learning and homomorphic encryption in the Apple ecosystem.
7. Lapets, A., Jansen, F., Albab, K. D., et al. (2018). Accessible privacy-preserving web-based data analysis for assessing and addressing economic inequalities. *ACM COMPASS*.
