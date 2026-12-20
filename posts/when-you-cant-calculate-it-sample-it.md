[category]: <> (Math)
[date]: <> (2025/11/19)
[title]: <> (Monte Carlo Integration (When you can't calculate it, sample it))
[pandoc]: <> (--mathjax)

In 1946 Stanisław Ulam was recovering from an illness and playing solitaire. He wondered what fraction of games could be won, tried to work it out combinatorially, gave up, and realised it would be easier to just deal a hundred hands and count. He mentioned the idea to John von Neumann, who was working on neutron diffusion for nuclear weapons at Los Alamos, where the integrals were far too hard to do by hand. They needed a code name; Nicholas Metropolis suggested **Monte Carlo**, after the casino where Ulam's uncle liked to gamble.

The idea is almost insultingly simple: if you can't compute an average, sample it. It's also one of the most important computational tools there is. It prices financial derivatives, renders the lighting in animated films, computes the radiation dose in cancer treatment plans, estimates particle-physics backgrounds at CERN, and propagates uncertainty through climate and engineering models. I wrote about *probability* in an earlier series; this post is about Monte Carlo as a **numerical method**: an integration technique with a specific error law, and tricks to beat it.

## Integrals are averages

Any integral over a region can be read as an expected value. Over the unit cube in $d$ dimensions,

$$I = \int_{[0,1]^d} f(\mathbf{x})\,d\mathbf{x} = \mathbb{E}[f(\mathbf{X})], \qquad \mathbf{X}\sim\text{Uniform}[0,1]^d.$$

So draw $N$ random points and average:

$$\hat I_N = \frac1N\sum_{i=1}^N f(\mathbf{X}_i).$$

The classic toy: throw darts uniformly into a unit square. The fraction that lands inside the quarter circle $x^2+y^2<1$ estimates its area $\pi/4$.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 590 315" role="img" aria-label="Two unit squares with a quarter circle, each sprinkled with 512 points, blue inside the circle and red outside. The random points have clumps and gaps; the Sobol points are spread evenly" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="20" y="15" width="250" height="250" style="fill:none;stroke:var(--divider);stroke-width:1"/>
<path d="M270.0 265.0 L269.9 258.3 L269.6 251.7 L269.2 245.1 L268.6 238.4 L267.8 231.8 L266.8 225.2 L265.7 218.7 L264.4 212.2 L262.9 205.7 L261.2 199.2 L259.4 192.8 L257.3 186.5 L255.2 180.2 L252.8 174.0 L250.3 167.8 L247.7 161.7 L244.8 155.7 L241.8 149.7 L238.7 143.9 L235.4 138.1 L231.9 132.4 L228.3 126.8 L224.6 121.3 L220.7 115.9 L216.6 110.6 L212.5 105.4 L208.1 100.4 L203.7 95.4 L199.1 90.6 L194.4 85.9 L189.6 81.3 L184.6 76.9 L179.6 72.5 L174.4 68.4 L169.1 64.3 L163.7 60.4 L158.2 56.7 L152.6 53.1 L146.9 49.6 L141.1 46.3 L135.3 43.2 L129.3 40.2 L123.3 37.3 L117.2 34.7 L111.0 32.2 L104.8 29.8 L98.5 27.7 L92.2 25.6 L85.8 23.8 L79.3 22.1 L72.8 20.6 L66.3 19.3 L59.8 18.2 L53.2 17.2 L46.6 16.4 L39.9 15.8 L33.3 15.4 L26.7 15.1 L20.0 15.0" style="fill:none;stroke:var(--muted);stroke-width:1.5"/>
<circle cx="41.4" cy="205.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="220.3" cy="119.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="43.5" cy="156.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="139.8" cy="225.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="203.6" cy="236.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="117.8" cy="135.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="127.7" cy="118.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="204.5" cy="25.9" r="2.2" style="fill:var(--red)"/>
<circle cx="91.1" cy="102.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="194.1" cy="191.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="20.4" cy="21.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="94.6" cy="186.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="242.9" cy="118.7" r="2.2" style="fill:var(--red)"/>
<circle cx="137.8" cy="71.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="27.6" cy="88.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="113.6" cy="242.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="185.1" cy="32.1" r="2.2" style="fill:var(--red)"/>
<circle cx="71.8" cy="107.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="94.5" cy="79.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="200.5" cy="210.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="227.5" cy="100.6" r="2.2" style="fill:var(--red)"/>
<circle cx="190.7" cy="60.0" r="2.2" style="fill:var(--red)"/>
<circle cx="127.1" cy="75.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="239.6" cy="239.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="232.4" cy="166.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="139.9" cy="228.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="194.6" cy="192.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="237.8" cy="196.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="160.5" cy="165.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="173.2" cy="215.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="65.1" cy="78.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="208.1" cy="123.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="250.3" cy="213.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="232.7" cy="222.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="261.1" cy="109.1" r="2.2" style="fill:var(--red)"/>
<circle cx="171.7" cy="22.4" r="2.2" style="fill:var(--red)"/>
<circle cx="216.8" cy="67.5" r="2.2" style="fill:var(--red)"/>
<circle cx="33.5" cy="172.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="41.2" cy="216.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="73.5" cy="50.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="51.7" cy="190.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="143.2" cy="52.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="261.3" cy="88.0" r="2.2" style="fill:var(--red)"/>
<circle cx="73.4" cy="128.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="196.5" cy="252.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="190.0" cy="172.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="167.4" cy="97.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="187.3" cy="134.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="158.7" cy="215.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="143.8" cy="233.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="140.2" cy="130.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="213.5" cy="166.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="24.9" cy="133.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="71.3" cy="79.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="117.2" cy="169.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="247.4" cy="166.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="107.2" cy="178.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="140.2" cy="241.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="156.7" cy="34.6" r="2.2" style="fill:var(--red)"/>
<circle cx="160.7" cy="79.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="256.8" cy="54.5" r="2.2" style="fill:var(--red)"/>
<circle cx="206.0" cy="61.7" r="2.2" style="fill:var(--red)"/>
<circle cx="225.0" cy="201.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="140.5" cy="179.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="85.4" cy="122.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="99.5" cy="110.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="165.6" cy="238.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="130.6" cy="167.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="196.7" cy="243.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="62.2" cy="136.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="121.1" cy="98.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="103.2" cy="215.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="253.0" cy="204.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="56.8" cy="195.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="104.9" cy="208.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="154.1" cy="30.8" r="2.2" style="fill:var(--red)"/>
<circle cx="51.5" cy="161.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="187.0" cy="43.8" r="2.2" style="fill:var(--red)"/>
<circle cx="270.0" cy="229.1" r="2.2" style="fill:var(--red)"/>
<circle cx="154.3" cy="44.7" r="2.2" style="fill:var(--red)"/>
<circle cx="33.3" cy="117.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="63.5" cy="73.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="254.4" cy="130.4" r="2.2" style="fill:var(--red)"/>
<circle cx="22.2" cy="248.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="123.9" cy="53.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="79.2" cy="97.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="121.3" cy="198.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="196.0" cy="187.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="113.0" cy="73.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="143.8" cy="69.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="149.1" cy="225.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="130.9" cy="46.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="161.2" cy="23.8" r="2.2" style="fill:var(--red)"/>
<circle cx="20.3" cy="179.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="212.3" cy="93.5" r="2.2" style="fill:var(--red)"/>
<circle cx="160.2" cy="99.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="239.1" cy="94.1" r="2.2" style="fill:var(--red)"/>
<circle cx="156.8" cy="124.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="186.6" cy="184.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="187.4" cy="111.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="216.5" cy="144.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="26.8" cy="130.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="234.4" cy="105.0" r="2.2" style="fill:var(--red)"/>
<circle cx="180.9" cy="167.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="109.1" cy="85.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="39.4" cy="48.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="239.1" cy="24.4" r="2.2" style="fill:var(--red)"/>
<circle cx="53.9" cy="236.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="243.5" cy="164.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="87.6" cy="169.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="184.9" cy="224.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="141.8" cy="100.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="200.2" cy="261.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="222.7" cy="156.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="128.9" cy="124.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="90.0" cy="43.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="73.0" cy="129.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="62.0" cy="111.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="245.5" cy="44.3" r="2.2" style="fill:var(--red)"/>
<circle cx="53.7" cy="108.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="243.1" cy="214.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="123.7" cy="86.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="204.5" cy="152.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="179.7" cy="97.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="108.3" cy="102.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="164.4" cy="90.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="147.9" cy="180.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="128.6" cy="34.4" r="2.2" style="fill:var(--red)"/>
<circle cx="66.9" cy="227.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="23.0" cy="52.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="267.2" cy="205.9" r="2.2" style="fill:var(--red)"/>
<circle cx="86.5" cy="215.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="170.0" cy="143.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="225.1" cy="212.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="239.5" cy="149.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="222.0" cy="64.5" r="2.2" style="fill:var(--red)"/>
<circle cx="247.7" cy="140.3" r="2.2" style="fill:var(--red)"/>
<circle cx="172.4" cy="124.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="67.6" cy="139.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="251.7" cy="37.8" r="2.2" style="fill:var(--red)"/>
<circle cx="25.4" cy="99.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="101.7" cy="231.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="54.9" cy="66.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="259.8" cy="134.9" r="2.2" style="fill:var(--red)"/>
<circle cx="115.9" cy="137.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="227.3" cy="78.3" r="2.2" style="fill:var(--red)"/>
<circle cx="36.0" cy="211.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="236.9" cy="141.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="184.4" cy="70.6" r="2.2" style="fill:var(--red)"/>
<circle cx="179.1" cy="81.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="156.4" cy="207.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="66.8" cy="16.6" r="2.2" style="fill:var(--red)"/>
<circle cx="22.6" cy="92.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="240.2" cy="207.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="32.1" cy="165.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="102.5" cy="149.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="126.9" cy="29.5" r="2.2" style="fill:var(--red)"/>
<circle cx="49.8" cy="29.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="31.4" cy="30.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="103.3" cy="83.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="20.8" cy="153.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="189.4" cy="107.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="221.6" cy="226.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="120.3" cy="111.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="27.2" cy="56.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="124.1" cy="203.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="75.6" cy="102.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="32.0" cy="203.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="96.0" cy="200.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="202.7" cy="116.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="246.0" cy="89.8" r="2.2" style="fill:var(--red)"/>
<circle cx="93.6" cy="183.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="50.8" cy="204.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="171.2" cy="82.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="94.0" cy="178.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="220.7" cy="25.4" r="2.2" style="fill:var(--red)"/>
<circle cx="41.2" cy="247.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="209.8" cy="141.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="126.3" cy="106.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="210.1" cy="247.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="260.5" cy="25.5" r="2.2" style="fill:var(--red)"/>
<circle cx="124.2" cy="147.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="88.1" cy="118.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="71.3" cy="131.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="246.1" cy="138.5" r="2.2" style="fill:var(--red)"/>
<circle cx="226.8" cy="220.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="240.9" cy="234.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="73.2" cy="84.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="95.5" cy="235.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="41.7" cy="66.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="24.9" cy="250.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="256.4" cy="69.5" r="2.2" style="fill:var(--red)"/>
<circle cx="112.6" cy="216.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="236.8" cy="68.1" r="2.2" style="fill:var(--red)"/>
<circle cx="187.1" cy="132.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="151.3" cy="20.5" r="2.2" style="fill:var(--red)"/>
<circle cx="150.6" cy="244.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="38.7" cy="116.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="203.2" cy="107.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="205.7" cy="191.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="112.8" cy="198.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="113.1" cy="198.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="228.5" cy="228.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="72.0" cy="86.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="119.5" cy="179.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="263.6" cy="41.5" r="2.2" style="fill:var(--red)"/>
<circle cx="74.7" cy="226.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="143.1" cy="121.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="106.7" cy="117.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="189.5" cy="61.3" r="2.2" style="fill:var(--red)"/>
<circle cx="80.5" cy="103.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="34.5" cy="248.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="33.8" cy="235.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="215.4" cy="172.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="143.2" cy="152.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="71.8" cy="253.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="65.5" cy="50.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="104.7" cy="159.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="86.1" cy="79.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="195.6" cy="169.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="146.6" cy="166.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="163.3" cy="116.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="164.4" cy="39.6" r="2.2" style="fill:var(--red)"/>
<circle cx="257.6" cy="252.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="114.9" cy="254.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="113.7" cy="64.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="189.9" cy="123.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="41.6" cy="62.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="173.1" cy="189.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="216.3" cy="255.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="66.9" cy="67.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="31.5" cy="232.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="145.4" cy="87.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="167.3" cy="255.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="88.7" cy="88.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="107.1" cy="216.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="20.6" cy="199.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="252.7" cy="252.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="158.3" cy="37.6" r="2.2" style="fill:var(--red)"/>
<circle cx="195.2" cy="194.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="182.1" cy="235.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="144.7" cy="199.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="238.9" cy="48.5" r="2.2" style="fill:var(--red)"/>
<circle cx="210.5" cy="171.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="219.2" cy="20.0" r="2.2" style="fill:var(--red)"/>
<circle cx="112.4" cy="133.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="60.6" cy="237.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="200.0" cy="249.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="170.3" cy="236.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="187.3" cy="76.6" r="2.2" style="fill:var(--red)"/>
<circle cx="255.2" cy="167.5" r="2.2" style="fill:var(--red)"/>
<circle cx="117.4" cy="165.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="196.5" cy="68.1" r="2.2" style="fill:var(--red)"/>
<circle cx="48.9" cy="183.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="33.8" cy="206.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="203.4" cy="30.8" r="2.2" style="fill:var(--red)"/>
<circle cx="265.1" cy="248.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="120.5" cy="46.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="146.2" cy="177.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="215.6" cy="48.9" r="2.2" style="fill:var(--red)"/>
<circle cx="56.5" cy="135.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="56.8" cy="219.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="152.7" cy="201.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="221.3" cy="173.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="65.3" cy="107.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="85.5" cy="248.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="269.8" cy="218.9" r="2.2" style="fill:var(--red)"/>
<circle cx="52.8" cy="144.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="21.0" cy="67.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="38.8" cy="255.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="261.5" cy="135.8" r="2.2" style="fill:var(--red)"/>
<circle cx="252.2" cy="40.7" r="2.2" style="fill:var(--red)"/>
<circle cx="203.5" cy="257.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="180.9" cy="248.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="22.7" cy="53.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="96.7" cy="78.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="152.5" cy="69.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="179.9" cy="21.8" r="2.2" style="fill:var(--red)"/>
<circle cx="138.7" cy="51.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="225.5" cy="118.3" r="2.2" style="fill:var(--red)"/>
<circle cx="146.6" cy="157.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="181.5" cy="216.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="129.8" cy="103.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="96.8" cy="210.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="46.6" cy="63.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="238.9" cy="56.5" r="2.2" style="fill:var(--red)"/>
<circle cx="196.6" cy="113.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="34.5" cy="44.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="138.4" cy="93.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="50.3" cy="78.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="56.7" cy="25.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="197.7" cy="132.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="183.3" cy="207.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="144.8" cy="243.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="89.9" cy="193.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="61.3" cy="161.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="35.8" cy="258.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="103.2" cy="17.1" r="2.2" style="fill:var(--red)"/>
<circle cx="201.8" cy="158.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="69.8" cy="234.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="124.1" cy="101.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="226.5" cy="149.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="233.0" cy="62.2" r="2.2" style="fill:var(--red)"/>
<circle cx="232.4" cy="182.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="136.7" cy="224.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="166.1" cy="254.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="137.4" cy="224.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="139.4" cy="219.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="20.4" cy="159.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="127.1" cy="129.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="51.2" cy="140.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="94.9" cy="244.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="122.6" cy="98.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="95.7" cy="86.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="217.2" cy="261.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="73.9" cy="194.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="168.1" cy="143.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="162.0" cy="246.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="91.8" cy="224.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="206.5" cy="94.1" r="2.2" style="fill:var(--red)"/>
<circle cx="96.2" cy="46.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="53.9" cy="260.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="113.3" cy="97.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="256.5" cy="137.8" r="2.2" style="fill:var(--red)"/>
<circle cx="54.1" cy="115.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="24.2" cy="60.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="100.6" cy="239.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="57.3" cy="57.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="246.6" cy="218.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="269.5" cy="49.9" r="2.2" style="fill:var(--red)"/>
<circle cx="102.3" cy="252.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="57.8" cy="155.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="71.4" cy="219.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="88.2" cy="45.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="29.1" cy="34.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="132.3" cy="80.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="148.0" cy="28.7" r="2.2" style="fill:var(--red)"/>
<circle cx="65.3" cy="201.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="147.0" cy="138.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="102.8" cy="188.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="42.3" cy="139.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="227.7" cy="48.3" r="2.2" style="fill:var(--red)"/>
<circle cx="123.7" cy="20.1" r="2.2" style="fill:var(--red)"/>
<circle cx="261.7" cy="185.1" r="2.2" style="fill:var(--red)"/>
<circle cx="49.1" cy="56.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="255.2" cy="102.7" r="2.2" style="fill:var(--red)"/>
<circle cx="261.1" cy="145.6" r="2.2" style="fill:var(--red)"/>
<circle cx="151.0" cy="246.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="112.5" cy="33.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="45.8" cy="230.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="28.3" cy="141.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="170.9" cy="131.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="239.7" cy="94.8" r="2.2" style="fill:var(--red)"/>
<circle cx="179.2" cy="114.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="146.5" cy="246.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="44.3" cy="104.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="73.0" cy="161.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="181.8" cy="115.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="81.1" cy="198.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="55.1" cy="99.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="199.9" cy="232.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="87.7" cy="227.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="173.0" cy="191.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="237.5" cy="198.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="181.1" cy="106.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="255.5" cy="84.3" r="2.2" style="fill:var(--red)"/>
<circle cx="253.3" cy="118.9" r="2.2" style="fill:var(--red)"/>
<circle cx="20.9" cy="183.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="205.1" cy="179.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="184.5" cy="235.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="181.7" cy="168.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="256.5" cy="247.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="110.1" cy="73.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="118.1" cy="149.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="103.6" cy="240.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="100.0" cy="45.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="211.8" cy="187.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="187.1" cy="66.5" r="2.2" style="fill:var(--red)"/>
<circle cx="219.2" cy="251.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="61.0" cy="25.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="90.0" cy="70.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="177.6" cy="46.9" r="2.2" style="fill:var(--red)"/>
<circle cx="39.5" cy="31.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="239.0" cy="205.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="197.7" cy="263.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="236.3" cy="161.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="205.1" cy="66.2" r="2.2" style="fill:var(--red)"/>
<circle cx="26.6" cy="44.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="46.2" cy="226.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="134.1" cy="201.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="182.0" cy="217.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="175.7" cy="74.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="260.9" cy="165.2" r="2.2" style="fill:var(--red)"/>
<circle cx="91.5" cy="120.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="182.8" cy="34.2" r="2.2" style="fill:var(--red)"/>
<circle cx="166.4" cy="155.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="94.4" cy="83.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="179.4" cy="247.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="94.8" cy="223.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="143.9" cy="169.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="59.7" cy="132.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="184.8" cy="179.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="228.6" cy="239.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="34.4" cy="88.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="160.8" cy="77.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="253.7" cy="137.3" r="2.2" style="fill:var(--red)"/>
<circle cx="224.3" cy="103.0" r="2.2" style="fill:var(--red)"/>
<circle cx="148.6" cy="139.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="268.0" cy="178.6" r="2.2" style="fill:var(--red)"/>
<circle cx="126.2" cy="146.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="179.9" cy="249.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="182.9" cy="255.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="114.9" cy="154.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="161.5" cy="122.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="170.9" cy="258.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="102.1" cy="80.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="124.3" cy="58.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="155.9" cy="122.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="189.1" cy="19.3" r="2.2" style="fill:var(--red)"/>
<circle cx="21.0" cy="235.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="42.2" cy="213.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="25.2" cy="18.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="57.5" cy="146.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="240.5" cy="146.5" r="2.2" style="fill:var(--red)"/>
<circle cx="81.7" cy="192.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="125.5" cy="188.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="137.7" cy="161.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="40.3" cy="46.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="262.3" cy="124.4" r="2.2" style="fill:var(--red)"/>
<circle cx="43.6" cy="37.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="110.7" cy="169.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="83.8" cy="32.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="193.0" cy="189.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="112.4" cy="159.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="115.1" cy="96.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="257.4" cy="254.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="232.0" cy="52.7" r="2.2" style="fill:var(--red)"/>
<circle cx="74.8" cy="20.4" r="2.2" style="fill:var(--red)"/>
<circle cx="239.0" cy="84.3" r="2.2" style="fill:var(--red)"/>
<circle cx="46.7" cy="153.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="209.3" cy="126.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="34.7" cy="74.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="122.6" cy="209.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="106.9" cy="239.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="110.3" cy="261.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="269.6" cy="230.8" r="2.2" style="fill:var(--red)"/>
<circle cx="104.7" cy="189.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="134.9" cy="180.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="241.8" cy="218.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="269.3" cy="166.9" r="2.2" style="fill:var(--red)"/>
<circle cx="265.7" cy="181.3" r="2.2" style="fill:var(--red)"/>
<circle cx="40.1" cy="56.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="59.6" cy="79.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="240.1" cy="210.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="99.4" cy="124.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="237.3" cy="51.2" r="2.2" style="fill:var(--red)"/>
<circle cx="141.6" cy="123.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="220.8" cy="226.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="252.9" cy="49.1" r="2.2" style="fill:var(--red)"/>
<circle cx="78.5" cy="107.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="203.1" cy="103.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="38.0" cy="249.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="75.8" cy="238.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="141.2" cy="80.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="164.0" cy="38.5" r="2.2" style="fill:var(--red)"/>
<circle cx="142.6" cy="152.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="51.8" cy="26.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="188.1" cy="19.9" r="2.2" style="fill:var(--red)"/>
<circle cx="253.7" cy="243.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="170.9" cy="143.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="208.6" cy="253.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="184.8" cy="112.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="113.3" cy="233.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="191.5" cy="253.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="104.4" cy="258.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="96.8" cy="202.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="174.8" cy="94.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="197.0" cy="162.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="208.6" cy="99.9" r="2.2" style="fill:var(--red)"/>
<circle cx="153.6" cy="70.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="262.9" cy="144.8" r="2.2" style="fill:var(--red)"/>
<circle cx="260.4" cy="109.1" r="2.2" style="fill:var(--red)"/>
<circle cx="116.7" cy="145.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="183.8" cy="186.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="250.7" cy="168.5" r="2.2" style="fill:var(--red)"/>
<circle cx="176.2" cy="50.1" r="2.2" style="fill:var(--red)"/>
<circle cx="227.4" cy="96.6" r="2.2" style="fill:var(--red)"/>
<circle cx="198.5" cy="75.8" r="2.2" style="fill:var(--red)"/>
<circle cx="166.7" cy="156.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="244.6" cy="224.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="52.2" cy="186.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="78.7" cy="21.6" r="2.2" style="fill:var(--red)"/>
<circle cx="152.6" cy="43.9" r="2.2" style="fill:var(--red)"/>
<circle cx="158.1" cy="210.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="238.7" cy="44.5" r="2.2" style="fill:var(--red)"/>
<circle cx="50.9" cy="73.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="162.2" cy="220.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="104.3" cy="81.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="66.7" cy="113.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="153.3" cy="132.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="65.5" cy="58.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="155.1" cy="92.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="176.9" cy="185.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="204.2" cy="165.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="250.6" cy="150.5" r="2.2" style="fill:var(--red)"/>
<circle cx="68.6" cy="148.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="118.5" cy="27.1" r="2.2" style="fill:var(--red)"/>
<circle cx="97.0" cy="42.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="26.4" cy="231.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="93.7" cy="79.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="170.5" cy="160.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="123.4" cy="54.7" r="2.2" style="fill:var(--blue)"/>
<text x="145" y="288" text-anchor="middle" font-size="12" font-weight="600">random points</text>
<text x="145" y="304" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">512 points: 4 x fraction inside = 3.188</text>
<rect x="320" y="15" width="250" height="250" style="fill:none;stroke:var(--divider);stroke-width:1"/>
<path d="M570.0 265.0 L569.9 258.3 L569.6 251.7 L569.2 245.1 L568.6 238.4 L567.8 231.8 L566.8 225.2 L565.7 218.7 L564.4 212.2 L562.9 205.7 L561.2 199.2 L559.4 192.8 L557.3 186.5 L555.2 180.2 L552.8 174.0 L550.3 167.8 L547.7 161.7 L544.8 155.7 L541.8 149.7 L538.7 143.9 L535.4 138.1 L531.9 132.4 L528.3 126.8 L524.6 121.3 L520.7 115.9 L516.6 110.6 L512.5 105.4 L508.1 100.4 L503.7 95.4 L499.1 90.6 L494.4 85.9 L489.6 81.3 L484.6 76.9 L479.6 72.5 L474.4 68.4 L469.1 64.3 L463.7 60.4 L458.2 56.7 L452.6 53.1 L446.9 49.6 L441.1 46.3 L435.3 43.2 L429.3 40.2 L423.3 37.3 L417.2 34.7 L411.0 32.2 L404.8 29.8 L398.5 27.7 L392.2 25.6 L385.8 23.8 L379.3 22.1 L372.8 20.6 L366.3 19.3 L359.8 18.2 L353.2 17.2 L346.6 16.4 L339.9 15.8 L333.3 15.4 L326.7 15.1 L320.0 15.0" style="fill:none;stroke:var(--muted);stroke-width:1.5"/>
<circle cx="543.3" cy="238.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="335.0" cy="61.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="408.3" cy="191.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="493.4" cy="139.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="473.1" cy="162.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="436.4" cy="106.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="353.3" cy="208.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="517.2" cy="28.6" r="2.2" style="fill:var(--red)"/>
<circle cx="534.3" cy="181.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="367.4" cy="109.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="419.3" cy="259.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="459.0" cy="63.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="479.3" cy="226.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="391.2" cy="34.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="349.1" cy="148.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="560.4" cy="81.1" r="2.2" style="fill:var(--red)"/>
<circle cx="566.4" cy="143.5" r="2.2" style="fill:var(--red)"/>
<circle cx="343.1" cy="85.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="385.0" cy="221.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="485.5" cy="38.6" r="2.2" style="fill:var(--red)"/>
<circle cx="449.1" cy="250.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="429.1" cy="72.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="377.5" cy="172.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="524.2" cy="119.1" r="2.2" style="fill:var(--red)"/>
<circle cx="510.9" cy="216.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="359.5" cy="21.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="442.4" cy="169.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="467.1" cy="99.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="503.5" cy="201.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="398.2" cy="129.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="325.1" cy="248.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="553.2" cy="50.9" r="2.2" style="fill:var(--red)"/>
<circle cx="548.0" cy="188.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="322.5" cy="134.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="405.6" cy="235.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="503.9" cy="56.3" r="2.2" style="fill:var(--red)"/>
<circle cx="461.7" cy="205.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="440.0" cy="23.6" r="2.2" style="fill:var(--red)"/>
<circle cx="366.7" cy="158.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="511.6" cy="101.7" r="2.2" style="fill:var(--red)"/>
<circle cx="529.6" cy="264.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="379.9" cy="65.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="422.0" cy="186.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="448.5" cy="112.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="490.7" cy="152.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="387.6" cy="83.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="335.7" cy="230.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="566.0" cy="37.0" r="2.2" style="fill:var(--red)"/>
<circle cx="555.9" cy="224.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="345.9" cy="43.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="397.5" cy="146.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="480.8" cy="90.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="454.7" cy="175.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="415.8" cy="124.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="373.9" cy="253.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="535.6" cy="77.2" r="2.2" style="fill:var(--red)"/>
<circle cx="521.5" cy="164.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="356.8" cy="96.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="429.9" cy="211.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="471.8" cy="18.4" r="2.2" style="fill:var(--red)"/>
<circle cx="498.0" cy="243.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="411.6" cy="48.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="328.7" cy="197.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="541.8" cy="126.3" r="2.2" style="fill:var(--red)"/>
<circle cx="539.8" cy="157.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="330.6" cy="103.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="413.5" cy="203.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="496.0" cy="25.7" r="2.2" style="fill:var(--red)"/>
<circle cx="469.8" cy="237.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="431.9" cy="54.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="358.7" cy="190.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="519.5" cy="132.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="537.6" cy="232.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="372.0" cy="35.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="413.8" cy="154.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="456.6" cy="82.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="482.7" cy="184.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="395.5" cy="114.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="343.9" cy="262.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="557.8" cy="68.0" r="2.2" style="fill:var(--red)"/>
<circle cx="564.0" cy="255.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="337.7" cy="75.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="389.6" cy="177.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="488.7" cy="122.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="446.5" cy="144.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="424.0" cy="92.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="381.8" cy="222.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="527.7" cy="45.3" r="2.2" style="fill:var(--red)"/>
<circle cx="513.6" cy="195.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="364.7" cy="128.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="438.1" cy="241.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="463.6" cy="50.0" r="2.2" style="fill:var(--red)"/>
<circle cx="505.9" cy="213.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="403.6" cy="16.3" r="2.2" style="fill:var(--red)"/>
<circle cx="320.5" cy="166.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="550.0" cy="94.3" r="2.2" style="fill:var(--red)"/>
<circle cx="551.2" cy="206.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="327.0" cy="30.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="400.2" cy="159.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="501.6" cy="108.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="465.2" cy="193.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="444.4" cy="137.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="361.5" cy="240.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="509.0" cy="59.3" r="2.2" style="fill:var(--red)"/>
<circle cx="526.2" cy="149.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="375.6" cy="79.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="427.2" cy="228.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="451.1" cy="32.1" r="2.2" style="fill:var(--red)"/>
<circle cx="487.4" cy="257.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="383.0" cy="64.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="341.2" cy="179.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="568.4" cy="111.8" r="2.2" style="fill:var(--red)"/>
<circle cx="558.5" cy="174.4" r="2.2" style="fill:var(--red)"/>
<circle cx="351.1" cy="117.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="393.2" cy="252.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="477.3" cy="70.4" r="2.2" style="fill:var(--red)"/>
<circle cx="457.1" cy="219.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="421.2" cy="40.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="369.3" cy="141.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="532.4" cy="87.4" r="2.2" style="fill:var(--red)"/>
<circle cx="519.1" cy="246.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="351.4" cy="53.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="434.5" cy="200.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="475.1" cy="131.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="495.3" cy="171.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="406.4" cy="97.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="333.0" cy="218.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="545.3" cy="19.3" r="2.2" style="fill:var(--red)"/>
<circle cx="546.5" cy="185.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="331.8" cy="113.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="407.1" cy="263.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="494.6" cy="66.8" r="2.2" style="fill:var(--red)"/>
<circle cx="475.9" cy="229.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="433.7" cy="38.0" r="2.2" style="fill:var(--red)"/>
<circle cx="352.5" cy="151.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="518.0" cy="84.9" r="2.2" style="fill:var(--red)"/>
<circle cx="531.1" cy="234.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="370.6" cy="57.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="420.6" cy="187.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="457.7" cy="135.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="476.6" cy="157.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="393.9" cy="102.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="349.9" cy="204.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="559.7" cy="24.6" r="2.2" style="fill:var(--red)"/>
<circle cx="569.1" cy="212.2" r="2.2" style="fill:var(--red)"/>
<circle cx="340.5" cy="17.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="384.3" cy="165.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="486.2" cy="95.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="452.2" cy="198.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="426.1" cy="125.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="376.4" cy="245.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="525.3" cy="47.1" r="2.2" style="fill:var(--red)"/>
<circle cx="508.4" cy="147.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="362.1" cy="89.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="443.1" cy="225.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="466.5" cy="42.5" r="2.2" style="fill:var(--red)"/>
<circle cx="500.4" cy="254.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="401.3" cy="76.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="326.3" cy="176.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="552.0" cy="123.0" r="2.2" style="fill:var(--red)"/>
<circle cx="548.7" cy="260.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="321.8" cy="62.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="403.0" cy="182.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="506.5" cy="108.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="462.9" cy="149.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="438.8" cy="80.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="363.5" cy="227.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="514.7" cy="33.3" r="2.2" style="fill:var(--red)"/>
<circle cx="528.9" cy="192.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="380.6" cy="138.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="424.7" cy="239.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="445.8" cy="60.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="489.5" cy="209.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="388.7" cy="27.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="338.8" cy="162.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="562.9" cy="105.8" r="2.2" style="fill:var(--red)"/>
<circle cx="557.2" cy="168.2" r="2.2" style="fill:var(--red)"/>
<circle cx="344.5" cy="100.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="394.2" cy="215.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="484.0" cy="22.2" r="2.2" style="fill:var(--red)"/>
<circle cx="455.5" cy="247.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="415.0" cy="52.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="371.2" cy="200.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="538.3" cy="130.0" r="2.2" style="fill:var(--red)"/>
<circle cx="520.3" cy="220.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="358.0" cy="39.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="433.1" cy="142.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="468.6" cy="86.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="497.1" cy="171.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="412.4" cy="120.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="331.5" cy="249.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="539.0" cy="73.1" r="2.2" style="fill:var(--red)"/>
<circle cx="541.0" cy="228.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="329.5" cy="31.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="410.4" cy="150.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="499.1" cy="78.0" r="2.2" style="fill:var(--red)"/>
<circle cx="470.6" cy="180.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="431.2" cy="110.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="356.1" cy="258.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="522.2" cy="63.9" r="2.2" style="fill:var(--red)"/>
<circle cx="536.4" cy="160.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="373.2" cy="107.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="417.0" cy="207.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="453.5" cy="29.4" r="2.2" style="fill:var(--red)"/>
<circle cx="482.1" cy="241.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="396.2" cy="58.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="346.5" cy="194.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="555.2" cy="136.4" r="2.2" style="fill:var(--red)"/>
<circle cx="564.9" cy="199.0" r="2.2" style="fill:var(--red)"/>
<circle cx="336.9" cy="132.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="386.8" cy="245.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="491.5" cy="54.1" r="2.2" style="fill:var(--red)"/>
<circle cx="447.7" cy="217.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="422.7" cy="20.4" r="2.2" style="fill:var(--red)"/>
<circle cx="378.6" cy="170.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="530.9" cy="98.4" r="2.2" style="fill:var(--red)"/>
<circle cx="512.8" cy="251.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="365.5" cy="71.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="440.8" cy="173.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="460.9" cy="118.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="504.6" cy="140.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="405.0" cy="88.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="323.8" cy="218.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="546.7" cy="41.5" r="2.2" style="fill:var(--red)"/>
<circle cx="553.9" cy="153.8" r="2.2" style="fill:var(--red)"/>
<circle cx="324.3" cy="83.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="399.4" cy="232.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="502.3" cy="36.1" r="2.2" style="fill:var(--red)"/>
<circle cx="468.4" cy="261.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="441.1" cy="68.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="360.2" cy="183.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="510.3" cy="115.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="523.4" cy="202.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="378.3" cy="26.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="428.0" cy="156.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="450.3" cy="104.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="484.2" cy="189.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="386.2" cy="133.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="342.4" cy="236.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="567.1" cy="55.5" r="2.2" style="fill:var(--red)"/>
<circle cx="561.6" cy="242.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="347.9" cy="49.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="392.0" cy="195.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="478.5" cy="127.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="459.7" cy="167.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="418.6" cy="93.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="368.7" cy="214.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="533.0" cy="15.3" r="2.2" style="fill:var(--red)"/>
<circle cx="516.0" cy="178.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="354.4" cy="121.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="435.6" cy="256.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="473.9" cy="74.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="492.7" cy="223.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="409.0" cy="44.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="333.7" cy="145.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="544.6" cy="91.2" r="2.2" style="fill:var(--red)"/>
<circle cx="544.0" cy="144.9" r="2.2" style="fill:var(--red)"/>
<circle cx="334.3" cy="91.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="409.6" cy="223.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="492.1" cy="44.8" r="2.2" style="fill:var(--red)"/>
<circle cx="473.4" cy="256.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="436.2" cy="73.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="355.0" cy="178.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="515.5" cy="120.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="533.6" cy="213.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="368.1" cy="15.8" r="2.2" style="fill:var(--red)"/>
<circle cx="418.1" cy="166.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="460.2" cy="93.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="479.1" cy="196.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="391.4" cy="126.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="347.4" cy="243.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="562.2" cy="48.6" r="2.2" style="fill:var(--red)"/>
<circle cx="567.7" cy="236.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="341.9" cy="55.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="385.7" cy="189.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="484.8" cy="134.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="450.8" cy="156.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="427.5" cy="104.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="377.8" cy="203.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="523.9" cy="26.1" r="2.2" style="fill:var(--red)"/>
<circle cx="509.8" cy="183.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="360.7" cy="116.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="441.7" cy="261.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="467.9" cy="69.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="501.8" cy="232.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="399.9" cy="35.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="324.9" cy="154.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="553.4" cy="82.5" r="2.2" style="fill:var(--red)"/>
<circle cx="547.3" cy="218.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="323.2" cy="42.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="404.4" cy="140.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="505.1" cy="88.9" r="2.2" style="fill:var(--red)"/>
<circle cx="461.5" cy="173.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="440.2" cy="117.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="364.9" cy="251.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="513.3" cy="70.9" r="2.2" style="fill:var(--red)"/>
<circle cx="530.3" cy="169.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="379.2" cy="99.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="423.3" cy="216.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="447.2" cy="20.8" r="2.2" style="fill:var(--red)"/>
<circle cx="491.0" cy="246.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="387.3" cy="53.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="337.4" cy="199.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="564.3" cy="131.7" r="2.2" style="fill:var(--red)"/>
<circle cx="554.7" cy="194.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="347.0" cy="136.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="396.7" cy="240.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="481.5" cy="58.8" r="2.2" style="fill:var(--red)"/>
<circle cx="453.0" cy="208.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="417.5" cy="29.0" r="2.2" style="fill:var(--red)"/>
<circle cx="373.7" cy="161.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="535.8" cy="107.1" r="2.2" style="fill:var(--red)"/>
<circle cx="522.8" cy="258.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="355.5" cy="64.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="430.6" cy="180.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="471.1" cy="111.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="499.6" cy="151.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="409.9" cy="77.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="329.0" cy="229.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="541.5" cy="30.6" r="2.2" style="fill:var(--red)"/>
<circle cx="539.5" cy="249.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="330.9" cy="72.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="411.8" cy="171.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="497.7" cy="119.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="469.1" cy="142.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="432.6" cy="86.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="357.5" cy="220.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="520.8" cy="40.0" r="2.2" style="fill:var(--red)"/>
<circle cx="537.8" cy="201.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="371.8" cy="129.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="415.6" cy="248.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="454.9" cy="51.4" r="2.2" style="fill:var(--red)"/>
<circle cx="483.5" cy="214.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="394.8" cy="22.6" r="2.2" style="fill:var(--red)"/>
<circle cx="345.1" cy="167.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="556.6" cy="100.8" r="2.2" style="fill:var(--red)"/>
<circle cx="562.4" cy="163.4" r="2.2" style="fill:var(--red)"/>
<circle cx="339.4" cy="105.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="389.3" cy="210.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="489.0" cy="27.2" r="2.2" style="fill:var(--red)"/>
<circle cx="445.2" cy="239.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="425.2" cy="60.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="381.1" cy="192.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="528.4" cy="138.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="515.3" cy="227.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="363.0" cy="32.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="438.3" cy="149.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="463.4" cy="79.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="507.1" cy="182.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="402.5" cy="109.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="321.3" cy="260.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="549.2" cy="62.5" r="2.2" style="fill:var(--red)"/>
<circle cx="551.4" cy="176.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="326.8" cy="122.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="401.9" cy="255.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="499.8" cy="75.7" r="2.2" style="fill:var(--red)"/>
<circle cx="465.9" cy="225.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="443.6" cy="43.0" r="2.2" style="fill:var(--red)"/>
<circle cx="362.7" cy="147.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="507.8" cy="89.9" r="2.2" style="fill:var(--red)"/>
<circle cx="525.9" cy="245.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="375.8" cy="46.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="425.5" cy="198.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="452.8" cy="124.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="486.7" cy="164.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="383.7" cy="96.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="339.9" cy="211.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="569.6" cy="17.9" r="2.2" style="fill:var(--red)"/>
<circle cx="560.2" cy="205.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="349.3" cy="24.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="393.4" cy="158.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="477.1" cy="102.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="458.3" cy="187.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="420.0" cy="136.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="370.1" cy="234.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="531.6" cy="57.8" r="2.2" style="fill:var(--red)"/>
<circle cx="517.4" cy="152.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="353.0" cy="84.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="434.2" cy="230.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="475.3" cy="37.6" r="2.2" style="fill:var(--red)"/>
<circle cx="494.1" cy="263.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="407.6" cy="67.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="332.3" cy="185.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="546.0" cy="114.2" r="2.2" style="fill:var(--red)"/>
<circle cx="544.8" cy="217.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="333.4" cy="19.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="406.8" cy="170.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="494.9" cy="97.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="474.6" cy="200.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="434.9" cy="130.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="351.8" cy="247.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="518.7" cy="52.5" r="2.2" style="fill:var(--red)"/>
<circle cx="532.8" cy="141.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="368.9" cy="87.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="420.8" cy="219.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="457.5" cy="41.0" r="2.2" style="fill:var(--red)"/>
<circle cx="477.7" cy="253.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="392.7" cy="69.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="350.6" cy="174.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="558.9" cy="116.8" r="2.2" style="fill:var(--red)"/>
<circle cx="568.8" cy="179.1" r="2.2" style="fill:var(--red)"/>
<circle cx="340.7" cy="112.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="382.6" cy="257.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="487.9" cy="65.4" r="2.2" style="fill:var(--red)"/>
<circle cx="451.5" cy="228.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="426.8" cy="31.7" r="2.2" style="fill:var(--red)"/>
<circle cx="375.1" cy="150.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="526.6" cy="78.5" r="2.2" style="fill:var(--red)"/>
<circle cx="508.6" cy="239.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="361.9" cy="59.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="444.8" cy="193.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="464.7" cy="137.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="501.1" cy="160.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="400.6" cy="108.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="327.5" cy="207.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="550.8" cy="29.9" r="2.2" style="fill:var(--red)"/>
<circle cx="550.4" cy="165.7" r="2.2" style="fill:var(--red)"/>
<circle cx="320.1" cy="94.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="403.2" cy="212.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="506.3" cy="16.7" r="2.2" style="fill:var(--red)"/>
<circle cx="464.1" cy="242.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="437.6" cy="49.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="364.3" cy="195.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="514.0" cy="127.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="527.3" cy="222.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="382.3" cy="45.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="424.4" cy="144.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="446.1" cy="92.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="488.3" cy="177.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="390.0" cy="121.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="338.1" cy="255.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="563.6" cy="74.6" r="2.2" style="fill:var(--red)"/>
<circle cx="557.4" cy="262.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="344.3" cy="68.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="396.0" cy="184.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="482.3" cy="115.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="456.2" cy="155.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="414.2" cy="81.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="372.4" cy="233.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="537.1" cy="34.7" r="2.2" style="fill:var(--red)"/>
<circle cx="520.0" cy="190.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="358.3" cy="133.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="431.4" cy="237.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="470.3" cy="55.0" r="2.2" style="fill:var(--red)"/>
<circle cx="496.4" cy="204.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="413.1" cy="25.2" r="2.2" style="fill:var(--red)"/>
<circle cx="330.2" cy="157.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="540.2" cy="103.3" r="2.2" style="fill:var(--red)"/>
<circle cx="542.2" cy="197.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="328.3" cy="125.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="411.1" cy="244.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="498.4" cy="47.6" r="2.2" style="fill:var(--red)"/>
<circle cx="472.2" cy="210.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="429.5" cy="18.8" r="2.2" style="fill:var(--red)"/>
<circle cx="356.4" cy="163.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="521.9" cy="97.0" r="2.2" style="fill:var(--red)"/>
<circle cx="535.2" cy="253.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="374.3" cy="76.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="416.2" cy="175.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="454.3" cy="123.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="480.4" cy="146.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="397.9" cy="90.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="346.3" cy="224.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="555.4" cy="44.1" r="2.2" style="fill:var(--red)"/>
<circle cx="565.6" cy="231.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="336.2" cy="36.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="388.0" cy="153.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="490.3" cy="83.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="448.0" cy="186.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="422.4" cy="113.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="380.3" cy="264.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="529.2" cy="66.3" r="2.2" style="fill:var(--red)"/>
<circle cx="512.0" cy="159.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="366.3" cy="101.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="439.6" cy="206.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="462.1" cy="23.1" r="2.2" style="fill:var(--red)"/>
<circle cx="504.4" cy="235.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="405.2" cy="56.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="322.0" cy="188.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="548.4" cy="134.9" r="2.2" style="fill:var(--red)"/>
<circle cx="552.8" cy="249.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="325.5" cy="50.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="398.6" cy="202.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="503.1" cy="128.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="466.7" cy="168.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="442.9" cy="99.8" r="2.2" style="fill:var(--blue)"/>
<circle cx="359.9" cy="215.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="510.5" cy="21.7" r="2.2" style="fill:var(--red)"/>
<circle cx="524.6" cy="172.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="377.1" cy="118.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="428.7" cy="250.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="449.6" cy="71.7" r="2.2" style="fill:var(--blue)"/>
<circle cx="485.9" cy="221.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="384.6" cy="39.0" r="2.2" style="fill:var(--blue)"/>
<circle cx="342.7" cy="142.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="566.9" cy="85.9" r="2.2" style="fill:var(--red)"/>
<circle cx="560.9" cy="148.5" r="2.2" style="fill:var(--red)"/>
<circle cx="348.7" cy="80.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="390.8" cy="226.6" r="2.2" style="fill:var(--blue)"/>
<circle cx="479.7" cy="33.7" r="2.2" style="fill:var(--red)"/>
<circle cx="459.4" cy="259.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="418.8" cy="63.5" r="2.2" style="fill:var(--blue)"/>
<circle cx="366.9" cy="181.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="534.8" cy="110.3" r="2.2" style="fill:var(--red)"/>
<circle cx="516.7" cy="209.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="353.7" cy="28.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="436.9" cy="162.4" r="2.2" style="fill:var(--blue)"/>
<circle cx="472.7" cy="106.3" r="2.2" style="fill:var(--blue)"/>
<circle cx="492.9" cy="191.2" r="2.2" style="fill:var(--blue)"/>
<circle cx="408.8" cy="139.9" r="2.2" style="fill:var(--blue)"/>
<circle cx="335.4" cy="238.1" r="2.2" style="fill:var(--blue)"/>
<circle cx="542.9" cy="61.8" r="2.2" style="fill:var(--red)"/>
<text x="445" y="288" text-anchor="middle" font-size="12" font-weight="600">Sobol points (quasi-random)</text>
<text x="445" y="304" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">512 points: 4 x fraction inside = 3.141</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Estimating pi with darts. Random points leave clumps and gaps; quasi-random points are designed to fill the square evenly, which is why they do better in low dimensions.</figcaption>
</figure>

## The error law: $1/\sqrt{N}$, in any dimension

How accurate is $\hat I_N$? It's an average of $N$ independent copies of $f(\mathbf{X})$, so it's unbiased, and its variance is

$$\operatorname{Var}(\hat I_N) = \frac{\sigma^2}{N}, \qquad \sigma^2 = \operatorname{Var} f(\mathbf{X}).$$

The typical error is $\sigma/\sqrt{N}$, and by the central limit theorem $\hat I_N$ is approximately normal, so you also get an error bar for free: estimate $\sigma$ from the same samples and report $\hat I_N \pm 1.96\,\hat\sigma/\sqrt N$ for a 95% interval. That built-in error estimate is underrated; most numerical methods don't tell you how wrong they are.

For the darts, $f$ is 4 or 0, with $\sigma = 4\sqrt{p(1-p)} \approx 1.64$ where $p=\pi/4$. The measured error matches the theory almost exactly:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="Log-log plot of error against number of samples. Plain Monte Carlo follows the dashed line falling as one over the square root of N; Sobol points fall faster, roughly as one over N" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="230" x2="80" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="249" text-anchor="middle" font-size="11" font-weight="400">1e2</text>
<line x1="194.3" y1="230" x2="194.3" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="194.3" y="249" text-anchor="middle" font-size="11" font-weight="400">1e3</text>
<line x1="308.6" y1="230" x2="308.6" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="308.6" y="249" text-anchor="middle" font-size="11" font-weight="400">1e4</text>
<line x1="422.9" y1="230" x2="422.9" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="422.9" y="249" text-anchor="middle" font-size="11" font-weight="400">1e5</text>
<line x1="537.1" y1="230" x2="537.1" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="537.1" y="249" text-anchor="middle" font-size="11" font-weight="400">1e6</text>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="230" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="234" text-anchor="end" font-size="11" font-weight="400">1e-5</text>
<line x1="80" y1="188" x2="560" y2="188" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="188" x2="80" y2="188" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="192" text-anchor="end" font-size="11" font-weight="400">1e-4</text>
<line x1="80" y1="146" x2="560" y2="146" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="146" x2="80" y2="146" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="150" text-anchor="end" font-size="11" font-weight="400">1e-3</text>
<line x1="80" y1="104" x2="560" y2="104" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="104" x2="80" y2="104" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="108" text-anchor="end" font-size="11" font-weight="400">1e-2</text>
<line x1="80" y1="62" x2="560" y2="62" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="62" x2="80" y2="62" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="66" text-anchor="end" font-size="11" font-weight="400">1e-1</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">1e0</text>
<text x="320" y="268" text-anchor="middle" font-size="12" font-weight="400">number of samples N</text>
<text x="32" y="125" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 125)">error in pi</text>
<path d="M80 53 L89.8 54.8 L99.6 56.6 L109.4 58.4 L119.2 60.2 L129 62 L138.8 63.8 L148.6 65.6 L158.4 67.4 L168.2 69.2 L178 71 L187.8 72.8 L197.6 74.6 L207.3 76.4 L217.1 78.2 L226.9 80 L236.7 81.8 L246.5 83.6 L256.3 85.4 L266.1 87.2 L275.9 89 L285.7 90.8 L295.5 92.6 L305.3 94.4 L315.1 96.2 L324.9 98 L334.7 99.8 L344.5 101.6 L354.3 103.4 L364.1 105.2 L373.9 107 L383.7 108.8 L393.5 110.6 L403.3 112.4 L413.1 114.2 L422.9 116 L432.7 117.8 L442.4 119.6 L452.2 121.4 L462 123.2 L471.8 125 L481.6 126.8 L491.4 128.6 L501.2 130.4 L511 132.2 L520.8 134 L530.6 135.8 L540.4 137.6 L550.2 139.4 L560 141.2" style="fill:none;stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<path d="M92.3 55.4 L195.5 73.6 L298.7 92.9 L401.9 111.9 L539.5 135.9" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="92.3" cy="55.4" r="4" style="fill:var(--blue)"/>
<circle cx="195.5" cy="73.6" r="4" style="fill:var(--blue)"/>
<circle cx="298.7" cy="92.9" r="4" style="fill:var(--blue)"/>
<circle cx="401.9" cy="111.9" r="4" style="fill:var(--blue)"/>
<circle cx="539.5" cy="135.9" r="4" style="fill:var(--blue)"/>
<path d="M92.3 75.2 L195.5 103.4 L298.7 133.1 L401.9 160.3 L539.5 199.9" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<circle cx="92.3" cy="75.2" r="4" style="fill:var(--green)"/>
<circle cx="195.5" cy="103.4" r="4" style="fill:var(--green)"/>
<circle cx="298.7" cy="133.1" r="4" style="fill:var(--green)"/>
<circle cx="401.9" cy="160.3" r="4" style="fill:var(--green)"/>
<circle cx="539.5" cy="199.9" r="4" style="fill:var(--green)"/>
<text x="102.9" y="34.7" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">1.64 / sqrt(N): theory</text>
<text x="377.1" y="104" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">plain Monte Carlo</text>
<text x="411.4" y="192.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">Sobol: close to 1/N</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Plain Monte Carlo: 100 times more samples buy one more correct digit, exactly as the 1/sqrt(N) law says. Quasi-random points do much better on this two-dimensional problem.</figcaption>
</figure>

$1/\sqrt N$ is slow. Each extra correct digit costs 100 times more samples. A million darts give you $\pi$ to about three digits. For a smooth one-dimensional integral this is terrible; Simpson's rule or Gaussian quadrature would get 10 digits with 20 points.

But notice what's *not* in the formula: the dimension $d$. That's the whole point.

## Why grids die in high dimensions

A grid method with $n$ points per axis uses $N = n^d$ points. Its error for smooth $f$ shrinks like $n^{-k}$ for some order $k$ (2 for the midpoint rule), which in terms of the total budget is

$$\text{error} \sim N^{-k/d}.$$

In one dimension that's wonderful. In 10 dimensions, $N^{-2/10} = N^{-0.2}$, already worse than Monte Carlo's $N^{-0.5}$. In 100 dimensions a grid with just 2 points per axis needs $2^{100}\approx 10^{30}$ points. This is the **curse of dimensionality**.

I integrated $f(\mathbf{x}) = \prod_{i=1}^d \frac{\pi}{2}\sin(\pi x_i)$, whose exact integral is 1 in every dimension, with a budget of 65,536 points:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="Bars of error for grid, Monte Carlo and Sobol integration in dimensions 1, 2, 5, 10 and 20 with 65,536 points. The grid is best in one dimension and catastrophic by twenty; Monte Carlo&#x27;s error barely changes" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="128" y1="230" x2="128" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="128" y="249" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="224" y1="230" x2="224" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="224" y="249" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="320" y1="230" x2="320" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="249" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="416" y1="230" x2="416" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="416" y="249" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="512" y1="230" x2="512" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="512" y="249" text-anchor="middle" font-size="11" font-weight="400">20</text>
<line x1="80" y1="216.5" x2="560" y2="216.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="216.5" x2="80" y2="216.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="220.5" text-anchor="end" font-size="11" font-weight="400">1e-10</text>
<line x1="80" y1="189.4" x2="560" y2="189.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="189.4" x2="80" y2="189.4" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="193.4" text-anchor="end" font-size="11" font-weight="400">1e-8</text>
<line x1="80" y1="162.3" x2="560" y2="162.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="162.3" x2="80" y2="162.3" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="166.3" text-anchor="end" font-size="11" font-weight="400">1e-6</text>
<line x1="80" y1="135.2" x2="560" y2="135.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="135.2" x2="80" y2="135.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="139.2" text-anchor="end" font-size="11" font-weight="400">1e-4</text>
<line x1="80" y1="108.1" x2="560" y2="108.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="108.1" x2="80" y2="108.1" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="112.1" text-anchor="end" font-size="11" font-weight="400">1e-2</text>
<line x1="80" y1="81" x2="560" y2="81" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="81" x2="80" y2="81" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="85" text-anchor="end" font-size="11" font-weight="400">1e0</text>
<line x1="80" y1="53.9" x2="560" y2="53.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="53.9" x2="80" y2="53.9" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="57.9" text-anchor="end" font-size="11" font-weight="400">1e2</text>
<line x1="80" y1="26.8" x2="560" y2="26.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="26.8" x2="80" y2="26.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="30.8" text-anchor="end" font-size="11" font-weight="400">1e4</text>
<text x="320" y="268" text-anchor="middle" font-size="12" font-weight="400">dimension</text>
<text x="32" y="125" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 125)">error (log scale)</text>
<rect x="91.5" y="216.7" width="23" height="13.3" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="187.5" y="147.4" width="23" height="82.6" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="283.5" y="102.5" width="23" height="127.5" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="379.5" y="84.1" width="23" height="145.9" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="475.5" y="27.8" width="23" height="202.2" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="116.5" y="118.9" width="23" height="111.1" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="212.5" y="116.6" width="23" height="113.4" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="308.5" y="111.4" width="23" height="118.6" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="404.5" y="106.6" width="23" height="123.4" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="500.5" y="101.1" width="23" height="128.9" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="141.4" y="210.5" width="23" height="19.5" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="237.4" y="168.4" width="23" height="61.6" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="333.4" y="138.5" width="23" height="91.5" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="429.4" y="119.5" width="23" height="110.5" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="525.4" y="102.6" width="23" height="127.4" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<line x1="92" y1="24" x2="114" y2="24" style="stroke:var(--red);stroke-width:2.5"/>
<text x="120" y="28" text-anchor="start" font-size="11" font-weight="400">grid (same budget)</text>
<line x1="232" y1="24" x2="254" y2="24" style="stroke:var(--blue);stroke-width:2.5"/>
<text x="260" y="28" text-anchor="start" font-size="11" font-weight="400">Monte Carlo</text>
<line x1="372" y1="24" x2="394" y2="24" style="stroke:var(--green);stroke-width:2.5"/>
<text x="400" y="28" text-anchor="start" font-size="11" font-weight="400">Sobol</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The same integral (exact answer 1) with a budget of 65,536 points. In 20 dimensions the grid can afford one point per axis and is off by a factor of thousands. Monte Carlo hardly notices the dimension.</figcaption>
</figure>

| dimension | grid error | Monte Carlo error | Sobol error |
|---|---|---|---|
| 1 | $10^{-10}$ | $2\times10^{-3}$ | $3\times10^{-10}$ |
| 2 | $10^{-5}$ | $2\times10^{-3}$ | $4\times10^{-7}$ |
| 5 | 0.03 | 0.006 | $6\times10^{-5}$ |
| 10 | 0.6 | 0.013 | 0.0014 |
| 20 | 8,400 | 0.033 | 0.025 |

In 20 dimensions the grid can only afford one point per axis (the centre of the cube), and gets an answer off by a factor of 8,000. Monte Carlo's error grows a little (because $\sigma$ grows for this particular $f$), but stays usable. And real problems are often far higher-dimensional: pricing an option on a path of 250 daily prices is a 250-dimensional integral; a light path bouncing five times in a rendered scene is a 10-plus-dimensional one; Bayesian posteriors in the previous series often have thousands of dimensions.

## Beating $1/\sqrt N$, part 1: quasi-random points

Random points clump: by pure chance, some regions get too many and others too few (look at the left panel of the dart figure). **Quasi-Monte Carlo** replaces them with deterministic sequences designed to fill space evenly, like Sobol or Halton sequences. Their "discrepancy" (how unevenly they cover boxes) is about $(\log N)^d/N$, and the Koksma–Hlawka inequality turns that into an error bound of roughly

$$|\hat I_N - I| \lesssim V(f)\,\frac{(\log N)^d}{N},$$

where $V(f)$ measures how wiggly $f$ is. For moderate $d$ that's close to $1/N$: 100 times more points buy *two* digits, not one. On the darts, Sobol points were about 30 times more accurate than random ones at a million points. In the table, Sobol wins by orders of magnitude up to 10 dimensions, but by 20 its advantage has mostly gone for this integrand, as the $(\log N)^d$ factor predicts.

Why does it still work so well in finance with hundreds of dimensions? Because in many real integrands only a few directions (or combinations) really matter, the "effective dimension" is low. Scrambled Sobol points are now standard in derivative pricing and in film rendering. Scrambling (randomizing them in a way that keeps their evenness) also gives back an error bar, by repeating with a few independent scrambles.

## Beating $1/\sqrt N$, part 2: reduce the variance

The error is $\sigma/\sqrt N$. You can't easily change $\sqrt N$, but you can often shrink $\sigma$ dramatically. Three classic tricks:

**Importance sampling.** Sample from a different density $q$ that puts more points where $f$ matters, and correct with weights:

$$I = \int f(x)\,p(x)\,dx = \int f(x)\,\frac{p(x)}{q(x)}\,q(x)\,dx \approx \frac1N\sum_{i=1}^N f(Y_i)\,\frac{p(Y_i)}{q(Y_i)}, \quad Y_i\sim q.$$

The ideal $q$ is proportional to $|f|\,p$, which gives zero variance (but needs the answer to build). A good approximation of it is often easy.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="A standard normal density centred at zero, a shaded tail beyond 4 magnified a thousand times, and a dashed proposal density centred at 4 that puts half its samples in that tail" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="220" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="220" x2="80" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="239" text-anchor="middle" font-size="11" font-weight="400">-4</text>
<line x1="160" y1="220" x2="160" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="160" y="239" text-anchor="middle" font-size="11" font-weight="400">-2</text>
<line x1="240" y1="220" x2="240" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="240" y="239" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="320" y1="220" x2="320" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="239" text-anchor="middle" font-size="11" font-weight="400">2</text>
<line x1="400" y1="220" x2="400" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="400" y="239" text-anchor="middle" font-size="11" font-weight="400">4</text>
<line x1="480" y1="220" x2="480" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="480" y="239" text-anchor="middle" font-size="11" font-weight="400">6</text>
<line x1="560" y1="220" x2="560" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="239" text-anchor="middle" font-size="11" font-weight="400">8</text>
<line x1="80" y1="220" x2="560" y2="220" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="220" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="224" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="80" y1="124.8" x2="560" y2="124.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="124.8" x2="80" y2="124.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="128.8" text-anchor="end" font-size="11" font-weight="400">0.2</text>
<line x1="80" y1="29.5" x2="560" y2="29.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="29.5" x2="80" y2="29.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="33.5" text-anchor="end" font-size="11" font-weight="400">0.4</text>
<text x="320" y="258" text-anchor="middle" font-size="12" font-weight="400">x</text>
<text x="32" y="120" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 120)">density</text>
<path d="M400.0 220.0 L400.0 156.3 L401.2 163.5 L402.4 170.0 L403.6 175.8 L404.8 180.9 L406.0 185.5 L407.2 189.5 L408.4 193.1 L409.6 196.4 L410.8 199.2 L412.0 201.7 L413.2 203.9 L414.4 205.9 L415.6 207.6 L416.8 209.2 L418.0 210.5 L419.2 211.7 L420.5 212.8 L421.7 213.7 L422.9 214.5 L424.1 215.2 L425.3 215.8 L426.5 216.4 L427.7 216.8 L428.9 217.3 L430.1 217.6 L431.3 217.9 L432.5 218.2 L433.7 218.5 L434.9 218.7 L436.1 218.9 L437.3 219.0 L438.5 219.1 L439.7 219.3 L440.9 219.4 L442.1 219.5 L443.3 219.5 L444.5 219.6 L445.7 219.7 L446.9 219.7 L448.1 219.7 L449.3 219.8 L450.5 219.8 L451.7 219.8 L452.9 219.9 L454.1 219.9 L455.3 219.9 L456.5 219.9 L457.7 219.9 L458.9 219.9 L460.2 219.9 L461.4 220.0 L462.6 220.0 L463.8 220.0 L465.0 220.0 L466.2 220.0 L467.4 220.0 L468.6 220.0 L469.8 220.0 L471.0 220.0 L472.2 220.0 L473.4 220.0 L474.6 220.0 L475.8 220.0 L477.0 220.0 L478.2 220.0 L479.4 220.0 L480.6 220.0 L481.8 220.0 L483.0 220.0 L484.2 220.0 L485.4 220.0 L486.6 220.0 L487.8 220.0 L489.0 220.0 L490.2 220.0 L491.4 220.0 L492.6 220.0 L493.8 220.0 L495.0 220.0 L496.2 220.0 L497.4 220.0 L498.6 220.0 L499.8 220.0 L501.1 220.0 L502.3 220.0 L503.5 220.0 L504.7 220.0 L505.9 220.0 L507.1 220.0 L508.3 220.0 L509.5 220.0 L510.7 220.0 L511.9 220.0 L513.1 220.0 L514.3 220.0 L515.5 220.0 L516.7 220.0 L517.9 220.0 L519.1 220.0 L520.3 220.0 L521.5 220.0 L522.7 220.0 L523.9 220.0 L525.1 220.0 L526.3 220.0 L527.5 220.0 L528.7 220.0 L529.9 220.0 L531.1 220.0 L532.3 220.0 L533.5 220.0 L534.7 220.0 L535.9 220.0 L537.1 220.0 L538.3 220.0 L539.5 220.0 L540.8 220.0 L542.0 220.0 L543.2 220.0 L544.4 220.0 L545.6 220.0 L546.8 220.0 L548.0 220.0 L549.2 220.0 L550.4 220.0 L551.6 220.0 L552.8 220.0 L554.0 220.0 L555.2 220.0 L556.4 220.0 L557.6 220.0 L558.8 220.0 L560.0 220.0 L560.0 220.0 Z" style="fill:var(--red-soft);stroke:none"/>
<path d="M80 219.9 L81.2 219.9 L82.4 219.9 L83.6 219.9 L84.8 219.9 L86 219.9 L87.2 219.9 L88.4 219.9 L89.6 219.8 L90.8 219.8 L92 219.8 L93.2 219.8 L94.4 219.7 L95.6 219.7 L96.8 219.7 L98 219.7 L99.2 219.6 L100.5 219.6 L101.7 219.5 L102.9 219.5 L104.1 219.4 L105.3 219.3 L106.5 219.3 L107.7 219.2 L108.9 219.1 L110.1 219 L111.3 218.9 L112.5 218.8 L113.7 218.7 L114.9 218.6 L116.1 218.4 L117.3 218.3 L118.5 218.1 L119.7 217.9 L120.9 217.7 L122.1 217.5 L123.3 217.3 L124.5 217.1 L125.7 216.8 L126.9 216.5 L128.1 216.2 L129.3 215.9 L130.5 215.5 L131.7 215.1 L132.9 214.7 L134.1 214.3 L135.3 213.8 L136.5 213.3 L137.7 212.8 L138.9 212.2 L140.2 211.6 L141.4 210.9 L142.6 210.2 L143.8 209.5 L145 208.7 L146.2 207.9 L147.4 207 L148.6 206.1 L149.8 205.1 L151 204 L152.2 202.9 L153.4 201.8 L154.6 200.6 L155.8 199.3 L157 197.9 L158.2 196.5 L159.4 195.1 L160.6 193.5 L161.8 191.9 L163 190.2 L164.2 188.4 L165.4 186.6 L166.6 184.7 L167.8 182.7 L169 180.6 L170.2 178.5 L171.4 176.3 L172.6 174 L173.8 171.6 L175 169.2 L176.2 166.7 L177.4 164.1 L178.6 161.4 L179.8 158.7 L181.1 155.9 L182.3 153 L183.5 150 L184.7 147 L185.9 144 L187.1 140.9 L188.3 137.7 L189.5 134.5 L190.7 131.2 L191.9 127.9 L193.1 124.5 L194.3 121.1 L195.5 117.7 L196.7 114.3 L197.9 110.8 L199.1 107.4 L200.3 103.9 L201.5 100.4 L202.7 97 L203.9 93.6 L205.1 90.1 L206.3 86.7 L207.5 83.4 L208.7 80.1 L209.9 76.8 L211.1 73.6 L212.3 70.4 L213.5 67.4 L214.7 64.4 L215.9 61.5 L217.1 58.6 L218.3 55.9 L219.5 53.3 L220.8 50.8 L222 48.4 L223.2 46.1 L224.4 44 L225.6 42 L226.8 40.1 L228 38.4 L229.2 36.9 L230.4 35.4 L231.6 34.2 L232.8 33.1 L234 32.2 L235.2 31.4 L236.4 30.8 L237.6 30.4 L238.8 30.1 L240 30 L241.2 30.1 L242.4 30.4 L243.6 30.8 L244.8 31.4 L246 32.2 L247.2 33.1 L248.4 34.2 L249.6 35.4 L250.8 36.9 L252 38.4 L253.2 40.1 L254.4 42 L255.6 44 L256.8 46.1 L258 48.4 L259.2 50.8 L260.5 53.3 L261.7 55.9 L262.9 58.6 L264.1 61.5 L265.3 64.4 L266.5 67.4 L267.7 70.4 L268.9 73.6 L270.1 76.8 L271.3 80.1 L272.5 83.4 L273.7 86.7 L274.9 90.1 L276.1 93.6 L277.3 97 L278.5 100.4 L279.7 103.9 L280.9 107.4 L282.1 110.8 L283.3 114.3 L284.5 117.7 L285.7 121.1 L286.9 124.5 L288.1 127.9 L289.3 131.2 L290.5 134.5 L291.7 137.7 L292.9 140.9 L294.1 144 L295.3 147 L296.5 150 L297.7 153 L298.9 155.9 L300.2 158.7 L301.4 161.4 L302.6 164.1 L303.8 166.7 L305 169.2 L306.2 171.6 L307.4 174 L308.6 176.3 L309.8 178.5 L311 180.6 L312.2 182.7 L313.4 184.7 L314.6 186.6 L315.8 188.4 L317 190.2 L318.2 191.9 L319.4 193.5 L320.6 195.1 L321.8 196.5 L323 197.9 L324.2 199.3 L325.4 200.6 L326.6 201.8 L327.8 202.9 L329 204 L330.2 205.1 L331.4 206.1 L332.6 207 L333.8 207.9 L335 208.7 L336.2 209.5 L337.4 210.2 L338.6 210.9 L339.8 211.6 L341.1 212.2 L342.3 212.8 L343.5 213.3 L344.7 213.8 L345.9 214.3 L347.1 214.7 L348.3 215.1 L349.5 215.5 L350.7 215.9 L351.9 216.2 L353.1 216.5 L354.3 216.8 L355.5 217.1 L356.7 217.3 L357.9 217.5 L359.1 217.7 L360.3 217.9 L361.5 218.1 L362.7 218.3 L363.9 218.4 L365.1 218.6 L366.3 218.7 L367.5 218.8 L368.7 218.9 L369.9 219 L371.1 219.1 L372.3 219.2 L373.5 219.3 L374.7 219.3 L375.9 219.4 L377.1 219.5 L378.3 219.5 L379.5 219.6 L380.8 219.6 L382 219.7 L383.2 219.7 L384.4 219.7 L385.6 219.7 L386.8 219.8 L388 219.8 L389.2 219.8 L390.4 219.8 L391.6 219.9 L392.8 219.9 L394 219.9 L395.2 219.9 L396.4 219.9 L397.6 219.9 L398.8 219.9 L400 219.9 L401.2 219.9 L402.4 219.9 L403.6 220 L404.8 220 L406 220 L407.2 220 L408.4 220 L409.6 220 L410.8 220 L412 220 L413.2 220 L414.4 220 L415.6 220 L416.8 220 L418 220 L419.2 220 L420.5 220 L421.7 220 L422.9 220 L424.1 220 L425.3 220 L426.5 220 L427.7 220 L428.9 220 L430.1 220 L431.3 220 L432.5 220 L433.7 220 L434.9 220 L436.1 220 L437.3 220 L438.5 220 L439.7 220 L440.9 220 L442.1 220 L443.3 220 L444.5 220 L445.7 220 L446.9 220 L448.1 220 L449.3 220 L450.5 220 L451.7 220 L452.9 220 L454.1 220 L455.3 220 L456.5 220 L457.7 220 L458.9 220 L460.2 220 L461.4 220 L462.6 220 L463.8 220 L465 220 L466.2 220 L467.4 220 L468.6 220 L469.8 220 L471 220 L472.2 220 L473.4 220 L474.6 220 L475.8 220 L477 220 L478.2 220 L479.4 220 L480.6 220 L481.8 220 L483 220 L484.2 220 L485.4 220 L486.6 220 L487.8 220 L489 220 L490.2 220 L491.4 220 L492.6 220 L493.8 220 L495 220 L496.2 220 L497.4 220 L498.6 220 L499.8 220 L501.1 220 L502.3 220 L503.5 220 L504.7 220 L505.9 220 L507.1 220 L508.3 220 L509.5 220 L510.7 220 L511.9 220 L513.1 220 L514.3 220 L515.5 220 L516.7 220 L517.9 220 L519.1 220 L520.3 220 L521.5 220 L522.7 220 L523.9 220 L525.1 220 L526.3 220 L527.5 220 L528.7 220 L529.9 220 L531.1 220 L532.3 220 L533.5 220 L534.7 220 L535.9 220 L537.1 220 L538.3 220 L539.5 220 L540.8 220 L542 220 L543.2 220 L544.4 220 L545.6 220 L546.8 220 L548 220 L549.2 220 L550.4 220 L551.6 220 L552.8 220 L554 220 L555.2 220 L556.4 220 L557.6 220 L558.8 220 L560 220" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 220 L81.2 220 L82.4 220 L83.6 220 L84.8 220 L86 220 L87.2 220 L88.4 220 L89.6 220 L90.8 220 L92 220 L93.2 220 L94.4 220 L95.6 220 L96.8 220 L98 220 L99.2 220 L100.5 220 L101.7 220 L102.9 220 L104.1 220 L105.3 220 L106.5 220 L107.7 220 L108.9 220 L110.1 220 L111.3 220 L112.5 220 L113.7 220 L114.9 220 L116.1 220 L117.3 220 L118.5 220 L119.7 220 L120.9 220 L122.1 220 L123.3 220 L124.5 220 L125.7 220 L126.9 220 L128.1 220 L129.3 220 L130.5 220 L131.7 220 L132.9 220 L134.1 220 L135.3 220 L136.5 220 L137.7 220 L138.9 220 L140.2 220 L141.4 220 L142.6 220 L143.8 220 L145 220 L146.2 220 L147.4 220 L148.6 220 L149.8 220 L151 220 L152.2 220 L153.4 220 L154.6 220 L155.8 220 L157 220 L158.2 220 L159.4 220 L160.6 220 L161.8 220 L163 220 L164.2 220 L165.4 220 L166.6 220 L167.8 220 L169 220 L170.2 220 L171.4 220 L172.6 220 L173.8 220 L175 220 L176.2 220 L177.4 220 L178.6 220 L179.8 220 L181.1 220 L182.3 220 L183.5 220 L184.7 220 L185.9 220 L187.1 220 L188.3 220 L189.5 220 L190.7 220 L191.9 220 L193.1 220 L194.3 220 L195.5 220 L196.7 220 L197.9 220 L199.1 220 L200.3 220 L201.5 220 L202.7 220 L203.9 220 L205.1 220 L206.3 220 L207.5 220 L208.7 220 L209.9 220 L211.1 220 L212.3 220 L213.5 220 L214.7 220 L215.9 220 L217.1 220 L218.3 220 L219.5 220 L220.8 220 L222 220 L223.2 220 L224.4 220 L225.6 220 L226.8 220 L228 220 L229.2 220 L230.4 220 L231.6 220 L232.8 220 L234 220 L235.2 220 L236.4 220 L237.6 219.9 L238.8 219.9 L240 219.9 L241.2 219.9 L242.4 219.9 L243.6 219.9 L244.8 219.9 L246 219.9 L247.2 219.9 L248.4 219.9 L249.6 219.8 L250.8 219.8 L252 219.8 L253.2 219.8 L254.4 219.7 L255.6 219.7 L256.8 219.7 L258 219.7 L259.2 219.6 L260.5 219.6 L261.7 219.5 L262.9 219.5 L264.1 219.4 L265.3 219.3 L266.5 219.3 L267.7 219.2 L268.9 219.1 L270.1 219 L271.3 218.9 L272.5 218.8 L273.7 218.7 L274.9 218.6 L276.1 218.4 L277.3 218.3 L278.5 218.1 L279.7 217.9 L280.9 217.7 L282.1 217.5 L283.3 217.3 L284.5 217.1 L285.7 216.8 L286.9 216.5 L288.1 216.2 L289.3 215.9 L290.5 215.5 L291.7 215.1 L292.9 214.7 L294.1 214.3 L295.3 213.8 L296.5 213.3 L297.7 212.8 L298.9 212.2 L300.2 211.6 L301.4 210.9 L302.6 210.2 L303.8 209.5 L305 208.7 L306.2 207.9 L307.4 207 L308.6 206.1 L309.8 205.1 L311 204 L312.2 202.9 L313.4 201.8 L314.6 200.6 L315.8 199.3 L317 197.9 L318.2 196.5 L319.4 195.1 L320.6 193.5 L321.8 191.9 L323 190.2 L324.2 188.4 L325.4 186.6 L326.6 184.7 L327.8 182.7 L329 180.6 L330.2 178.5 L331.4 176.3 L332.6 174 L333.8 171.6 L335 169.2 L336.2 166.7 L337.4 164.1 L338.6 161.4 L339.8 158.7 L341.1 155.9 L342.3 153 L343.5 150 L344.7 147 L345.9 144 L347.1 140.9 L348.3 137.7 L349.5 134.5 L350.7 131.2 L351.9 127.9 L353.1 124.5 L354.3 121.1 L355.5 117.7 L356.7 114.3 L357.9 110.8 L359.1 107.4 L360.3 103.9 L361.5 100.4 L362.7 97 L363.9 93.6 L365.1 90.1 L366.3 86.7 L367.5 83.4 L368.7 80.1 L369.9 76.8 L371.1 73.6 L372.3 70.4 L373.5 67.4 L374.7 64.4 L375.9 61.5 L377.1 58.6 L378.3 55.9 L379.5 53.3 L380.8 50.8 L382 48.4 L383.2 46.1 L384.4 44 L385.6 42 L386.8 40.1 L388 38.4 L389.2 36.9 L390.4 35.4 L391.6 34.2 L392.8 33.1 L394 32.2 L395.2 31.4 L396.4 30.8 L397.6 30.4 L398.8 30.1 L400 30 L401.2 30.1 L402.4 30.4 L403.6 30.8 L404.8 31.4 L406 32.2 L407.2 33.1 L408.4 34.2 L409.6 35.4 L410.8 36.9 L412 38.4 L413.2 40.1 L414.4 42 L415.6 44 L416.8 46.1 L418 48.4 L419.2 50.8 L420.5 53.3 L421.7 55.9 L422.9 58.6 L424.1 61.5 L425.3 64.4 L426.5 67.4 L427.7 70.4 L428.9 73.6 L430.1 76.8 L431.3 80.1 L432.5 83.4 L433.7 86.7 L434.9 90.1 L436.1 93.6 L437.3 97 L438.5 100.4 L439.7 103.9 L440.9 107.4 L442.1 110.8 L443.3 114.3 L444.5 117.7 L445.7 121.1 L446.9 124.5 L448.1 127.9 L449.3 131.2 L450.5 134.5 L451.7 137.7 L452.9 140.9 L454.1 144 L455.3 147 L456.5 150 L457.7 153 L458.9 155.9 L460.2 158.7 L461.4 161.4 L462.6 164.1 L463.8 166.7 L465 169.2 L466.2 171.6 L467.4 174 L468.6 176.3 L469.8 178.5 L471 180.6 L472.2 182.7 L473.4 184.7 L474.6 186.6 L475.8 188.4 L477 190.2 L478.2 191.9 L479.4 193.5 L480.6 195.1 L481.8 196.5 L483 197.9 L484.2 199.3 L485.4 200.6 L486.6 201.8 L487.8 202.9 L489 204 L490.2 205.1 L491.4 206.1 L492.6 207 L493.8 207.9 L495 208.7 L496.2 209.5 L497.4 210.2 L498.6 210.9 L499.8 211.6 L501.1 212.2 L502.3 212.8 L503.5 213.3 L504.7 213.8 L505.9 214.3 L507.1 214.7 L508.3 215.1 L509.5 215.5 L510.7 215.9 L511.9 216.2 L513.1 216.5 L514.3 216.8 L515.5 217.1 L516.7 217.3 L517.9 217.5 L519.1 217.7 L520.3 217.9 L521.5 218.1 L522.7 218.3 L523.9 218.4 L525.1 218.6 L526.3 218.7 L527.5 218.8 L528.7 218.9 L529.9 219 L531.1 219.1 L532.3 219.2 L533.5 219.3 L534.7 219.3 L535.9 219.4 L537.1 219.5 L538.3 219.5 L539.5 219.6 L540.8 219.6 L542 219.7 L543.2 219.7 L544.4 219.7 L545.6 219.7 L546.8 219.8 L548 219.8 L549.2 219.8 L550.4 219.8 L551.6 219.9 L552.8 219.9 L554 219.9 L555.2 219.9 L556.4 219.9 L557.6 219.9 L558.8 219.9 L560 219.9" style="fill:none;stroke:var(--green);stroke-width:2.5" stroke-dasharray="5 4"/>
<path d="M400 220 L400 20" style="fill:none;stroke:var(--red);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="88" y="48.6" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">what we have: N(0,1)</text>
<text x="444" y="48.6" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">what we sample: N(4,1)</text>
<text x="476" y="153.3" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">the event x &gt; 4</text>
<text x="476" y="165.2" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--red)">(tail drawn 1000 times taller)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Importance sampling: draw from a distribution that lands in the region you care about, then reweight each sample by how much more likely it is under the real distribution.</figcaption>
</figure>

The example where this is essential is **rare events**. What's the probability that a standard normal exceeds 4? It's $3.17\times10^{-5}$. With 100,000 plain samples you expect about 3 hits; the estimate has a relative error of 54%, and 4% of runs see no hits at all and report probability zero. Sampling from $N(4,1)$ instead, so half the samples land in the tail, and weighting each by $p(y)/q(y) = e^{-4y+8}$, the relative error drops to 0.7%. Same number of samples, variance about 6,700 times smaller. Reliability engineering (how likely is this bridge or power grid to fail?), particle physics and rendering (send light rays toward the lamps, not the walls) all rely on this.

**Control variates.** If you know the exact integral of some $g$ that's similar to $f$, estimate $\int (f - g)$ by Monte Carlo and add $\int g$ back. The variance is that of $f-g$, which may be tiny. Pricing an exotic option using a similar option with a closed-form price is the textbook case.

**Antithetic variates and stratification.** Pair each sample $U$ with $1-U$ so errors partly cancel; or split the domain into strata and sample each one proportionally. Both force the samples to be more balanced than pure chance would make them, which is the same instinct as quasi-Monte Carlo.

## When you can't even sample: Markov chains

All of the above assumes you can draw samples from $p$. Often you can't: in Bayesian statistics or statistical physics you only know $p$ up to a constant. **Markov chain Monte Carlo** (Metropolis et al., 1953, the same Los Alamos group) builds a random walk whose long-run distribution is $p$, and averages along it. The samples are correlated, so the effective $N$ is smaller, but the $1/\sqrt{N_{\text{eff}}}$ law still holds. I covered MCMC in the Probability series, so I'll just note that it's the same estimator, with a smarter way of producing the $\mathbf{X}_i$.

## What I take from this

**Every integral is an average.** Sample and average; the estimator is unbiased and comes with its own error bar.

**Error $\sim\sigma/\sqrt N$, independent of dimension.** Slow in low dimensions, unbeatable in high ones where grids collapse.

**Spread the points evenly.** Quasi-random sequences approach $1/N$ when the effective dimension is modest.

**Shrink $\sigma$.** Importance sampling, control variates and stratification can be worth thousands of times more samples, especially for rare events.

Next: Monte Carlo handles high-dimensional integrals. For the partial differential equations of physics, in two or three dimensions with complicated shapes, we go back to dividing space up, but cleverly. The finite element method.

<p class="code-note"><span class="code-tag">Code</span> The darts, the grid/Monte Carlo/Sobol comparison across dimensions, and the rare-event importance sampling are in <a href="https://github.com/tqdpham96/blog/blob/main/code/m05_monte_carlo.py"><code>m05_monte_carlo.py</code></a>.</p>

**References**

1. Metropolis, N., & Ulam, S. (1949). The Monte Carlo method. *Journal of the American Statistical Association*, 44(247), 335-341.
2. Eckhardt, R. (1987). Stan Ulam, John von Neumann, and the Monte Carlo method. *Los Alamos Science*, 15, 131-137.
3. Owen, A. B. (2013). *Monte Carlo Theory, Methods and Examples*. (Online book.)
4. Glasserman, P. (2003). *Monte Carlo Methods in Financial Engineering*. Springer.
5. Sobol, I. M. (1967). On the distribution of points in a cube and the approximate evaluation of integrals. *USSR Computational Mathematics and Mathematical Physics*, 7(4), 86-112.
6. Dick, J., Kuo, F. Y., & Sloan, I. H. (2013). High-dimensional integration: the quasi-Monte Carlo way. *Acta Numerica*, 22, 133-288.
7. Veach, E. (1997). *Robust Monte Carlo Methods for Light Transport Simulation*. PhD thesis, Stanford University.
8. Metropolis, N., Rosenbluth, A. W., Rosenbluth, M. N., Teller, A. H., & Teller, E. (1953). Equation of state calculations by fast computing machines. *Journal of Chemical Physics*, 21(6), 1087-1092.
