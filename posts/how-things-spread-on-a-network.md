[category]: <> (Math)
[date]: <> (2026/09/16)
[title]: <> (Graph Laplacians and Spectral Methods (How things spread on a network))
[pandoc]: <> (--mathjax)

Between 1970 and 1972, the sociologist Wayne Zachary watched a university karate club in the US. He recorded which of its 34 members were friends outside the club. During his study, a dispute between the instructor and the club's president split the club in two: about half the members followed the instructor to a new club, the rest stayed with the president.

Here's the remarkable part. Take only the friendship network, recorded before the split, with no information about the dispute. Compute one eigenvector of one matrix. Its signs predict which side 32 of the 34 members ended up on.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 335" role="img" aria-label="Zachary&#x27;s karate club friendship network drawn as dots and lines. Nodes are coloured red or blue by the sign of the Laplacian&#x27;s second eigenvector, and shaped by which faction each member actually joined. The colours match the shapes for all but two members" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="285.5" y1="203" x2="315.1" y2="166.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="245.1" y2="158.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="325.1" y2="193.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="252.3" y2="249.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="266.9" y2="273.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="298.2" y2="271.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="314.3" y2="180" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="239.1" y2="128.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="217.4" y2="263.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="351.8" y2="251.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="395.5" y2="230" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="275.9" y2="154.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="420" y2="208.6" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="341.5" y2="143.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="396.5" y2="189.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="285.5" y1="203" x2="156.1" y2="124.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="245.1" y2="158.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="325.1" y2="193.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="314.3" y2="180" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="275.9" y2="154.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="420" y2="208.6" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="341.5" y2="143.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="396.5" y2="189.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="315.1" y1="166.1" x2="270.4" y2="106" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="325.1" y2="193.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="314.3" y2="180" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="239.1" y2="128.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="108.1" y2="145.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="275.9" y2="154.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="129.1" y2="112.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="164.2" y2="148" style="stroke:var(--divider);stroke-width:1"/>
<line x1="245.1" y1="158.4" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="325.1" y1="193.1" x2="314.3" y2="180" style="stroke:var(--divider);stroke-width:1"/>
<line x1="325.1" y1="193.1" x2="395.5" y2="230" style="stroke:var(--divider);stroke-width:1"/>
<line x1="325.1" y1="193.1" x2="275.9" y2="154.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="252.3" y1="249.8" x2="298.2" y2="271.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="252.3" y1="249.8" x2="217.4" y2="263.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="266.9" y1="273.9" x2="298.2" y2="271.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="266.9" y1="273.9" x2="217.4" y2="263.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="266.9" y1="273.9" x2="288.6" y2="315" style="stroke:var(--divider);stroke-width:1"/>
<line x1="298.2" y1="271.2" x2="288.6" y2="315" style="stroke:var(--divider);stroke-width:1"/>
<line x1="239.1" y1="128.5" x2="270.4" y2="106" style="stroke:var(--divider);stroke-width:1"/>
<line x1="239.1" y1="128.5" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="239.1" y1="128.5" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="108.1" y1="145.5" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="275.9" y1="154.5" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="112.8" y1="56.7" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="112.8" y1="56.7" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="257.1" y1="63" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="257.1" y1="63" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="123.9" y1="29.2" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="123.9" y1="29.2" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="341.5" y1="143.4" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="200.5" y1="25" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="200.5" y1="25" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="161.3" y1="46.4" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="161.3" y1="46.4" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="137.7" y1="81.5" x2="86.9" y2="104.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="137.7" y1="81.5" x2="129.1" y2="112.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="137.7" y1="81.5" x2="204.9" y2="50.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="137.7" y1="81.5" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="137.7" y1="81.5" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="40" y1="118.2" x2="86.9" y2="104.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="40" y1="118.2" x2="129.1" y2="112.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="40" y1="118.2" x2="156.1" y2="124.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="86.9" y1="104.1" x2="156.1" y2="124.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="253.7" y1="29.2" x2="204.9" y2="50.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="253.7" y1="29.2" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="129.1" y1="112.3" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="164.2" y1="148" x2="156.1" y2="124.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="164.2" y1="148" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="204.9" y1="50.9" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="204.9" y1="50.9" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="270.4" y1="106" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="270.4" y1="106" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="156.1" y1="124.4" x2="195.5" y2="81.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="156.1" y1="124.4" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="195.5" y1="81.2" x2="197.1" y2="93.4" style="stroke:var(--divider);stroke-width:1"/>
<circle cx="285.5" cy="203.0" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="315.1" cy="166.1" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="245.1" cy="158.4" r="7.5" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="245.1" cy="158.4" r="13" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<circle cx="325.1" cy="193.1" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="252.3" cy="249.8" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="266.9" cy="273.9" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="298.2" cy="271.2" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="314.3" cy="180.0" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="239.1" cy="128.5" r="7.5" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="239.1" cy="128.5" r="13" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<rect x="101.1" y="138.5" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="217.4" cy="263.7" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="351.8" cy="251.1" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="395.5" cy="230.0" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="275.9" cy="154.5" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<rect x="105.8" y="49.7" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="250.1" y="56.0" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="288.6" cy="315.0" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="420.0" cy="208.6" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<rect x="116.9" y="22.2" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="341.5" cy="143.4" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<rect x="193.5" y="18.0" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<circle cx="396.5" cy="189.7" r="7.5" style="fill:var(--red);stroke:var(--surface);stroke-width:1.5"/>
<rect x="154.3" y="39.4" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="130.7" y="74.5" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="33.0" y="111.2" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="79.9" y="97.1" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="246.7" y="22.2" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="122.1" y="105.3" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="157.2" y="141.0" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="197.9" y="43.9" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="263.4" y="99.0" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="149.1" y="117.4" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="188.5" y="74.2" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<rect x="190.1" y="86.4" width="14" height="14" style="fill:var(--blue);stroke:var(--surface);stroke-width:1.5"/>
<text x="445" y="40" text-anchor="start" font-size="12" font-weight="600">colour: spectral split</text>
<text x="445" y="56" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">(sign of one eigenvector)</text>
<text x="445" y="72" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">red: instructor side</text>
<text x="445" y="88" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--blue)">blue: president side</text>
<circle cx="453" cy="116" r="7" style="fill:var(--muted)"/>
<text x="467" y="120" text-anchor="start" font-size="11" font-weight="400">followed the instructor</text>
<rect x="446" y="135" width="14" height="14" style="fill:var(--muted)"/>
<text x="467" y="146" text-anchor="start" font-size="11" font-weight="400">followed the president</text>
<circle cx="453" cy="174" r="11" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<text x="467" y="178" text-anchor="start" font-size="11" font-weight="400">the 2 it got wrong</text>
<text x="445" y="215" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">34 members, 78 friendships</text>
<text x="445" y="231" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">no information about the</text>
<text x="445" y="247" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">split was used</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Zachary's karate club. Colour comes from one eigenvector of the friendship network; shape is what actually happened when the club split. 32 of 34 match.</figcaption>
</figure>

That matrix is the **graph Laplacian**, and it's the bridge between this series' two big themes: the Fourier and SVD posts (eigenvectors as the natural "frequencies" of something) and the PDE posts (heat spreading through space). Networks are everywhere in modern science: friendships, the web, power grids, road maps, protein interactions, the brain's wiring, the molecules a drug model looks at, the mesh from the FEM post. The Laplacian is how you do calculus on them.

## From the heat equation to a matrix

Recall the heat equation, $\partial u/\partial t = \nabla^2 u$: heat flows from hot to cold, at a rate proportional to the difference. On a network, let $u_i$ be the "heat" at node $i$, and let heat flow along each edge in proportion to the difference across it:

$$\frac{du_i}{dt} = \sum_{j \sim i} (u_j - u_i) = -\Big(d_i u_i - \sum_j A_{ij}u_j\Big),$$

where $A$ is the adjacency matrix ($A_{ij}=1$ if $i$ and $j$ are linked) and $d_i$ is the degree of node $i$ (its number of links). In matrix form,

$$\frac{d\mathbf u}{dt} = -L\,\mathbf u, \qquad L = D - A,$$

with $D$ the diagonal matrix of degrees. $L$ is the **graph Laplacian**. It's the exact analogue of $-\nabla^2$: on a grid graph it *is* the finite-difference Laplacian from the FEM post. The solution is $\mathbf u(t) = e^{-tL}\mathbf u(0)$, and here is what it looks like when a unit of heat (or a rumour) starts at the instructor:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Three copies of the karate network showing a unit of heat starting at the instructor&#x27;s node and spreading. Early on only his neighbours are warm; later his whole faction is; the other faction warms more slowly" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="124.8" y1="119.3" x2="138.1" y2="97.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="106.7" y2="93.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="142.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="110" y2="146.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="116.5" y2="160.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="130.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="137.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="104.1" y2="75.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="94.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="154.5" y2="147.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="174" y2="135.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="120.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="185" y2="122.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="149.9" y2="84.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="174.5" y2="111.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="124.8" y1="119.3" x2="66.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="106.7" y2="93.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="142.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="137.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="120.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="185" y2="122.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="149.9" y2="84.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="174.5" y2="111.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="138.1" y1="97.7" x2="118.1" y2="62.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="142.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="137.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="104.1" y2="75.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="45.5" y2="85.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="120.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="54.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="70.6" y2="87.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="106.7" y1="93.2" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="142.6" y1="113.5" x2="137.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="142.6" y1="113.5" x2="174" y2="135.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="142.6" y1="113.5" x2="120.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="110" y1="146.8" x2="130.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="110" y1="146.8" x2="94.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="116.5" y1="160.9" x2="130.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="116.5" y1="160.9" x2="94.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="116.5" y1="160.9" x2="126.2" y2="185" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="130.5" y1="159.3" x2="126.2" y2="185" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="104.1" y1="75.7" x2="118.1" y2="62.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="104.1" y1="75.7" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="104.1" y1="75.7" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="45.5" y1="85.6" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="120.5" y1="90.9" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="47.6" y1="33.6" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="47.6" y1="33.6" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="112.1" y1="37.3" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="112.1" y1="37.3" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="52.5" y1="17.5" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="52.5" y1="17.5" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="149.9" y1="84.4" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="86.8" y1="15" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="86.8" y1="15" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="69.2" y1="27.5" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="69.2" y1="27.5" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="58.7" y1="48.1" x2="36" y2="61.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="58.7" y1="48.1" x2="54.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="58.7" y1="48.1" x2="88.8" y2="30.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="58.7" y1="48.1" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="58.7" y1="48.1" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="15" y1="69.7" x2="36" y2="61.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="15" y1="69.7" x2="54.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="15" y1="69.7" x2="66.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="36" y1="61.4" x2="66.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="110.6" y1="17.5" x2="88.8" y2="30.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="110.6" y1="17.5" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="54.9" y1="66.2" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="70.6" y1="87.1" x2="66.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="70.6" y1="87.1" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="88.8" y1="30.2" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="88.8" y1="30.2" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="118.1" y1="62.5" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="118.1" y1="62.5" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="66.9" y1="73.3" x2="84.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="66.9" y1="73.3" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="84.6" y1="48" x2="85.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<circle cx="124.8" cy="119.3" r="7" style="fill:#fde725;stroke:var(--surface);stroke-width:1"/>
<circle cx="138.1" cy="97.7" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="106.7" cy="93.2" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="142.6" cy="113.5" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="110.0" cy="146.8" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="116.5" cy="160.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="130.5" cy="159.3" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="137.7" cy="105.8" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="104.1" cy="75.7" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="45.5" cy="85.6" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="94.4" cy="154.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="154.5" cy="147.5" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="174.0" cy="135.2" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="120.5" cy="90.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="47.6" cy="33.6" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="112.1" cy="37.3" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="126.2" cy="185.0" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="185.0" cy="122.6" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="52.5" cy="17.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="149.9" cy="84.4" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="86.8" cy="15.0" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="174.5" cy="111.6" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="69.2" cy="27.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="58.7" cy="48.1" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="15.0" cy="69.7" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="36.0" cy="61.4" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="110.6" cy="17.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="54.9" cy="66.2" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="70.6" cy="87.1" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="88.8" cy="30.2" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="118.1" cy="62.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="66.9" cy="73.3" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="84.6" cy="48.0" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="85.3" cy="55.1" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<text x="100" y="210" text-anchor="middle" font-size="12" font-weight="600">t = 0.1</text>
<text x="100" y="226" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">7% has crossed to the other faction</text>
<line x1="319.8" y1="119.3" x2="333.1" y2="97.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="301.7" y2="93.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="337.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="305" y2="146.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="311.5" y2="160.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="325.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="332.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="299.1" y2="75.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="289.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="349.5" y2="147.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="369" y2="135.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="315.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="380" y2="122.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="344.9" y2="84.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="369.5" y2="111.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="319.8" y1="119.3" x2="261.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="301.7" y2="93.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="337.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="332.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="315.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="380" y2="122.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="344.9" y2="84.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="369.5" y2="111.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="333.1" y1="97.7" x2="313.1" y2="62.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="337.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="332.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="299.1" y2="75.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="240.5" y2="85.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="315.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="249.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="265.6" y2="87.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="301.7" y1="93.2" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="337.6" y1="113.5" x2="332.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="337.6" y1="113.5" x2="369" y2="135.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="337.6" y1="113.5" x2="315.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="305" y1="146.8" x2="325.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="305" y1="146.8" x2="289.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="311.5" y1="160.9" x2="325.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="311.5" y1="160.9" x2="289.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="311.5" y1="160.9" x2="321.2" y2="185" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="325.5" y1="159.3" x2="321.2" y2="185" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="299.1" y1="75.7" x2="313.1" y2="62.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="299.1" y1="75.7" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="299.1" y1="75.7" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="240.5" y1="85.6" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="315.5" y1="90.9" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="242.6" y1="33.6" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="242.6" y1="33.6" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="307.1" y1="37.3" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="307.1" y1="37.3" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="247.5" y1="17.5" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="247.5" y1="17.5" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="344.9" y1="84.4" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="281.8" y1="15" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="281.8" y1="15" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="264.2" y1="27.5" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="264.2" y1="27.5" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="253.7" y1="48.1" x2="231" y2="61.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="253.7" y1="48.1" x2="249.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="253.7" y1="48.1" x2="283.8" y2="30.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="253.7" y1="48.1" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="253.7" y1="48.1" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="210" y1="69.7" x2="231" y2="61.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="210" y1="69.7" x2="249.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="210" y1="69.7" x2="261.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="231" y1="61.4" x2="261.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="305.6" y1="17.5" x2="283.8" y2="30.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="305.6" y1="17.5" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="249.9" y1="66.2" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="265.6" y1="87.1" x2="261.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="265.6" y1="87.1" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="283.8" y1="30.2" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="283.8" y1="30.2" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="313.1" y1="62.5" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="313.1" y1="62.5" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="261.9" y1="73.3" x2="279.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="261.9" y1="73.3" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="279.6" y1="48" x2="280.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<circle cx="319.8" cy="119.3" r="7" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="333.1" cy="97.7" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="301.7" cy="93.2" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="337.6" cy="113.5" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="305.0" cy="146.8" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="311.5" cy="160.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="325.5" cy="159.3" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="332.7" cy="105.8" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="299.1" cy="75.7" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="240.5" cy="85.6" r="5" style="fill:#482878;stroke:var(--surface);stroke-width:1"/>
<circle cx="289.4" cy="154.9" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="349.5" cy="147.5" r="5" style="fill:#6ece58;stroke:var(--surface);stroke-width:1"/>
<circle cx="369.0" cy="135.2" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="315.5" cy="90.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="242.6" cy="33.6" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="307.1" cy="37.3" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="321.2" cy="185.0" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="380.0" cy="122.6" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="247.5" cy="17.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="344.9" cy="84.4" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="281.8" cy="15.0" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="369.5" cy="111.6" r="5" style="fill:#35b779;stroke:var(--surface);stroke-width:1"/>
<circle cx="264.2" cy="27.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="253.7" cy="48.1" r="5" style="fill:#482878;stroke:var(--surface);stroke-width:1"/>
<circle cx="210.0" cy="69.7" r="5" style="fill:#482878;stroke:var(--surface);stroke-width:1"/>
<circle cx="231.0" cy="61.4" r="5" style="fill:#482878;stroke:var(--surface);stroke-width:1"/>
<circle cx="305.6" cy="17.5" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="249.9" cy="66.2" r="5" style="fill:#482878;stroke:var(--surface);stroke-width:1"/>
<circle cx="265.6" cy="87.1" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="283.8" cy="30.2" r="5" style="fill:#440154;stroke:var(--surface);stroke-width:1"/>
<circle cx="313.1" cy="62.5" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="261.9" cy="73.3" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="279.6" cy="48.0" r="5" style="fill:#482878;stroke:var(--surface);stroke-width:1"/>
<circle cx="280.3" cy="55.1" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<text x="295" y="210" text-anchor="middle" font-size="12" font-weight="600">t = 0.5</text>
<text x="295" y="226" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">20% has crossed to the other faction</text>
<line x1="514.8" y1="119.3" x2="528.1" y2="97.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="496.7" y2="93.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="532.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="500" y2="146.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="506.5" y2="160.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="520.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="527.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="494.1" y2="75.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="484.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="544.5" y2="147.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="564" y2="135.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="510.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="575" y2="122.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="539.9" y2="84.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="564.5" y2="111.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="514.8" y1="119.3" x2="456.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="496.7" y2="93.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="532.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="527.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="510.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="575" y2="122.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="539.9" y2="84.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="564.5" y2="111.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="528.1" y1="97.7" x2="508.1" y2="62.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="532.6" y2="113.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="527.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="494.1" y2="75.7" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="435.5" y2="85.6" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="510.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="444.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="460.6" y2="87.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="496.7" y1="93.2" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="532.6" y1="113.5" x2="527.7" y2="105.8" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="532.6" y1="113.5" x2="564" y2="135.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="532.6" y1="113.5" x2="510.5" y2="90.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="500" y1="146.8" x2="520.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="500" y1="146.8" x2="484.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="506.5" y1="160.9" x2="520.5" y2="159.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="506.5" y1="160.9" x2="484.4" y2="154.9" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="506.5" y1="160.9" x2="516.2" y2="185" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="520.5" y1="159.3" x2="516.2" y2="185" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="494.1" y1="75.7" x2="508.1" y2="62.5" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="494.1" y1="75.7" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="494.1" y1="75.7" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="435.5" y1="85.6" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="510.5" y1="90.9" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="437.6" y1="33.6" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="437.6" y1="33.6" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="502.1" y1="37.3" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="502.1" y1="37.3" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="442.5" y1="17.5" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="442.5" y1="17.5" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="539.9" y1="84.4" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="476.8" y1="15" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="476.8" y1="15" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="459.2" y1="27.5" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="459.2" y1="27.5" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="448.7" y1="48.1" x2="426" y2="61.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="448.7" y1="48.1" x2="444.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="448.7" y1="48.1" x2="478.8" y2="30.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="448.7" y1="48.1" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="448.7" y1="48.1" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="405" y1="69.7" x2="426" y2="61.4" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="405" y1="69.7" x2="444.9" y2="66.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="405" y1="69.7" x2="456.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="426" y1="61.4" x2="456.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="500.6" y1="17.5" x2="478.8" y2="30.2" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="500.6" y1="17.5" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="444.9" y1="66.2" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="460.6" y1="87.1" x2="456.9" y2="73.3" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="460.6" y1="87.1" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="478.8" y1="30.2" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="478.8" y1="30.2" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="508.1" y1="62.5" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="508.1" y1="62.5" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="456.9" y1="73.3" x2="474.6" y2="48" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="456.9" y1="73.3" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<line x1="474.6" y1="48" x2="475.3" y2="55.1" style="stroke:var(--divider);stroke-width:0.8"/>
<circle cx="514.8" cy="119.3" r="7" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="528.1" cy="97.7" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="496.7" cy="93.2" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="532.6" cy="113.5" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="500.0" cy="146.8" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="506.5" cy="160.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="520.5" cy="159.3" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="527.7" cy="105.8" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="494.1" cy="75.7" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="435.5" cy="85.6" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="484.4" cy="154.9" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="544.5" cy="147.5" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="564.0" cy="135.2" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="510.5" cy="90.9" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="437.6" cy="33.6" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="502.1" cy="37.3" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="516.2" cy="185.0" r="5" style="fill:#1f9e89;stroke:var(--surface);stroke-width:1"/>
<circle cx="575.0" cy="122.6" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="442.5" cy="17.5" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="539.9" cy="84.4" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="476.8" cy="15.0" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="564.5" cy="111.6" r="5" style="fill:#26828e;stroke:var(--surface);stroke-width:1"/>
<circle cx="459.2" cy="27.5" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="448.7" cy="48.1" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="405.0" cy="69.7" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="426.0" cy="61.4" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="500.6" cy="17.5" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="444.9" cy="66.2" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="460.6" cy="87.1" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="478.8" cy="30.2" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="508.1" cy="62.5" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="456.9" cy="73.3" r="5" style="fill:#31688e;stroke:var(--surface);stroke-width:1"/>
<circle cx="474.6" cy="48.0" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<circle cx="475.3" cy="55.1" r="5" style="fill:#3e4989;stroke:var(--surface);stroke-width:1"/>
<text x="490" y="210" text-anchor="middle" font-size="12" font-weight="600">t = 2</text>
<text x="490" y="226" text-anchor="middle" font-size="10" font-weight="400" style="fill:var(--muted)">38% has crossed to the other faction</text>
<rect x="200" y="240" width="20" height="10" style="fill:#440154"/>
<rect x="220" y="240" width="20" height="10" style="fill:#482878"/>
<rect x="240" y="240" width="20" height="10" style="fill:#3e4989"/>
<rect x="260" y="240" width="20" height="10" style="fill:#31688e"/>
<rect x="280" y="240" width="20" height="10" style="fill:#26828e"/>
<rect x="300" y="240" width="20" height="10" style="fill:#1f9e89"/>
<rect x="320" y="240" width="20" height="10" style="fill:#35b779"/>
<rect x="340" y="240" width="20" height="10" style="fill:#6ece58"/>
<rect x="360" y="240" width="20" height="10" style="fill:#b5de2b"/>
<rect x="380" y="240" width="20" height="10" style="fill:#fde725"/>
<text x="195" y="249" text-anchor="end" font-size="10" font-weight="400" style="fill:var(--muted)">none</text>
<text x="405" y="249" text-anchor="start" font-size="10" font-weight="400" style="fill:var(--muted)">8% or more</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A unit of heat (or a rumour) starting at the instructor, spreading by the heat equation on the graph. It fills his side of the club first; the few links across slow it down.</figcaption>
</figure>

It spreads quickly through his circle of friends and only slowly across the 11 friendships that cross the eventual split. At $t = 0.5$, 20% has crossed; at $t=2$, 38%; eventually it evens out at 50%, 1/34 per member.

## The Laplacian's eigenvectors are a network's "frequencies"

The key identity, which you can check by expanding:

$$\mathbf{u}^\top L\,\mathbf u = \sum_{\text{edges } (i,j)} (u_i - u_j)^2.$$

It measures how much $\mathbf u$ varies across edges: zero for a constant, large for something that flips sign between neighbours. It's the network version of $\int |\nabla u|^2$, the energy from the FEM post. Three consequences:

- $L$ is symmetric and **positive semi-definite**, so its eigenvalues are real and $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$.
- The constant vector has eigenvalue 0. The **number of zero eigenvalues equals the number of connected pieces** of the network.
- The eigenvectors, sorted by eigenvalue, go from smooth (slowly varying across edges) to rough. They're the graph's version of sine waves. Expanding a signal on the network in this basis is the **graph Fourier transform**, and the heat equation simply damps each component by $e^{-\lambda_k t}$: rough components die fast, smooth ones linger.

For the karate club the smallest eigenvalues are 0, 0.47, 0.91, ...: one connected network, and the second eigenvalue tells you how well connected it is.

## Spectral clustering: cut where the network is thin

Now the clustering. Suppose we want to split the nodes into two groups with few edges between them. Encode a split as a vector with $u_i = +1$ or $-1$. Then

$$\mathbf u^\top L\,\mathbf u = \sum_{(i,j)} (u_i - u_j)^2 = 4\times(\text{number of edges cut}).$$

So minimizing the cut is minimizing $\mathbf u^\top L\mathbf u$. Two problems: we need to exclude the trivial answer (everyone in one group), and $\pm1$ vectors make it a hard combinatorial problem. The spectral trick is to **relax**: allow any real values, require $\mathbf u \perp \mathbf 1$ (balanced) and $\|\mathbf u\| = 1$. By the same Rayleigh-quotient argument as PCA in the SVD post, the minimizer is the eigenvector for the second-smallest eigenvalue, $\lambda_2$, called the **Fiedler vector** after Miroslav Fiedler, who studied it in 1973. Then round: positive entries in one group, negative in the other.

In practice it's better to normalize by degree, so the cut is balanced by number of links rather than number of nodes (otherwise it likes to chop off one loosely-attached node). That gives the normalized Laplacian $D^{-1/2}LD^{-1/2}$, the version from Shi and Malik's 2000 paper on image segmentation, which is what I used above.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 255" role="img" aria-label="Bar chart of the second eigenvector&#x27;s entries for the 34 members, sorted. Negative entries are almost all red, positive ones almost all blue, with two exceptions near zero" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="210" x2="560" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="210" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="79.5" x2="560" y2="79.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="79.5" x2="80" y2="79.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="83.5" text-anchor="end" font-size="11" font-weight="400">0</text>
<text x="320" y="248" text-anchor="middle" font-size="12" font-weight="400">members, sorted by their entry in the eigenvector</text>
<text x="32" y="115" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 115)">eigenvector entry</text>
<rect x="81.8" y="79.5" width="10.6" height="113.5" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="95.9" y="79.5" width="10.6" height="98.5" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="110" y="79.5" width="10.6" height="98.5" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="124.1" y="79.5" width="10.6" height="87.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="138.2" y="79.5" width="10.6" height="87.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="152.4" y="79.5" width="10.6" height="48.6" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="166.5" y="79.5" width="10.6" height="42.1" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="180.6" y="79.5" width="10.6" height="39.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="194.7" y="79.5" width="10.6" height="36.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="208.8" y="79.5" width="10.6" height="36.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="222.9" y="79.5" width="10.6" height="26.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="237.1" y="79.5" width="10.6" height="25.6" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="251.2" y="79.5" width="10.6" height="21.5" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="265.3" y="79.5" width="10.6" height="11.9" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="279.4" y="79.5" width="10.6" height="10.1" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="293.5" y="77.9" width="10.6" height="1.6" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="307.6" y="66.1" width="10.6" height="13.4" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="321.8" y="59.2" width="10.6" height="20.3" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="335.9" y="57.1" width="10.6" height="22.4" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="350" y="53.2" width="10.6" height="26.3" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="364.1" y="49.8" width="10.6" height="29.7" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="378.2" y="42.3" width="10.6" height="37.2" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="392.4" y="41.2" width="10.6" height="38.4" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="406.5" y="38.2" width="10.6" height="41.3" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="420.6" y="35" width="10.6" height="44.5" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="434.7" y="34.3" width="10.6" height="45.2" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="448.8" y="34.3" width="10.6" height="45.2" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="462.9" y="34.3" width="10.6" height="45.2" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="477.1" y="34.3" width="10.6" height="45.2" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="491.2" y="34.3" width="10.6" height="45.2" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="505.3" y="31.9" width="10.6" height="47.6" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="519.4" y="29.7" width="10.6" height="49.8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="533.5" y="28.3" width="10.6" height="51.3" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="547.6" y="27.8" width="10.6" height="51.7" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<line x1="92" y1="26" x2="114" y2="26" style="stroke:var(--red);stroke-width:2.5"/>
<text x="120" y="30" text-anchor="start" font-size="11" font-weight="400">followed the instructor</text>
<line x1="92" y1="46" x2="114" y2="46" style="stroke:var(--blue);stroke-width:2.5"/>
<text x="120" y="50" text-anchor="start" font-size="11" font-weight="400">followed the president</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The second eigenvector of the normalized Laplacian, one entry per member. Its sign splits the club; the two mistakes sit close to zero, people with friends on both sides.</figcaption>
</figure>

The two members it gets wrong (numbers 3 and 9 in Zachary's numbering) sit close to zero: they had several friends on both sides. Member 9 is famous in network science for exactly this: by friendships he leaned toward the president, but he followed the instructor, and Zachary's own explanation was that he was only weeks away from his black-belt test, which had nothing to do with who his friends were.

For more than two groups, take the first $k$ eigenvectors as coordinates for each node and run $k$-means in that space. This works on any data, not just networks: connect each data point to its nearest neighbours, and spectral clustering finds clusters that ordinary $k$-means can't, like two interlocking rings. The same eigenvectors also make good **drawings** of a network (the "spectral layout"), and **Cheeger's inequality** guarantees the eigenvalue really measures how thin the best cut is:

$$\frac{\lambda_2}{2} \le h(G) \le \sqrt{2\lambda_2},$$

where $h(G)$ is the graph's conductance (normalized cut size of the best split) and $\lambda_2$ is from the normalized Laplacian.

## PageRank: a random walk's long-run behaviour

The Laplacian's cousin is the **random walk**: at each step, move from the current node to a random neighbour. For directed networks like the web, Brin and Page's 1998 idea was to rank a page by how often a random surfer visits it: follow a random link with probability $\alpha = 0.85$, jump to a random page otherwise (that's what stops the surfer getting stuck). The visit frequencies $\mathbf r$ satisfy

$$\mathbf r^\top = \alpha\,\mathbf r^\top M + \frac{1-\alpha}{n}\mathbf 1^\top,$$

where $M_{ij} = 1/(\text{out-links of } i)$ if $i$ links to $j$. So $\mathbf r$ is the leading eigenvector of the "Google matrix". On a toy web of eight pages:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="Eight web pages drawn as circles with arrows for links. Circle size and the percentage inside show each page&#x27;s PageRank. One page that many others link to has 34 percent; pages with no incoming links have about 3 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="90" y1="86.8" x2="90" y2="175.9" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="112.2" y1="75.6" x2="200.7" y2="119.8" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="108.9" y1="190.6" x2="202.5" y2="143.8" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="207" y1="114" x2="118.5" y2="69.8" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="320.4" y1="220.4" x2="251.8" y2="151.8" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="416.1" y1="148.6" x2="260.6" y2="133.1" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="419.1" y1="158.7" x2="343" y2="219.6" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="438.9" y1="161.4" x2="524.2" y2="223.5" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="531.3" y1="218.8" x2="446" y2="156.7" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="533.2" y1="218.2" x2="440.1" y2="57.4" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="414.4" y1="47" x2="258.1" y2="117.4" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="446.3" y1="46.8" x2="531" y2="60.9" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<line x1="535.3" y1="53.5" x2="450.5" y2="39.4" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.3"/>
<circle cx="90" cy="60" r="26.8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="90" y="64" text-anchor="middle" font-size="11" font-weight="600">31%</text>
<circle cx="90" cy="200" r="21.1" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="90" y="204" text-anchor="middle" font-size="11" font-weight="600">15%</text>
<circle cx="230" cy="130" r="27.8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="230" y="134" text-anchor="middle" font-size="11" font-weight="600">34%</text>
<circle cx="330" cy="230" r="13.6" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="330" y="234" text-anchor="middle" font-size="11" font-weight="600">3%</text>
<circle cx="430" cy="150" r="13.9" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="430" y="154" text-anchor="middle" font-size="11" font-weight="600">3%</text>
<circle cx="540" cy="230" r="13.6" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="540" y="234" text-anchor="middle" font-size="11" font-weight="600">3%</text>
<circle cx="430" cy="40" r="17.2" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="430" y="44" text-anchor="middle" font-size="11" font-weight="600">7%</text>
<circle cx="550" cy="60" r="15.6" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2"/>
<text x="550" y="64" text-anchor="middle" font-size="11" font-weight="600">5%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A toy web of eight pages. PageRank is the share of time a random surfer spends on each page: being linked to by important pages is what counts.</figcaption>
</figure>

The page that the others link to gets 34% of the surfer's time. The one it links to, and nothing else does, gets 31%: being linked to by an *important* page counts for a lot. Pages with no incoming links get only the 1.9% minimum from random jumps (plus a little).

Computing it is just **power iteration**: start from uniform, multiply, repeat. Each step shrinks the error by about $\alpha$, so 0.85 per step whatever the size of the web. Here the error was $4\times10^{-3}$ after 10 steps, $3\times10^{-5}$ after 20, $10^{-9}$ after 40. On the real web, with billions of pages, it's the same sparse matrix-vector product, the $\alpha$ factor making sure a few dozen iterations suffice. The damping is also what makes the problem well-conditioned, a nice echo of the condition-number theme from the optimization post.

## Graph neural networks: the Laplacian, learned

The idea carries straight into machine learning. A **graph convolutional network** (Kipf and Welling, 2017) updates each node's features by mixing in its neighbours':

$$H^{(\ell+1)} = \sigma\!\left(\tilde D^{-1/2}\tilde A\,\tilde D^{-1/2}\,H^{(\ell)}\,W^{(\ell)}\right),$$

with $\tilde A = A + I$ (each node also keeps its own features). The matrix in front is $I$ minus a normalized Laplacian: one layer is one step of smoothing, a short burst of the heat equation, followed by a learned linear map $W$. GNNs built on this idea predict molecular properties, recommend products, forecast traffic, and were a key ingredient in protein-structure prediction. Their best-known failure mode, "over-smoothing" (stack too many layers and every node looks the same), is exactly the heat equation reaching equilibrium.

## The series in one picture

This is the last post of the Math series, so a step back. Eight topics, but really a handful of ideas used over and over:

- **Change to the right basis.** Fourier modes, singular vectors, Laplacian eigenvectors: in the right coordinates, hard operations become multiplication by numbers.
- **Approximate, then control the error.** Low rank, finite elements, Runge–Kutta steps, Monte Carlo samples: each comes with an error law ($h^2$, $h^4$, $1/\sqrt N$, the dropped $\sigma_i$) that tells you what more work buys.
- **Respect structure.** Convexity, symplecticity, symmetry and sparsity turn "possible in principle" into "fast and reliable".
- **Uncertainty is a quantity.** Monte Carlo error bars and Kalman covariances are numbers you compute and check, not apologies.

None of these posts needed anything beyond second-year calculus and linear algebra. That's what I find most striking: the mathematics running weather forecasts, search engines, phone GPS, bridge design and image generators is mostly the same few ideas, used well.

## What I take from this

**$L = D - A$ is calculus on networks.** It's the discrete $-\nabla^2$; $\mathbf u^\top L\mathbf u$ sums squared differences across edges.

**Eigenvectors are graph frequencies.** Smooth to rough; heat damps rough ones first.

**The Fiedler vector finds the thin cut.** Spectral clustering relaxes a hard combinatorial problem into an eigenvector.

**Random walks rank nodes.** PageRank is a leading eigenvector, found by power iteration at rate $\alpha$ per step.

<p class="code-note"><span class="code-tag">Code</span> The karate club split, the heat spreading, the eigenvector and the toy PageRank are in <a href="https://github.com/tqdpham96/blog/blob/main/code/m08_graph_laplacian.py"><code>m08_graph_laplacian.py</code></a>. The karate club data ships with networkx.</p>

**References**

1. Zachary, W. W. (1977). An information flow model for conflict and fission in small groups. *Journal of Anthropological Research*, 33(4), 452-473.
2. Fiedler, M. (1973). Algebraic connectivity of graphs. *Czechoslovak Mathematical Journal*, 23(2), 298-305.
3. Shi, J., & Malik, J. (2000). Normalized cuts and image segmentation. *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 22(8), 888-905.
4. von Luxburg, U. (2007). A tutorial on spectral clustering. *Statistics and Computing*, 17(4), 395-416.
5. Chung, F. R. K. (1997). *Spectral Graph Theory*. American Mathematical Society.
6. Brin, S., & Page, L. (1998). The anatomy of a large-scale hypertextual web search engine. *Computer Networks and ISDN Systems*, 30, 107-117.
7. Langville, A. N., & Meyer, C. D. (2006). *Google's PageRank and Beyond*. Princeton University Press.
8. Kipf, T. N., & Welling, M. (2017). Semi-supervised classification with graph convolutional networks. *ICLR*.
9. Spielman, D. (2019). *Spectral and Algebraic Graph Theory*. (Lecture notes, Yale.)
