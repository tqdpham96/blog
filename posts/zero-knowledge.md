[category]: <> (Cryptography)
[date]: <> (2025/08/12)
[title]: <> (Zero-Knowledge Proofs, Fiat-Shamir and the Schwartz-Zippel Lemma (Proving it without showing it))
[pandoc]: <> (--mathjax)

This summer, "prove you're over 18" suddenly went from an abstract privacy debate to something millions of people actually ran into. The UK's age checks for adult sites kicked in on July 25. In mid-July the European Commission released a blueprint for an EU age-verification app, with zero-knowledge proofs listed as work in progress. And on July 3, Google open-sourced the zero-knowledge proof libraries it built for age checks in Google Wallet.

So zero-knowledge proofs, which I first met as a slightly mind-bending topic in a complexity theory course, are now something regulators write into documents. That felt like a good excuse to go back to the math. Because the math here is genuinely strange, and I think most people (including a lot of engineers) haven't seen why it works.

The claim sounds impossible: I can convince you that I know a secret, and you learn *nothing* about the secret. Not "a little". Nothing, in a precise mathematical sense.

## What "zero knowledge" actually means

Goldwasser, Micali and Rackoff defined it in 1985, and the definition is the clever part. A proof system for a statement has to satisfy three things:

- **Completeness**: if the statement is true and I'm honest, you accept.
- **Soundness**: if the statement is false, I can't make you accept, except with tiny probability.
- **Zero knowledge**: whatever you see during the interaction, you could have *generated yourself* without me.

That last one is the twist. How do you formalize "learned nothing"? You say: there is a **simulator**, an algorithm that doesn't know the secret, which produces fake conversations that are indistinguishable from real ones. If you could have produced the transcript on your own, then the transcript can't contain anything you didn't already know.

## The smallest example I know: Schnorr

Let $g$ generate a group of prime order $q$ (in my toy code: the order-1019 subgroup of the integers mod 2039, with $g = 4$). I know a secret $x$, and everybody knows $y = g^x$. I want to prove I know $x$ without revealing it.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 300" role="img" aria-label="The Schnorr identification protocol as a sequence: the prover commits to t, the verifier sends a random challenge c, the prover answers s, and the verifier checks g to the s equals t times y to the c" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="40" y="15" width="150" height="44" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="115" y="34" text-anchor="middle" font-size="14" font-weight="600">Prover (Peggy)</text><text x="115" y="52" text-anchor="middle" font-size="12" font-weight="400">knows x with y = gˣ</text>
<rect x="410" y="15" width="150" height="44" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="485" y="34" text-anchor="middle" font-size="14" font-weight="600">Verifier (Victor)</text><text x="485" y="52" text-anchor="middle" font-size="12" font-weight="400">knows only y</text>
<line x1="115" y1="59" x2="115" y2="285" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="4 4"/>
<line x1="485" y1="59" x2="485" y2="285" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="4 4"/>
<text x="115" y="88" text-anchor="middle" font-size="12" font-weight="400">pick random r, t = gʳ</text>
<line x1="125" y1="105" x2="475" y2="105" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<text x="300" y="98" text-anchor="middle" font-size="13" font-weight="600">1. commitment t</text>
<line x1="475" y1="155" x2="125" y2="155" marker-end="url(#ah)" style="stroke:var(--green);stroke-width:1.5"/>
<text x="300" y="148" text-anchor="middle" font-size="13" font-weight="600">2. random challenge c</text>
<text x="115" y="190" text-anchor="middle" font-size="12" font-weight="400">s = r + c·x  (mod q)</text>
<line x1="125" y1="207" x2="475" y2="207" marker-end="url(#ah)" style="stroke:var(--blue);stroke-width:1.5"/>
<text x="300" y="200" text-anchor="middle" font-size="13" font-weight="600">3. response s</text>
<rect x="395" y="232" width="180" height="46" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="485" y="252" text-anchor="middle" font-size="14" font-weight="600">check: gˢ = t · yᶜ</text><text x="485" y="270" text-anchor="middle" font-size="12" font-weight="400">accept if equal</text>
<text x="115" y="250" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">r hides x completely</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Three messages. The response s mixes the secret with fresh randomness, so on its own it is just a random number.</figcaption>
</figure>

Three messages. I pick a random $r$ and send $t = g^r$. You send a random challenge $c$. I reply with $s = r + cx \bmod q$. You check

$$g^s = t \cdot y^c$$

which holds because $g^{r + cx} = g^r (g^x)^c$. Completeness is just algebra.

**Soundness** comes from a neat trick called special soundness. Suppose I could answer two different challenges $c_1 \ne c_2$ for the same commitment $t$. Then $s_1 - s_2 = (c_1 - c_2)x$, so

$$x = \frac{s_1 - s_2}{c_1 - c_2} \bmod q$$

In other words, anyone who can answer more than one challenge must actually know $x$, because $x$ can be *extracted* from their answers. My code does exactly that: rewinding a prover to answer challenges 5 and 17 for the same $t$ spits out the secret, 655. If you don't know $x$, you can prepare for at most one challenge, and with $q$ possible challenges you get caught with probability $1 - 1/q$ each round.

**Zero knowledge** is the beautiful part. Here's the simulator: pick $c$ and $s$ at random first, then *set* $t = g^s \cdot y^{-c}$. The triple $(t, c, s)$ passes the check by construction, and the simulator never touched $x$. And the distribution is identical to real runs: in both cases $t$ is uniform over the group, $c$ is uniform, and $s$ is whatever is forced by the other two.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 290" role="img" aria-label="Left: histograms of commitments from real proofs and from simulated proofs made without the secret look the same. Right: the chance of cheating falls as one half to the k for one-bit challenges and as one over 1019 to the k for full challenges" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="50" y1="190" x2="280" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="50" y1="190" x2="50" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="50" y="209" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="164.9" y1="190" x2="164.9" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="164.9" y="209" text-anchor="middle" font-size="11" font-weight="400">1019</text>
<line x1="280" y1="190" x2="280" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="280" y="209" text-anchor="middle" font-size="11" font-weight="400">2039</text>
<text x="165" y="227" text-anchor="middle" font-size="12" font-weight="400">commitment value t</text>
<line x1="50" y1="30" x2="50" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="45" y1="190" x2="50" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="42" y="194" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="45" y1="110" x2="50" y2="110" style="stroke:var(--muted);stroke-width:1.5"/><text x="42" y="114" text-anchor="end" font-size="11" font-weight="400">800</text>
<line x1="45" y1="30" x2="50" y2="30" style="stroke:var(--muted);stroke-width:1.5"/><text x="42" y="34" text-anchor="end" font-size="11" font-weight="400">1600</text>
<rect x="51" y="62.2" width="4.8" height="127.8" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="55.8" y="65.1" width="4.8" height="124.9" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="62.5" y="80.7" width="4.8" height="109.3" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="67.3" y="81.2" width="4.8" height="108.8" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="74" y="76.4" width="4.8" height="113.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="78.8" y="73" width="4.8" height="117" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="85.5" y="98.4" width="4.8" height="91.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="90.3" y="106.2" width="4.8" height="83.8" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="97" y="87.3" width="4.8" height="102.7" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="101.8" y="89.1" width="4.8" height="100.9" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="108.5" y="83.4" width="4.8" height="106.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="113.3" y="81.5" width="4.8" height="108.5" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="120" y="95.3" width="4.8" height="94.7" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="124.8" y="98.4" width="4.8" height="91.6" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="131.5" y="91.8" width="4.8" height="98.2" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="136.3" y="85.4" width="4.8" height="104.6" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="143" y="86.8" width="4.8" height="103.2" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="147.8" y="86.3" width="4.8" height="103.7" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="154.5" y="101.3" width="4.8" height="88.7" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="159.3" y="104.1" width="4.8" height="85.9" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="166" y="78.4" width="4.8" height="111.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="170.8" y="80.5" width="4.8" height="109.5" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="177.5" y="94.4" width="4.8" height="95.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="182.3" y="96.9" width="4.8" height="93.1" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="189" y="87.5" width="4.8" height="102.5" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="193.8" y="87.7" width="4.8" height="102.3" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="200.5" y="85.4" width="4.8" height="104.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="205.3" y="79" width="4.8" height="111" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="212" y="94.8" width="4.8" height="95.2" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="216.8" y="94.3" width="4.8" height="95.7" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="223.5" y="95.7" width="4.8" height="94.3" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="228.3" y="96" width="4.8" height="94" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="235" y="85.3" width="4.8" height="104.7" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="239.8" y="74.9" width="4.8" height="115.1" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="246.5" y="99.8" width="4.8" height="90.2" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="251.3" y="105.3" width="4.8" height="84.7" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="258" y="98.4" width="4.8" height="91.6" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="262.8" y="96.4" width="4.8" height="93.6" rx="2" style="fill:var(--yellow)" opacity="0.9"/><rect x="269.5" y="116.7" width="4.8" height="73.3" rx="2" style="fill:var(--blue)" opacity="0.8"/><rect x="274.3" y="118.7" width="4.8" height="71.3" rx="2" style="fill:var(--yellow)" opacity="0.9"/>
<text x="165" y="18" text-anchor="middle" font-size="12" font-weight="600">real vs simulated transcripts</text>
<line x1="350" y1="190" x2="570" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="350" y1="190" x2="350" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="350" y="209" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="400.8" y1="190" x2="400.8" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="400.8" y="209" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="457.2" y1="190" x2="457.2" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="457.2" y="209" text-anchor="middle" font-size="11" font-weight="400">20</text>
<line x1="513.6" y1="190" x2="513.6" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="513.6" y="209" text-anchor="middle" font-size="11" font-weight="400">30</text>
<line x1="570" y1="190" x2="570" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="570" y="209" text-anchor="middle" font-size="11" font-weight="400">40</text>
<text x="460" y="227" text-anchor="middle" font-size="12" font-weight="400">rounds k</text>
<line x1="350" y1="30" x2="350" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="345" y1="30" x2="350" y2="30" style="stroke:var(--muted);stroke-width:1.5"/><text x="342" y="34" text-anchor="end" font-size="11" font-weight="400">1</text>
<line x1="345" y1="83.3" x2="350" y2="83.3" style="stroke:var(--muted);stroke-width:1.5"/><text x="342" y="87.3" text-anchor="end" font-size="11" font-weight="400">1e-40</text>
<line x1="345" y1="136.7" x2="350" y2="136.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="342" y="140.7" text-anchor="end" font-size="11" font-weight="400">1e-80</text>
<line x1="345" y1="190" x2="350" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="342" y="194" text-anchor="end" font-size="11" font-weight="400">1e-120</text>
<path d="M350 30.4L355.6 30.8L361.3 31.2L366.9 31.6L372.6 32L378.2 32.4L383.8 32.8L389.5 33.2L395.1 33.6L400.8 34L406.4 34.4L412.1 34.8L417.7 35.2L423.3 35.6L429 36L434.6 36.4L440.3 36.8L445.9 37.2L451.5 37.6L457.2 38L462.8 38.4L468.5 38.8L474.1 39.2L479.7 39.6L485.4 40L491 40.4L496.7 40.8L502.3 41.2L507.9 41.6L513.6 42L519.2 42.4L524.9 42.8L530.5 43.2L536.2 43.6L541.8 44L547.4 44.4L553.1 44.9L558.7 45.3L564.4 45.7L570 46.1" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M350 34L355.6 38L361.3 42L366.9 46L372.6 50.1L378.2 54.1L383.8 58.1L389.5 62.1L395.1 66.1L400.8 70.1L406.4 74.1L412.1 78.1L417.7 82.1L423.3 86.2L429 90.2L434.6 94.2L440.3 98.2L445.9 102.2L451.5 106.2L457.2 110.2L462.8 114.2L468.5 118.2L474.1 122.3L479.7 126.3L485.4 130.3L491 134.3L496.7 138.3L502.3 142.3L507.9 146.3L513.6 150.3L519.2 154.3L524.9 158.3L530.5 162.4L536.2 166.4L541.8 170.4L547.4 174.4L553.1 178.4L558.7 182.4L564.4 186.4L570 190" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="460" y="18" text-anchor="middle" font-size="12" font-weight="600">chance a cheater survives</text>
<text x="565" y="58" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">1-bit challenges</text>
<text x="420" y="170" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">full challenges</text>
<line x1="60" y1="234" x2="82" y2="234" style="stroke:var(--blue);stroke-width:3"/><text x="88" y="238" text-anchor="start" font-size="12" font-weight="400">real proofs (uses x)</text><line x1="60" y1="252" x2="82" y2="252" style="stroke:var(--yellow);stroke-width:3"/><text x="88" y="256" text-anchor="start" font-size="12" font-weight="400">simulator (never sees x)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">One run of 20,000 transcripts each with p = 2039, q = 1019. You cannot tell which pile came from someone who knows the secret. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/c4_zero_knowledge.py">See the code</a></figcaption>
</figure>

On the left, 20,000 real transcripts against 20,000 simulated ones. Same shape. If you hand me a pile, I can't tell which one came from someone who knows the secret. On the right, how fast a cheater's luck runs out. With one-bit challenges (the classic "Ali Baba's cave" setup) you need about 40 rounds to get down to a one-in-a-trillion chance. With full-size challenges you're there in four.

One small honest caveat: Schnorr's simulator works for a verifier who picks $c$ honestly at random. Getting zero knowledge against verifiers who choose $c$ cleverly takes more work. In practice, this is exactly the gap that the next trick closes.

## Removing the verifier: Fiat-Shamir

Interaction is annoying. You can't post an interactive proof on a blockchain or attach it to a credential. In 1986, Fiat and Shamir suggested something almost cheeky: replace the verifier's random challenge with a hash of everything said so far.

$$c = H(t \,\|\, \text{message})$$

The prover can't choose $t$ after seeing $c$, because $c$ depends on $t$. Now the whole proof is just $(t, s)$, and anyone can check it later. If the message is a document, you've just invented the Schnorr signature, which (via its cousin EdDSA) signs a huge fraction of the world's software updates and SSH logins.

Proving Fiat-Shamir secure needs a model where the hash behaves like a truly random function (the "random oracle model"). It's mostly fine in practice. But it bites when implementers forget to hash *everything*. The "Frozen Heart" bugs found in 2022 in several real proof systems were exactly this: a value left out of the hash let attackers forge proofs. The math was sound; the transcript wasn't fully bound.

## Proving huge things with polynomials

Schnorr proves one fact about one exponent. Modern systems (zk-SNARKs, STARKs) prove things like "I ran this million-step program correctly", or "this passport signature is valid and the birth date in it is before 2007", without revealing the passport. How?

The workhorse is a humble lemma about polynomials. **Schwartz-Zippel**: if $f$ is a nonzero polynomial of degree $d$ over a field $\mathbb{F}$, and you pick $z$ uniformly at random, then

$$\Pr\big[f(z) = 0\big] \le \frac{d}{|\mathbb{F}|}$$

So if two different polynomials of degree $d$ agree at a random point, that's a fluke with probability at most $d/|\mathbb{F}|$. In my toy test with $d = 10$ over a field of size 1019, the bound is about 1%, and two different polynomials agreed at a random point only 0.08% of the time. In real systems the field has around $2^{255}$ elements, so the chance is effectively zero.

The strategy is then: encode the whole computation as polynomial identities (every gate in the circuit becomes a constraint, the constraints become "this polynomial vanishes on these points"), commit to the polynomials, and let the verifier check them at one random point. A few field elements stand in for millions of constraints. Add some randomness to blind the polynomials and you get zero knowledge too. It still feels like a magic trick to me every time.

## Where this is going in the world

Age verification is the visible case right now, but the pattern is general. Everywhere we currently prove something by **revealing a document** (an ID card, a bank statement, a payslip), zero knowledge lets you reveal a **single bit derived from it** instead. "Over 18." "Income above the threshold." "Not on the sanctions list." "Has a valid licence."

From where I sit in banking, that's a big deal. Know-your-customer processes collect mountains of personal data mostly to answer yes/no questions. Every copy is a liability: a breach target, a compliance cost. A world where the answer travels without the data is strictly better on paper.

I do want to be careful, though. Zero knowledge hides *what's inside* the proof. It doesn't hide *that* you made one, or to whom. If every site needs an age proof, an issuer that sees every request, or proofs that are linkable across sites, can still build a profile. Privacy groups have been making exactly that point about the EU blueprint, and they're right that the surrounding system matters as much as the math. A perfect proof inside a leaky protocol is still a leaky protocol.

## What I take from this

**"Learned nothing" can be a theorem.** The simulator idea, that you could have faked the conversation yourself, is one of my favourite definitions in all of computer science. It turns a fuzzy notion into something you can prove.

**Randomness is a substitute for trust.** The verifier's coin flips are what force the prover to be honest. Fiat-Shamir replaces those coins with a hash, but the principle is the same: unpredictability makes cheating expensive.

**Polynomials are compression for truth.** Schwartz-Zippel lets one random evaluation stand in for a million checks. Same spirit as sampling in statistics: you don't check everything, you check one random thing that a liar couldn't have prepared for.

<p class="code-note"><span class="code-tag">Code</span> The toy implementations and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/c4_zero_knowledge.py"><code>c4_zero_knowledge.py</code></a> in this blog's GitHub repo. Toy sizes only, never for real use.</p>

**References**

1. Goldwasser, S., Micali, S., and Rackoff, C. (1989). The knowledge complexity of interactive proof systems. *SIAM Journal on Computing*, 18(1), 186-208. (Conference version: STOC 1985.)
2. Schnorr, C. P. (1991). Efficient signature generation by smart cards. *Journal of Cryptology*, 4(3), 161-174.
3. Fiat, A., and Shamir, A. (1986). How to prove yourself: Practical solutions to identification and signature problems. In *CRYPTO '86*, 186-194. Springer.
4. Schwartz, J. T. (1980). Fast probabilistic algorithms for verification of polynomial identities. *Journal of the ACM*, 27(4), 701-717.
5. Thaler, J. (2022). *Proofs, Arguments, and Zero-Knowledge*. Foundations and Trends in Privacy and Security.
6. Google (2025). Opening up zero-knowledge proof technology to promote privacy in age assurance. Google blog, July 3.
7. European Commission (2025). Commission makes available an age-verification blueprint. July 14.
