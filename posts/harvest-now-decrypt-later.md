[category]: <> (Cryptography)
[date]: <> (2025/06/10)
[title]: <> (Shor's Algorithm, Mosca's Inequality and the Post-Quantum Migration (Harvest now, decrypt later))
[pandoc]: <> (--mathjax)

A few weeks ago Craig Gidney at Google Quantum AI put out a paper that I've now read three times. The headline: RSA-2048 could be factored in under a week by a quantum computer with fewer than a million noisy qubits. In 2019, Gidney and Ekerå had estimated about 20 million qubits (for an 8-hour run). Before that, around 2012, people were talking about a billion.

Nobody has a machine anywhere near a million good-enough qubits today. So you might shrug and say: fine, wake me up when they do. This post is about why that's the wrong reaction, and why I think it's one of the most interesting risk-management problems in the world right now. It's also the post in this series closest to my day job, because banks are exactly the kind of place where this problem bites.

## What Shor actually does

Let's get the math straight first, because it's usually described as "quantum computers try all the answers at once", which is not really what happens.

Shor's algorithm reduces factoring to **finding a period**. Take the number you want to factor, $N$, and a random $a$ that shares no factor with it. The sequence

$$f(x) = a^x \bmod N$$

is periodic: there's some smallest $r$ with $a^r \equiv 1 \pmod N$. If $r$ is even and you're not unlucky, then $a^{r/2}$ is a square root of 1 that isn't $\pm 1$, so

$$(a^{r/2} - 1)(a^{r/2} + 1) \equiv 0 \pmod N$$

and $\gcd(a^{r/2} \pm 1, N)$ hands you the factors. That part is pure classical number theory from the 1970s. The hard part is finding $r$ when $N$ has 617 digits.

That's where the quantum computer comes in. You put a register into a superposition of all $x$ from 0 to $Q - 1$, compute $f(x)$ into a second register, and apply the **quantum Fourier transform** to the first one. Waves for different $x$ interfere: they cancel out everywhere except at frequencies that match the period. When you measure, you get a value $y$ that is very likely close to a multiple of $Q/r$:

$$\frac{y}{Q} \approx \frac{k}{r}$$

for some unknown $k$. Continued fractions then recover $r$ from a few such measurements. So the quantum computer isn't trying every answer. It's doing one Fourier transform on an exponentially large vector, which is something only interference can do cheaply.

I simulated the whole pipeline classically for $N = 221$ with $a = 2$:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 330" role="img" aria-label="Top: the sequence 2 to the x mod 221 repeats with period 24. Bottom: after the quantum Fourier transform, measurement outcomes cluster in sharp peaks at multiples of 65536 divided by 24" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="55" y1="130" x2="575" y2="130" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="55" y1="130" x2="55" y2="135" style="stroke:var(--muted);stroke-width:1.5"/><text x="55" y="149" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="228.3" y1="130" x2="228.3" y2="135" style="stroke:var(--muted);stroke-width:1.5"/><text x="228.3" y="149" text-anchor="middle" font-size="11" font-weight="400">24</text>
<line x1="401.7" y1="130" x2="401.7" y2="135" style="stroke:var(--muted);stroke-width:1.5"/><text x="401.7" y="149" text-anchor="middle" font-size="11" font-weight="400">48</text>
<line x1="575" y1="130" x2="575" y2="135" style="stroke:var(--muted);stroke-width:1.5"/><text x="575" y="149" text-anchor="middle" font-size="11" font-weight="400">72</text>
<line x1="55" y1="20" x2="55" y2="130" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="50" y1="130" x2="55" y2="130" style="stroke:var(--muted);stroke-width:1.5"/><text x="47" y="134" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="50" y1="20.5" x2="55" y2="20.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="47" y="24.5" text-anchor="end" font-size="11" font-weight="400">220</text>
<text x="61" y="24" text-anchor="start" font-size="12" font-weight="600">2 to the x, mod 221</text>
<line x1="228.3" y1="20" x2="228.3" y2="130" style="stroke:var(--red);stroke-width:1.2" stroke-dasharray="4 4"/><line x1="401.7" y1="20" x2="401.7" y2="130" style="stroke:var(--red);stroke-width:1.2" stroke-dasharray="4 4"/>
<path d="M55 129.5L62.2 129L69.4 128L76.7 126L83.9 122L91.1 114.1L98.3 98.1L105.6 66.3L112.8 112.6L120 95.2L127.2 60.3L134.4 100.6L141.7 71.3L148.9 122.5L156.1 115.1L163.3 100.1L170.6 70.3L177.8 120.5L185 111.1L192.2 92.2L199.4 54.3L206.7 88.7L213.9 47.4L221.1 74.8L228.3 129.5L235.6 129L242.8 128L250 126L257.2 122L264.4 114.1L271.7 98.1L278.9 66.3L286.1 112.6L293.3 95.2L300.6 60.3L307.8 100.6L315 71.3L322.2 122.5L329.4 115.1L336.7 100.1L343.9 70.3L351.1 120.5L358.3 111.1L365.6 92.2L372.8 54.3L380 88.7L387.2 47.4L394.4 74.8L401.7 129.5L408.9 129L416.1 128L423.3 126L430.6 122L437.8 114.1L445 98.1L452.2 66.3L459.4 112.6L466.7 95.2L473.9 60.3L481.1 100.6L488.3 71.3L495.6 122.5L502.8 115.1L510 100.1L517.2 70.3L524.4 120.5L531.7 111.1L538.9 92.2L546.1 54.3L553.3 88.7L560.6 47.4L567.8 74.8L575 129.5" style="fill:none;stroke:var(--blue);stroke-width:1.3"/>
<circle cx="55" cy="129.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="62.2" cy="129" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="69.4" cy="128" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="76.7" cy="126" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="83.9" cy="122" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="91.1" cy="114.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="98.3" cy="98.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="105.6" cy="66.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="112.8" cy="112.6" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="120" cy="95.2" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="127.2" cy="60.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="134.4" cy="100.6" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="141.7" cy="71.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="148.9" cy="122.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="156.1" cy="115.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="163.3" cy="100.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="170.6" cy="70.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="177.8" cy="120.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="185" cy="111.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="192.2" cy="92.2" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="199.4" cy="54.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="206.7" cy="88.7" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="213.9" cy="47.4" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="221.1" cy="74.8" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="228.3" cy="129.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="235.6" cy="129" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="242.8" cy="128" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="250" cy="126" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="257.2" cy="122" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="264.4" cy="114.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="271.7" cy="98.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="278.9" cy="66.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="286.1" cy="112.6" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="293.3" cy="95.2" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="300.6" cy="60.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="307.8" cy="100.6" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="315" cy="71.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="322.2" cy="122.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="329.4" cy="115.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="336.7" cy="100.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="343.9" cy="70.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="351.1" cy="120.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="358.3" cy="111.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="365.6" cy="92.2" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="372.8" cy="54.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="380" cy="88.7" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="387.2" cy="47.4" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="394.4" cy="74.8" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="401.7" cy="129.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="408.9" cy="129" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="416.1" cy="128" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="423.3" cy="126" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="430.6" cy="122" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="437.8" cy="114.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="445" cy="98.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="452.2" cy="66.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="459.4" cy="112.6" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="466.7" cy="95.2" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="473.9" cy="60.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="481.1" cy="100.6" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="488.3" cy="71.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="495.6" cy="122.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="502.8" cy="115.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="510" cy="100.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="517.2" cy="70.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="524.4" cy="120.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="531.7" cy="111.1" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="538.9" cy="92.2" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="546.1" cy="54.3" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="553.3" cy="88.7" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="560.6" cy="47.4" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="567.8" cy="74.8" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/><circle cx="575" cy="129.5" r="2.2" style="fill:var(--blue);stroke:var(--blue);stroke-width:2"/>
<text x="315" y="164" text-anchor="middle" font-size="12" font-weight="400">x (the pattern repeats every 24 steps)</text>
<line x1="55" y1="280" x2="575" y2="280" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="55" y1="280" x2="55" y2="285" style="stroke:var(--muted);stroke-width:1.5"/><text x="55" y="299" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="185" y1="280" x2="185" y2="285" style="stroke:var(--muted);stroke-width:1.5"/><text x="185" y="299" text-anchor="middle" font-size="11" font-weight="400">Q/4</text>
<line x1="315" y1="280" x2="315" y2="285" style="stroke:var(--muted);stroke-width:1.5"/><text x="315" y="299" text-anchor="middle" font-size="11" font-weight="400">Q/2</text>
<line x1="445" y1="280" x2="445" y2="285" style="stroke:var(--muted);stroke-width:1.5"/><text x="445" y="299" text-anchor="middle" font-size="11" font-weight="400">3Q/4</text>
<line x1="575" y1="280" x2="575" y2="285" style="stroke:var(--muted);stroke-width:1.5"/><text x="575" y="299" text-anchor="middle" font-size="11" font-weight="400">Q</text>
<text x="315" y="317" text-anchor="middle" font-size="12" font-weight="400">measured value y, with Q = 65536</text>
<line x1="55" y1="280" x2="55" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="76.7" y1="280" x2="76.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="98.3" y1="280" x2="98.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="120" y1="280" x2="120" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="141.7" y1="280" x2="141.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="163.3" y1="280" x2="163.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="185" y1="280" x2="185" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="206.7" y1="280" x2="206.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="228.3" y1="280" x2="228.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="250" y1="280" x2="250" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="271.7" y1="280" x2="271.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="293.3" y1="280" x2="293.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="315" y1="280" x2="315" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="336.7" y1="280" x2="336.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="358.3" y1="280" x2="358.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="380" y1="280" x2="380" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="401.7" y1="280" x2="401.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="423.3" y1="280" x2="423.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="445" y1="280" x2="445" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="466.7" y1="280" x2="466.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="488.3" y1="280" x2="488.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="510" y1="280" x2="510" y2="205.9" style="stroke:var(--green);stroke-width:3"/><line x1="531.7" y1="280" x2="531.7" y2="229.3" style="stroke:var(--green);stroke-width:3"/><line x1="553.3" y1="280" x2="553.3" y2="229.3" style="stroke:var(--green);stroke-width:3"/>
<text x="61" y="189" text-anchor="start" font-size="12" font-weight="600">after the Fourier transform: 24 sharp peaks</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Shor in miniature for N = 221. The quantum part only finds the period; a bit of classical number theory then turns 24 into the factors 13 and 17. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/c3_shor_and_mosca.py">See the code</a></figcaption>
</figure>

The sequence $2^x \bmod 221$ repeats every 24 steps. After the Fourier transform, all the probability piles up in 24 spikes near multiples of $65536/24 \approx 2730.7$. My simulated "shots" measured $y = 27308$ (which is about $5/12$ of $Q$, so it only reveals a divisor of the period), then $16384$ ($1/4$), then $57344$ ($7/8$). Taking the least common multiple of the denominators gives 24 after three measurements. Then $2^{12} \bmod 221 = 118$, and $\gcd(117, 221) = 13$, $\gcd(119, 221) = 17$. Done.

The same trick, with a bit more care, solves discrete logarithms. That includes the elliptic curve ones from my January post. Every public-key scheme that most of the internet uses today (RSA, Diffie-Hellman, ECDH, ECDSA) falls to this one algorithm. Symmetric crypto like AES mostly survives; Grover's algorithm only gives a square-root speedup, so you double the key length and move on.

## The ghost in the timeline

Here's the uncomfortable bit. You don't need a quantum computer today to be hurt by one tomorrow. An adversary can record encrypted traffic now, store it cheaply, and decrypt it whenever the machine shows up. "Harvest now, decrypt later." If what you sent is still sensitive on that day, it's exposed retroactively, and there's nothing you can do about it after the fact.

Michele Mosca turned this into a very clean inequality. Let

- $x$ = how long your data has to stay secret (its shelf life),
- $y$ = how long it will take you to migrate to quantum-safe crypto,
- $z$ = how long until a cryptographically relevant quantum computer exists.

Then you have a problem if

$$x + y > z$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Mosca timeline: data with a 10 year shelf life plus a 7 year migration needs protection until 2042. A quantum computer arriving in 2035 or 2040 exposes it; one arriving in 2045 does not" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="130" y1="200" x2="570" y2="200" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="130" y1="200" x2="130" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="130" y="219" text-anchor="middle" font-size="11" font-weight="400">2025</text>
<line x1="211.5" y1="200" x2="211.5" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="211.5" y="219" text-anchor="middle" font-size="11" font-weight="400">2030</text>
<line x1="293" y1="200" x2="293" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="293" y="219" text-anchor="middle" font-size="11" font-weight="400">2035</text>
<line x1="374.4" y1="200" x2="374.4" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="374.4" y="219" text-anchor="middle" font-size="11" font-weight="400">2040</text>
<line x1="455.9" y1="200" x2="455.9" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="455.9" y="219" text-anchor="middle" font-size="11" font-weight="400">2045</text>
<line x1="537.4" y1="200" x2="537.4" y2="205" style="stroke:var(--muted);stroke-width:1.5"/><text x="537.4" y="219" text-anchor="middle" font-size="11" font-weight="400">2050</text>
<text x="120" y="44" text-anchor="end" font-size="12" font-weight="600">migration (y)</text>
<text x="120" y="79" text-anchor="end" font-size="12" font-weight="600">shelf life (x)</text>
<rect x="130" y="30" width="114.1" height="22" rx="2" style="fill:var(--yellow)"/>
<text x="187" y="46" text-anchor="middle" font-size="12" font-weight="600">7 years to switch</text>
<rect x="244.1" y="65" width="163" height="22" rx="2" style="fill:var(--blue)" opacity="0.85"/>
<text x="325.6" y="81" text-anchor="middle" font-size="12" font-weight="600">last data still secret 10 more years</text>
<line x1="407" y1="20" x2="407" y2="112" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="3 3"/>
<text x="412" y="108" text-anchor="start" font-size="11" font-weight="400">2042</text>
<line x1="293" y1="128" x2="293" y2="200" style="stroke:var(--red);stroke-width:2.5"/><circle cx="293" cy="128" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="302" y="132" text-anchor="start" font-size="12" font-weight="600">in 10 years: exposed</text><line x1="374.4" y1="152" x2="374.4" y2="200" style="stroke:var(--red);stroke-width:2.5"/><circle cx="374.4" cy="152" r="5" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="383.4" y="156" text-anchor="start" font-size="12" font-weight="600">in 15 years: exposed</text><line x1="455.9" y1="176" x2="455.9" y2="200" style="stroke:var(--green);stroke-width:2.5"/><circle cx="455.9" cy="176" r="5" style="fill:var(--green);stroke:var(--green);stroke-width:2"/><text x="464.9" y="180" text-anchor="start" font-size="12" font-weight="600">in 20 years: safe</text>
<text x="120" y="160" text-anchor="end" font-size="12" font-weight="600">quantum computer</text>
<text x="120" y="176" text-anchor="end" font-size="12" font-weight="600">arrives (z)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">If x + y is bigger than z, you are already late. Traffic recorded today gets decrypted the day the machine is switched on. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/c3_shor_and_mosca.py">See the code</a></figcaption>
</figure>

The example I put in the code: data with a 10-year shelf life and a 7-year migration needs protection until 2042. If the quantum computer arrives in 10 or 15 years, you're exposed. Only at 20 years are you fine. And here's what I find really striking: $z$ is the only one of the three you can't control, and it's the one people spend all their time arguing about. Meanwhile $x$ is often longer than people think (mortgage records, health data, state secrets, the identities of informants) and $y$ is *always* longer than people think.

## Why the "when" keeps moving

You might think $z$ is about hardware: build more qubits, done. But look at how the estimates fell:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Published estimates of physical qubits needed to break RSA-2048 fell from about a billion in 2012 to 20 million in 2019 to under a million in 2025" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="110" y1="190" x2="530" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="162.5" y1="190" x2="162.5" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="162.5" y="209" text-anchor="middle" font-size="11" font-weight="400">2012</text>
<line x1="267.5" y1="190" x2="267.5" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="267.5" y="209" text-anchor="middle" font-size="11" font-weight="400">2016</text>
<line x1="372.5" y1="190" x2="372.5" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="372.5" y="209" text-anchor="middle" font-size="11" font-weight="400">2020</text>
<line x1="477.5" y1="190" x2="477.5" y2="195" style="stroke:var(--muted);stroke-width:1.5"/><text x="477.5" y="209" text-anchor="middle" font-size="11" font-weight="400">2024</text>
<text x="320" y="227" text-anchor="middle" font-size="12" font-weight="400">year of the estimate</text>
<line x1="110" y1="20" x2="110" y2="190" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="105" y1="190" x2="110" y2="190" style="stroke:var(--muted);stroke-width:1.5"/><text x="102" y="194" text-anchor="end" font-size="11" font-weight="400">100k</text>
<line x1="105" y1="152.2" x2="110" y2="152.2" style="stroke:var(--muted);stroke-width:1.5"/><text x="102" y="156.2" text-anchor="end" font-size="11" font-weight="400">1M</text>
<line x1="105" y1="114.4" x2="110" y2="114.4" style="stroke:var(--muted);stroke-width:1.5"/><text x="102" y="118.4" text-anchor="end" font-size="11" font-weight="400">10M</text>
<line x1="105" y1="76.7" x2="110" y2="76.7" style="stroke:var(--muted);stroke-width:1.5"/><text x="102" y="80.7" text-anchor="end" font-size="11" font-weight="400">100M</text>
<line x1="105" y1="38.9" x2="110" y2="38.9" style="stroke:var(--muted);stroke-width:1.5"/><text x="102" y="42.9" text-anchor="end" font-size="11" font-weight="400">1B</text>
<text x="0" y="0" transform="translate(66 105) rotate(-90)" text-anchor="middle" font-size="12">physical qubits (log)</text>
<path d="M162.5 38.9L346.3 103.1L503.8 152.2" style="fill:none;stroke:var(--red);stroke-width:2.5" stroke-dasharray="6 4"/>
<circle cx="162.5" cy="38.9" r="6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="172.5" y="30.9" text-anchor="start" font-size="12" font-weight="600">about 1 billion</text><circle cx="346.3" cy="103.1" r="6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="356.3" y="95.1" text-anchor="start" font-size="12" font-weight="600">20 million</text><circle cx="503.8" cy="152.2" r="6" style="fill:var(--red);stroke:var(--red);stroke-width:2"/><text x="493.8" y="174.2" text-anchor="end" font-size="12" font-weight="600">under 1 million</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Better algorithms and error correction, not bigger machines, did most of this. The target keeps moving closer. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/c3_shor_and_mosca.py">See the code</a></figcaption>
</figure>

Most of that 1000x drop came from algorithms and error-correction cleverness, not from bigger machines. Gidney's 2025 paper combines approximate residue arithmetic, a denser way of storing idle logical qubits (yoked surface codes), and "magic state cultivation" to cut the overhead. Meanwhile the hardware people are steadily improving error rates. The two curves are moving towards each other from both ends.

Is it 2030? 2040? Never? Honestly, I don't know, and neither does anyone else. Surveys of experts give a wide spread. But notice that a probability distribution over $z$ is all you need for Mosca's inequality to bite. If there's even a 10-20% chance that $z$ is under 15 years, and your $x + y$ is 17, then in expectation you're carrying a big tail risk. In banking we'd never accept that for credit risk. I don't see why we'd accept it for cryptographic risk.

## What the migration actually looks like

The good news is that the standards exist now. NIST published FIPS 203 (ML-KEM, from lattices, which I wrote about in March), FIPS 204 (ML-DSA signatures, also lattices) and FIPS 205 (SLH-DSA, hash-based signatures) in August 2024. And in a draft transition plan last November (IR 8547), NIST proposed that RSA-2048 and 256-bit elliptic curves be deprecated after 2030 and disallowed entirely after 2035. That's a regulatory $z$, whatever the physical one is.

Key exchange is moving fastest, for exactly the harvest-now reason: it protects confidentiality, which is what gets harvested. Chrome and big CDNs like Cloudflare have already switched on "hybrid" key exchange, which combines classical X25519 with ML-KEM-768, so the connection stays safe as long as *either* one holds. A big chunk of web traffic is already partly post-quantum, and almost nobody noticed.

Signatures are harder and less urgent: a forged signature in 2040 can't retroactively affect a transaction that was verified in 2025. But they're everywhere: certificates, firmware updates, payment cards, code signing, the hardware security modules that banks use. Post-quantum signatures are also much bigger (an ML-DSA signature is a few kilobytes, versus 64 bytes for Ed25519), which breaks protocols that assumed small ones. And "where is all our cryptography?" turns out to be a question many organizations can't answer. The first step of every migration plan I've seen is just building a **cryptographic inventory**.

## What I take from this

**Some risks arrive backwards in time.** That's the core weirdness. Most risks hurt you when they happen. Quantum decryption hurts you for things you did years earlier. That's why "nothing has happened yet" is the wrong evidence to look at.

**Decide under uncertainty, don't wait for it to resolve.** This is the decision-theory post from my probability series all over again. You don't need to know $z$. You need a distribution over it and an honest estimate of $x$ and $y$, and the action follows.

**Crypto-agility is the real lesson.** If swapping an algorithm takes seven years, the problem isn't quantum computers, it's that the cryptography was hard-coded everywhere. The next break might be classical, or come from somewhere nobody's looking. Systems that can change their crypto quickly survive all of those.

**And the math is just beautiful.** A Fourier transform, a gcd and a continued fraction. That's what puts the world's public-key infrastructure on a countdown.

<p class="code-note"><span class="code-tag">Code</span> The toy implementations and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/c3_shor_and_mosca.py"><code>c3_shor_and_mosca.py</code></a> in this blog's GitHub repo. Toy sizes only, never for real use.</p>

**References**

1. Shor, P. W. (1997). Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer. *SIAM Journal on Computing*, 26(5), 1484-1509.
2. Gidney, C., and Ekerå, M. (2021). How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits. *Quantum*, 5, 433.
3. Gidney, C. (2025). How to factor 2048 bit RSA integers with less than a million noisy qubits. *arXiv:2505.15917*.
4. Mosca, M. (2018). Cybersecurity in an era with quantum computers: will we be ready? *IEEE Security and Privacy*, 16(5), 38-41.
5. Fowler, A. G., Mariantoni, M., Martinis, J. M., and Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. *Physical Review A*, 86(3), 032324.
6. NIST (2024). *FIPS 203, FIPS 204 and FIPS 205*. Post-quantum cryptography standards.
7. NIST (2024). *IR 8547 (Initial Public Draft): Transition to Post-Quantum Cryptography Standards*.
