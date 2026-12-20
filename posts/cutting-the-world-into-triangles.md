[category]: <> (Math)
[date]: <> (2026/02/18)
[title]: <> (PDEs and the Finite Element Method (Cutting the world into triangles))
[pandoc]: <> (--mathjax)

Before a bridge is built, a phone is dropped in a test lab, or a car is crashed into a wall, it has usually been built, dropped and crashed thousands of times inside a computer. The method that does this is the **finite element method** (FEM). It's how engineers check that a turbine blade won't crack, how chip designers predict where a processor gets hot, how surgeons plan around the stresses in a bone implant, and how geophysicists model the ground shaking in an earthquake. If the [ODE post](https://tqdpham96.github.io/blog/general/2025/09/17/one-small-step-at-a-time.html) was about things changing in time, this one is about things spread out in *space*.

## The equations: PDEs

Physical fields (temperature, displacement, pressure, electric potential) obey **partial differential equations**, relating rates of change in several directions at once. The simplest and most important is the **Poisson equation**:

$$-\nabla^2 u = -\left(\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2}\right) = f \quad\text{in } \Omega, \qquad u = 0 \text{ on the boundary.}$$

Read it as: $u$ is a temperature, $f$ is heat being produced, and in steady state the heat produced at each point must flow away. Heat flows down the gradient $-\nabla u$, and $-\nabla^2 u$ measures how much more flows out of a tiny region than flows in. The same equation describes the sag of a stretched membrane under load, the electric potential around charges, the pressure in groundwater, and (with vectors) the displacement of an elastic solid. Add a time derivative and you get the heat equation; a second time derivative, the wave equation. Learn to solve Poisson and you've learned the core of all of them.

For a square or a circle you can solve it with Fourier series (Fourier invented them for exactly this). For an engine block, you can't.

## Finite differences: the obvious approach

Put a grid on the domain and replace derivatives by differences:

$$\frac{\partial^2 u}{\partial x^2} \approx \frac{u_{i+1,j} - 2u_{i,j} + u_{i-1,j}}{h^2}.$$

That works beautifully on rectangles. But real objects have curved edges, holes and thin parts, and grids handle them badly: the boundary cuts through grid cells in awkward ways, and you can't put small cells where the action is (around a crack tip, say) without making them small everywhere.

## The finite element idea

FEM, developed by structural engineers in the 1950s and 60s and then given a rigorous mathematical foundation, does two things differently.

**1. Cut the shape into simple pieces.** Triangles in 2D, tetrahedra in 3D: any shape can be approximated by triangles, and they can be large where nothing happens and tiny where things change fast. This is the "mesh".

**2. Look for an approximate solution built from simple functions.** On each node of the mesh, put a "hat" function $\phi_i$: equal to 1 at that node, 0 at every other node, linear on each triangle. Then look for

$$u_h(\mathbf{x}) = \sum_{j} U_j\,\phi_j(\mathbf{x}),$$

where the unknown $U_j$ is just the value at node $j$. In 1D it looks like this:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="A smooth curve on an interval, a row of dashed triangular hat functions on an uneven set of nodes, and a red piecewise-linear curve through the nodes that approximates the smooth one" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="221.2" x2="560" y2="221.2" style="stroke:var(--muted);stroke-width:1.5"/>
<path d="M60 221.2 L120 46.2 L210 221.2" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M120 221.2 L210 46.2 L285 221.2" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M210 221.2 L285 46.2 L335 221.2" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M285 221.2 L335 46.2 L420 221.2" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M335 221.2 L420 46.2 L490 221.2" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M420 221.2 L490 46.2 L560 221.2" style="fill:none;stroke:var(--muted);stroke-width:1" stroke-dasharray="5 4"/>
<path d="M60 221.2 L61.7 219.8 L63.3 218.3 L65 216.8 L66.7 215.3 L68.4 213.8 L70 212.3 L71.7 210.8 L73.4 209.3 L75.1 207.8 L76.7 206.3 L78.4 204.7 L80.1 203.2 L81.7 201.7 L83.4 200.2 L85.1 198.6 L86.8 197.1 L88.4 195.5 L90.1 194 L91.8 192.4 L93.4 190.9 L95.1 189.3 L96.8 187.8 L98.5 186.2 L100.1 184.6 L101.8 183.1 L103.5 181.5 L105.2 179.9 L106.8 178.4 L108.5 176.8 L110.2 175.2 L111.8 173.7 L113.5 172.1 L115.2 170.5 L116.9 169 L118.5 167.4 L120.2 165.8 L121.9 164.2 L123.5 162.7 L125.2 161.1 L126.9 159.5 L128.6 158 L130.2 156.4 L131.9 154.9 L133.6 153.3 L135.3 151.7 L136.9 150.2 L138.6 148.6 L140.3 147.1 L141.9 145.5 L143.6 144 L145.3 142.5 L147 140.9 L148.6 139.4 L150.3 137.9 L152 136.3 L153.6 134.8 L155.3 133.3 L157 131.8 L158.7 130.3 L160.3 128.8 L162 127.3 L163.7 125.8 L165.4 124.3 L167 122.8 L168.7 121.4 L170.4 119.9 L172 118.5 L173.7 117 L175.4 115.6 L177.1 114.1 L178.7 112.7 L180.4 111.3 L182.1 109.9 L183.7 108.5 L185.4 107.1 L187.1 105.7 L188.8 104.3 L190.4 102.9 L192.1 101.6 L193.8 100.2 L195.5 98.9 L197.1 97.5 L198.8 96.2 L200.5 94.9 L202.1 93.6 L203.8 92.3 L205.5 91 L207.2 89.7 L208.8 88.5 L210.5 87.2 L212.2 86 L213.8 84.8 L215.5 83.5 L217.2 82.3 L218.9 81.2 L220.5 80 L222.2 78.8 L223.9 77.7 L225.6 76.5 L227.2 75.4 L228.9 74.3 L230.6 73.2 L232.2 72.1 L233.9 71 L235.6 69.9 L237.3 68.9 L238.9 67.9 L240.6 66.8 L242.3 65.8 L243.9 64.9 L245.6 63.9 L247.3 62.9 L249 62 L250.6 61.1 L252.3 60.1 L254 59.2 L255.7 58.4 L257.3 57.5 L259 56.6 L260.7 55.8 L262.3 55 L264 54.2 L265.7 53.4 L267.4 52.7 L269 51.9 L270.7 51.2 L272.4 50.5 L274 49.8 L275.7 49.1 L277.4 48.4 L279.1 47.8 L280.7 47.2 L282.4 46.5 L284.1 46 L285.8 45.4 L287.4 44.8 L289.1 44.3 L290.8 43.8 L292.4 43.3 L294.1 42.8 L295.8 42.4 L297.5 41.9 L299.1 41.5 L300.8 41.1 L302.5 40.7 L304.1 40.4 L305.8 40 L307.5 39.7 L309.2 39.4 L310.8 39.1 L312.5 38.9 L314.2 38.6 L315.9 38.4 L317.5 38.2 L319.2 38 L320.9 37.9 L322.5 37.7 L324.2 37.6 L325.9 37.5 L327.6 37.4 L329.2 37.4 L330.9 37.3 L332.6 37.3 L334.2 37.3 L335.9 37.4 L337.6 37.4 L339.3 37.5 L340.9 37.6 L342.6 37.7 L344.3 37.8 L346 38 L347.6 38.2 L349.3 38.4 L351 38.6 L352.6 38.8 L354.3 39.1 L356 39.4 L357.7 39.7 L359.3 40 L361 40.4 L362.7 40.8 L364.3 41.2 L366 41.6 L367.7 42 L369.4 42.5 L371 43 L372.7 43.5 L374.4 44 L376.1 44.5 L377.7 45.1 L379.4 45.7 L381.1 46.3 L382.7 47 L384.4 47.6 L386.1 48.3 L387.8 49 L389.4 49.7 L391.1 50.5 L392.8 51.2 L394.4 52 L396.1 52.8 L397.8 53.7 L399.5 54.5 L401.1 55.4 L402.8 56.3 L404.5 57.2 L406.2 58.2 L407.8 59.1 L409.5 60.1 L411.2 61.1 L412.8 62.1 L414.5 63.2 L416.2 64.3 L417.9 65.4 L419.5 66.5 L421.2 67.6 L422.9 68.7 L424.5 69.9 L426.2 71.1 L427.9 72.3 L429.6 73.6 L431.2 74.8 L432.9 76.1 L434.6 77.4 L436.3 78.7 L437.9 80 L439.6 81.4 L441.3 82.8 L442.9 84.2 L444.6 85.6 L446.3 87 L448 88.4 L449.6 89.9 L451.3 91.4 L453 92.9 L454.6 94.4 L456.3 96 L458 97.6 L459.7 99.1 L461.3 100.7 L463 102.4 L464.7 104 L466.4 105.7 L468 107.3 L469.7 109 L471.4 110.7 L473 112.5 L474.7 114.2 L476.4 116 L478.1 117.7 L479.7 119.5 L481.4 121.3 L483.1 123.2 L484.7 125 L486.4 126.9 L488.1 128.7 L489.8 130.6 L491.4 132.5 L493.1 134.4 L494.8 136.4 L496.5 138.3 L498.1 140.3 L499.8 142.3 L501.5 144.3 L503.1 146.3 L504.8 148.3 L506.5 150.3 L508.2 152.4 L509.8 154.4 L511.5 156.5 L513.2 158.6 L514.8 160.7 L516.5 162.8 L518.2 164.9 L519.9 167 L521.5 169.2 L523.2 171.3 L524.9 173.5 L526.6 175.7 L528.2 177.9 L529.9 180.1 L531.6 182.3 L533.2 184.5 L534.9 186.8 L536.6 189 L538.3 191.2 L539.9 193.5 L541.6 195.8 L543.3 198.1 L544.9 200.3 L546.6 202.6 L548.3 204.9 L550 207.2 L551.6 209.6 L553.3 211.9 L555 214.2 L556.7 216.6 L558.3 218.9 L560 221.2" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M60 221.2 L120 166 L210 87.6 L285 45.6 L335 37.3 L420 66.8 L490 130.9 L560 221.2" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<circle cx="60" cy="221.2" r="4" style="fill:var(--red)"/>
<circle cx="120" cy="166" r="4" style="fill:var(--red)"/>
<circle cx="210" cy="87.6" r="4" style="fill:var(--red)"/>
<circle cx="285" cy="45.6" r="4" style="fill:var(--red)"/>
<circle cx="335" cy="37.3" r="4" style="fill:var(--red)"/>
<circle cx="420" cy="66.8" r="4" style="fill:var(--red)"/>
<circle cx="490" cy="130.9" r="4" style="fill:var(--red)"/>
<circle cx="560" cy="221.2" r="4" style="fill:var(--red)"/>
<line x1="60" y1="217.2" x2="60" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="120" y1="217.2" x2="120" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="210" y1="217.2" x2="210" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="285" y1="217.2" x2="285" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="335" y1="217.2" x2="335" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="420" y1="217.2" x2="420" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="490" y1="217.2" x2="490" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="560" y1="217.2" x2="560" y2="225.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="27" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">one hat function: 1 at its node, 0 at all others</text>
<line x1="110" y1="32.2" x2="119" y2="44.5" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="135" y="49.8" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">true solution</text>
<text x="390" y="27" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">FEM: a sum of scaled hats</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">In one dimension: split the interval into elements (they needn't be equal), put a hat function on each node, and look for the solution as a weighted sum of hats. The weights are the values at the nodes.</figcaption>
</figure>

The question is how to choose the $U_j$. You can't make the PDE hold exactly, because $u_h$ is piecewise linear and its second derivatives are zero inside each triangle (and infinite at the edges). The trick is to ask for less.

## The weak form

Multiply the equation by any smooth "test function" $v$ that vanishes on the boundary, and integrate over the domain:

$$-\int_\Omega v\,\nabla^2 u \,d\mathbf{x} = \int_\Omega f\,v\,d\mathbf{x}.$$

Now integrate by parts (in several dimensions that's the divergence theorem). The boundary term vanishes because $v = 0$ there, and we get

$$\boxed{\int_\Omega \nabla u\cdot\nabla v\,d\mathbf{x} = \int_\Omega f\,v\,d\mathbf{x}\quad \text{for all test functions } v.}$$

This is the **weak form**. Two things happened. First, it only involves *first* derivatives, so piecewise-linear functions are now allowed. Second, it has a physical meaning: it's the condition that $u$ minimizes the energy

$$E(u) = \frac12\int_\Omega |\nabla u|^2\,d\mathbf{x} - \int_\Omega f\,u\,d\mathbf{x}.$$

Nature minimizes energy; the PDE is just the condition for the minimum (the Euler–Lagrange equation). FEM finds the *lowest-energy function among the piecewise-linear ones*. This is why engineers trusted it before mathematicians proved anything: it's the principle of minimum potential energy from mechanics.

## Galerkin: from infinitely many conditions to a matrix

Requiring the weak form for every $v$ is infinitely many conditions. **Galerkin's method** requires it only for the hat functions themselves, $v = \phi_i$. Plugging in $u_h = \sum_j U_j\phi_j$:

$$\sum_j \underbrace{\left(\int_\Omega \nabla\phi_i\cdot\nabla\phi_j\,d\mathbf{x}\right)}_{K_{ij}} U_j = \underbrace{\int_\Omega f\,\phi_i\,d\mathbf{x}}_{b_i}, \qquad\text{i.e.}\quad K\mathbf{U} = \mathbf{b}.$$

$K$ is the **stiffness matrix** (the name comes from structural mechanics, where it really is stiffness) and $\mathbf b$ the **load vector**. Three properties make this practical:

- **Sparse.** $\phi_i$ and $\phi_j$ only overlap if nodes $i$ and $j$ share a triangle, so each row has about 7 nonzeros, however many nodes there are. A million-node mesh gives a million-by-million matrix with only 7 million nonzeros.
- **Symmetric and positive definite.** It comes from an energy, so it has a unique solution and can be solved with fast methods (conjugate gradients, multigrid) in roughly linear time.
- **Assembled triangle by triangle.** On each triangle the hats are linear, so their gradients are constant, and each triangle contributes a little 3×3 block, $\text{area}\times G^\top G$, where $G$ holds the three gradients. You loop over triangles and add the blocks into $K$. My whole solver is about 50 lines.

Here it is on an L-shaped room, with heat produced evenly everywhere and the walls held cold:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 580 310" role="img" aria-label="An L-shaped domain cut into a regular mesh of small right triangles, each coloured by the computed temperature: dark purple near the walls, yellow in the middle of the wide arms" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<path d="M20.0 295.0 L37.5 295.0 L37.5 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 295.0 L37.5 277.5 L20.0 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 295.0 L55.0 295.0 L55.0 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 295.0 L55.0 277.5 L37.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 295.0 L72.5 295.0 L72.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 295.0 L72.5 277.5 L55.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 295.0 L90.0 295.0 L90.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 295.0 L90.0 277.5 L72.5 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 295.0 L107.5 295.0 L107.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 295.0 L107.5 277.5 L90.0 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 295.0 L125.0 295.0 L125.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 295.0 L125.0 277.5 L107.5 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 295.0 L142.5 295.0 L142.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 295.0 L142.5 277.5 L125.0 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 295.0 L160.0 295.0 L160.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 295.0 L160.0 277.5 L142.5 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 295.0 L177.5 295.0 L177.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 295.0 L177.5 277.5 L160.0 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 295.0 L195.0 295.0 L195.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 295.0 L195.0 277.5 L177.5 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 295.0 L212.5 295.0 L212.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 295.0 L212.5 277.5 L195.0 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 295.0 L230.0 295.0 L230.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 295.0 L230.0 277.5 L212.5 277.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 295.0 L247.5 295.0 L247.5 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 295.0 L247.5 277.5 L230.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 295.0 L265.0 295.0 L265.0 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 295.0 L265.0 277.5 L247.5 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 295.0 L282.5 295.0 L282.5 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 295.0 L282.5 277.5 L265.0 277.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 295.0 L300.0 295.0 L300.0 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 295.0 L300.0 277.5 L282.5 277.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 277.5 L37.5 277.5 L37.5 260.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 277.5 L37.5 260.0 L20.0 260.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 277.5 L55.0 277.5 L55.0 260.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 277.5 L55.0 260.0 L37.5 260.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 277.5 L72.5 277.5 L72.5 260.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 277.5 L72.5 260.0 L55.0 260.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 277.5 L90.0 277.5 L90.0 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 277.5 L90.0 260.0 L72.5 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 277.5 L107.5 277.5 L107.5 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 277.5 L107.5 260.0 L90.0 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 277.5 L125.0 277.5 L125.0 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 277.5 L125.0 260.0 L107.5 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 277.5 L142.5 277.5 L142.5 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 277.5 L142.5 260.0 L125.0 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 277.5 L160.0 277.5 L160.0 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 277.5 L160.0 260.0 L142.5 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 277.5 L177.5 277.5 L177.5 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 277.5 L177.5 260.0 L160.0 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 277.5 L195.0 277.5 L195.0 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 277.5 L195.0 260.0 L177.5 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 277.5 L212.5 277.5 L212.5 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 277.5 L212.5 260.0 L195.0 260.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 277.5 L230.0 277.5 L230.0 260.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 277.5 L230.0 260.0 L212.5 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 277.5 L247.5 277.5 L247.5 260.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 277.5 L247.5 260.0 L230.0 260.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 277.5 L265.0 277.5 L265.0 260.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 277.5 L265.0 260.0 L247.5 260.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 277.5 L282.5 277.5 L282.5 260.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 277.5 L282.5 260.0 L265.0 260.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 277.5 L300.0 277.5 L300.0 260.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 277.5 L300.0 260.0 L282.5 260.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 260.0 L37.5 260.0 L37.5 242.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 260.0 L37.5 242.5 L20.0 242.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 260.0 L55.0 260.0 L55.0 242.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 260.0 L55.0 242.5 L37.5 242.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 260.0 L72.5 260.0 L72.5 242.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 260.0 L72.5 242.5 L55.0 242.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 260.0 L90.0 260.0 L90.0 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 260.0 L90.0 242.5 L72.5 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 260.0 L107.5 260.0 L107.5 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 260.0 L107.5 242.5 L90.0 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 260.0 L125.0 260.0 L125.0 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 260.0 L125.0 242.5 L107.5 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 260.0 L142.5 260.0 L142.5 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 260.0 L142.5 242.5 L125.0 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 260.0 L160.0 260.0 L160.0 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 260.0 L160.0 242.5 L142.5 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 260.0 L177.5 260.0 L177.5 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 260.0 L177.5 242.5 L160.0 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 260.0 L195.0 260.0 L195.0 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 260.0 L195.0 242.5 L177.5 242.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 260.0 L212.5 260.0 L212.5 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 260.0 L212.5 242.5 L195.0 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 260.0 L230.0 260.0 L230.0 242.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 260.0 L230.0 242.5 L212.5 242.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 260.0 L247.5 260.0 L247.5 242.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 260.0 L247.5 242.5 L230.0 242.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 260.0 L265.0 260.0 L265.0 242.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 260.0 L265.0 242.5 L247.5 242.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 260.0 L282.5 260.0 L282.5 242.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 260.0 L282.5 242.5 L265.0 242.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 260.0 L300.0 260.0 L300.0 242.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 260.0 L300.0 242.5 L282.5 242.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 242.5 L37.5 242.5 L37.5 225.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 242.5 L37.5 225.0 L20.0 225.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 242.5 L55.0 242.5 L55.0 225.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 242.5 L55.0 225.0 L37.5 225.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 242.5 L72.5 242.5 L72.5 225.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 242.5 L72.5 225.0 L55.0 225.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 242.5 L90.0 242.5 L90.0 225.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 242.5 L90.0 225.0 L72.5 225.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 242.5 L107.5 242.5 L107.5 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 242.5 L107.5 225.0 L90.0 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 242.5 L125.0 242.5 L125.0 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 242.5 L125.0 225.0 L107.5 225.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 242.5 L142.5 242.5 L142.5 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 242.5 L142.5 225.0 L125.0 225.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 242.5 L160.0 242.5 L160.0 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 242.5 L160.0 225.0 L142.5 225.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 242.5 L177.5 242.5 L177.5 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 242.5 L177.5 225.0 L160.0 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 242.5 L195.0 242.5 L195.0 225.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 242.5 L195.0 225.0 L177.5 225.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 242.5 L212.5 242.5 L212.5 225.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 242.5 L212.5 225.0 L195.0 225.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 242.5 L230.0 242.5 L230.0 225.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 242.5 L230.0 225.0 L212.5 225.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 242.5 L247.5 242.5 L247.5 225.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 242.5 L247.5 225.0 L230.0 225.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 242.5 L265.0 242.5 L265.0 225.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 242.5 L265.0 225.0 L247.5 225.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 242.5 L282.5 242.5 L282.5 225.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 242.5 L282.5 225.0 L265.0 225.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 242.5 L300.0 242.5 L300.0 225.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 242.5 L300.0 225.0 L282.5 225.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 225.0 L37.5 225.0 L37.5 207.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 225.0 L37.5 207.5 L20.0 207.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 225.0 L55.0 225.0 L55.0 207.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 225.0 L55.0 207.5 L37.5 207.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 225.0 L72.5 225.0 L72.5 207.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 225.0 L72.5 207.5 L55.0 207.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 225.0 L90.0 225.0 L90.0 207.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 225.0 L90.0 207.5 L72.5 207.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 225.0 L107.5 225.0 L107.5 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 225.0 L107.5 207.5 L90.0 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 225.0 L125.0 225.0 L125.0 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 225.0 L125.0 207.5 L107.5 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 225.0 L142.5 225.0 L142.5 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 225.0 L142.5 207.5 L125.0 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 225.0 L160.0 225.0 L160.0 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 225.0 L160.0 207.5 L142.5 207.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 225.0 L177.5 225.0 L177.5 207.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 225.0 L177.5 207.5 L160.0 207.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 225.0 L195.0 225.0 L195.0 207.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 225.0 L195.0 207.5 L177.5 207.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 225.0 L212.5 225.0 L212.5 207.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 225.0 L212.5 207.5 L195.0 207.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 225.0 L230.0 225.0 L230.0 207.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 225.0 L230.0 207.5 L212.5 207.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 225.0 L247.5 225.0 L247.5 207.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 225.0 L247.5 207.5 L230.0 207.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 225.0 L265.0 225.0 L265.0 207.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 225.0 L265.0 207.5 L247.5 207.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 225.0 L282.5 225.0 L282.5 207.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 225.0 L282.5 207.5 L265.0 207.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 225.0 L300.0 225.0 L300.0 207.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 225.0 L300.0 207.5 L282.5 207.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 207.5 L37.5 207.5 L37.5 190.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 207.5 L37.5 190.0 L20.0 190.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 207.5 L55.0 207.5 L55.0 190.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 207.5 L55.0 190.0 L37.5 190.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 207.5 L72.5 207.5 L72.5 190.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 207.5 L72.5 190.0 L55.0 190.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 207.5 L90.0 207.5 L90.0 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 207.5 L90.0 190.0 L72.5 190.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 207.5 L107.5 207.5 L107.5 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 207.5 L107.5 190.0 L90.0 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 207.5 L125.0 207.5 L125.0 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 207.5 L125.0 190.0 L107.5 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 207.5 L142.5 207.5 L142.5 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 207.5 L142.5 190.0 L125.0 190.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 207.5 L160.0 207.5 L160.0 190.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 207.5 L160.0 190.0 L142.5 190.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 207.5 L177.5 207.5 L177.5 190.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 207.5 L177.5 190.0 L160.0 190.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 207.5 L195.0 207.5 L195.0 190.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 207.5 L195.0 190.0 L177.5 190.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 207.5 L212.5 207.5 L212.5 190.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 207.5 L212.5 190.0 L195.0 190.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 207.5 L230.0 207.5 L230.0 190.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 207.5 L230.0 190.0 L212.5 190.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 207.5 L247.5 207.5 L247.5 190.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 207.5 L247.5 190.0 L230.0 190.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 207.5 L265.0 207.5 L265.0 190.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 207.5 L265.0 190.0 L247.5 190.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 207.5 L282.5 207.5 L282.5 190.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 207.5 L282.5 190.0 L265.0 190.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 207.5 L300.0 207.5 L300.0 190.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 207.5 L300.0 190.0 L282.5 190.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 190.0 L37.5 190.0 L37.5 172.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 190.0 L37.5 172.5 L20.0 172.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 190.0 L55.0 190.0 L55.0 172.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 190.0 L55.0 172.5 L37.5 172.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 190.0 L72.5 190.0 L72.5 172.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 190.0 L72.5 172.5 L55.0 172.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 190.0 L90.0 190.0 L90.0 172.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 190.0 L90.0 172.5 L72.5 172.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 190.0 L107.5 190.0 L107.5 172.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 190.0 L107.5 172.5 L90.0 172.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 190.0 L125.0 190.0 L125.0 172.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 190.0 L125.0 172.5 L107.5 172.5 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 190.0 L142.5 190.0 L142.5 172.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 190.0 L142.5 172.5 L125.0 172.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 190.0 L160.0 190.0 L160.0 172.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 190.0 L160.0 172.5 L142.5 172.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 190.0 L177.5 190.0 L177.5 172.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 190.0 L177.5 172.5 L160.0 172.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 190.0 L195.0 190.0 L195.0 172.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 190.0 L195.0 172.5 L177.5 172.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 190.0 L212.5 190.0 L212.5 172.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 190.0 L212.5 172.5 L195.0 172.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 190.0 L230.0 190.0 L230.0 172.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 190.0 L230.0 172.5 L212.5 172.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 190.0 L247.5 190.0 L247.5 172.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 190.0 L247.5 172.5 L230.0 172.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 190.0 L265.0 190.0 L265.0 172.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 190.0 L265.0 172.5 L247.5 172.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 190.0 L282.5 190.0 L282.5 172.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 190.0 L282.5 172.5 L265.0 172.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 190.0 L300.0 190.0 L300.0 172.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 190.0 L300.0 172.5 L282.5 172.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 172.5 L37.5 172.5 L37.5 155.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 172.5 L37.5 155.0 L20.0 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 172.5 L55.0 172.5 L55.0 155.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 172.5 L55.0 155.0 L37.5 155.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 172.5 L72.5 172.5 L72.5 155.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 172.5 L72.5 155.0 L55.0 155.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 172.5 L90.0 172.5 L90.0 155.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 172.5 L90.0 155.0 L72.5 155.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 172.5 L107.5 172.5 L107.5 155.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 172.5 L107.5 155.0 L90.0 155.0 Z" style="fill:#fde725;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 172.5 L125.0 172.5 L125.0 155.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 172.5 L125.0 155.0 L107.5 155.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 172.5 L142.5 172.5 L142.5 155.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 172.5 L142.5 155.0 L125.0 155.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 172.5 L160.0 172.5 L160.0 155.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 172.5 L160.0 155.0 L142.5 155.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 172.5 L177.5 172.5 L177.5 155.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M160.0 172.5 L177.5 155.0 L160.0 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 172.5 L195.0 172.5 L195.0 155.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M177.5 172.5 L195.0 155.0 L177.5 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 172.5 L212.5 172.5 L212.5 155.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M195.0 172.5 L212.5 155.0 L195.0 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 172.5 L230.0 172.5 L230.0 155.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M212.5 172.5 L230.0 155.0 L212.5 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 172.5 L247.5 172.5 L247.5 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M230.0 172.5 L247.5 155.0 L230.0 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 172.5 L265.0 172.5 L265.0 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M247.5 172.5 L265.0 155.0 L247.5 155.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 172.5 L282.5 172.5 L282.5 155.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M265.0 172.5 L282.5 155.0 L265.0 155.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 172.5 L300.0 172.5 L300.0 155.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M282.5 172.5 L300.0 155.0 L282.5 155.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 155.0 L37.5 155.0 L37.5 137.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 155.0 L37.5 137.5 L20.0 137.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 155.0 L55.0 155.0 L55.0 137.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 155.0 L55.0 137.5 L37.5 137.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 155.0 L72.5 155.0 L72.5 137.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 155.0 L72.5 137.5 L55.0 137.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 155.0 L90.0 155.0 L90.0 137.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 155.0 L90.0 137.5 L72.5 137.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 155.0 L107.5 155.0 L107.5 137.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 155.0 L107.5 137.5 L90.0 137.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 155.0 L125.0 155.0 L125.0 137.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 155.0 L125.0 137.5 L107.5 137.5 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 155.0 L142.5 155.0 L142.5 137.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 155.0 L142.5 137.5 L125.0 137.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 155.0 L160.0 155.0 L160.0 137.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 155.0 L160.0 137.5 L142.5 137.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 137.5 L37.5 137.5 L37.5 120.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 137.5 L37.5 120.0 L20.0 120.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 137.5 L55.0 137.5 L55.0 120.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 137.5 L55.0 120.0 L37.5 120.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 137.5 L72.5 137.5 L72.5 120.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 137.5 L72.5 120.0 L55.0 120.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 137.5 L90.0 137.5 L90.0 120.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 137.5 L90.0 120.0 L72.5 120.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 137.5 L107.5 137.5 L107.5 120.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 137.5 L107.5 120.0 L90.0 120.0 Z" style="fill:#b5de2b;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 137.5 L125.0 137.5 L125.0 120.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 137.5 L125.0 120.0 L107.5 120.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 137.5 L142.5 137.5 L142.5 120.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 137.5 L142.5 120.0 L125.0 120.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 137.5 L160.0 137.5 L160.0 120.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 137.5 L160.0 120.0 L142.5 120.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 120.0 L37.5 120.0 L37.5 102.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 120.0 L37.5 102.5 L20.0 102.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 120.0 L55.0 120.0 L55.0 102.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 120.0 L55.0 102.5 L37.5 102.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 120.0 L72.5 120.0 L72.5 102.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 120.0 L72.5 102.5 L55.0 102.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 120.0 L90.0 120.0 L90.0 102.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 120.0 L90.0 102.5 L72.5 102.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 120.0 L107.5 120.0 L107.5 102.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 120.0 L107.5 102.5 L90.0 102.5 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 120.0 L125.0 120.0 L125.0 102.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 120.0 L125.0 102.5 L107.5 102.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 120.0 L142.5 120.0 L142.5 102.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 120.0 L142.5 102.5 L125.0 102.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 120.0 L160.0 120.0 L160.0 102.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 120.0 L160.0 102.5 L142.5 102.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 102.5 L37.5 102.5 L37.5 85.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 102.5 L37.5 85.0 L20.0 85.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 102.5 L55.0 102.5 L55.0 85.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 102.5 L55.0 85.0 L37.5 85.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 102.5 L72.5 102.5 L72.5 85.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 102.5 L72.5 85.0 L55.0 85.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 102.5 L90.0 102.5 L90.0 85.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 102.5 L90.0 85.0 L72.5 85.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 102.5 L107.5 102.5 L107.5 85.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 102.5 L107.5 85.0 L90.0 85.0 Z" style="fill:#6ece58;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 102.5 L125.0 102.5 L125.0 85.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 102.5 L125.0 85.0 L107.5 85.0 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 102.5 L142.5 102.5 L142.5 85.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 102.5 L142.5 85.0 L125.0 85.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 102.5 L160.0 102.5 L160.0 85.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 102.5 L160.0 85.0 L142.5 85.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 85.0 L37.5 85.0 L37.5 67.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 85.0 L37.5 67.5 L20.0 67.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 85.0 L55.0 85.0 L55.0 67.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 85.0 L55.0 67.5 L37.5 67.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 85.0 L72.5 85.0 L72.5 67.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 85.0 L72.5 67.5 L55.0 67.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 85.0 L90.0 85.0 L90.0 67.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 85.0 L90.0 67.5 L72.5 67.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 85.0 L107.5 85.0 L107.5 67.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 85.0 L107.5 67.5 L90.0 67.5 Z" style="fill:#35b779;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 85.0 L125.0 85.0 L125.0 67.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 85.0 L125.0 67.5 L107.5 67.5 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 85.0 L142.5 85.0 L142.5 67.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 85.0 L142.5 67.5 L125.0 67.5 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 85.0 L160.0 85.0 L160.0 67.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 85.0 L160.0 67.5 L142.5 67.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 67.5 L37.5 67.5 L37.5 50.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 67.5 L37.5 50.0 L20.0 50.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 67.5 L55.0 67.5 L55.0 50.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 67.5 L55.0 50.0 L37.5 50.0 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 67.5 L72.5 67.5 L72.5 50.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 67.5 L72.5 50.0 L55.0 50.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 67.5 L90.0 67.5 L90.0 50.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 67.5 L90.0 50.0 L72.5 50.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 67.5 L107.5 67.5 L107.5 50.0 Z" style="fill:#1f9e89;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 67.5 L107.5 50.0 L90.0 50.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 67.5 L125.0 67.5 L125.0 50.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 67.5 L125.0 50.0 L107.5 50.0 Z" style="fill:#26828e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 67.5 L142.5 67.5 L142.5 50.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 67.5 L142.5 50.0 L125.0 50.0 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 67.5 L160.0 67.5 L160.0 50.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 67.5 L160.0 50.0 L142.5 50.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 50.0 L37.5 50.0 L37.5 32.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 50.0 L37.5 32.5 L20.0 32.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 50.0 L55.0 50.0 L55.0 32.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 50.0 L55.0 32.5 L37.5 32.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 50.0 L72.5 50.0 L72.5 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 50.0 L72.5 32.5 L55.0 32.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 50.0 L90.0 50.0 L90.0 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 50.0 L90.0 32.5 L72.5 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 50.0 L107.5 50.0 L107.5 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 50.0 L107.5 32.5 L90.0 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 50.0 L125.0 50.0 L125.0 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 50.0 L125.0 32.5 L107.5 32.5 Z" style="fill:#31688e;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 50.0 L142.5 50.0 L142.5 32.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 50.0 L142.5 32.5 L125.0 32.5 Z" style="fill:#3e4989;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 50.0 L160.0 50.0 L160.0 32.5 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 50.0 L160.0 32.5 L142.5 32.5 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 32.5 L37.5 32.5 L37.5 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M20.0 32.5 L37.5 15.0 L20.0 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 32.5 L55.0 32.5 L55.0 15.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M37.5 32.5 L55.0 15.0 L37.5 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 32.5 L72.5 32.5 L72.5 15.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M55.0 32.5 L72.5 15.0 L55.0 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 32.5 L90.0 32.5 L90.0 15.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M72.5 32.5 L90.0 15.0 L72.5 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 32.5 L107.5 32.5 L107.5 15.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M90.0 32.5 L107.5 15.0 L90.0 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 32.5 L125.0 32.5 L125.0 15.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M107.5 32.5 L125.0 15.0 L107.5 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 32.5 L142.5 32.5 L142.5 15.0 Z" style="fill:#482878;stroke:#ffffff;stroke-width:0.4"/>
<path d="M125.0 32.5 L142.5 15.0 L125.0 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 32.5 L160.0 32.5 L160.0 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<path d="M142.5 32.5 L160.0 15.0 L142.5 15.0 Z" style="fill:#440154;stroke:#ffffff;stroke-width:0.4"/>
<rect x="330" y="40" width="22" height="14" style="fill:#440154"/>
<rect x="352" y="40" width="22" height="14" style="fill:#482878"/>
<rect x="374" y="40" width="22" height="14" style="fill:#3e4989"/>
<rect x="396" y="40" width="22" height="14" style="fill:#31688e"/>
<rect x="418" y="40" width="22" height="14" style="fill:#26828e"/>
<rect x="440" y="40" width="22" height="14" style="fill:#1f9e89"/>
<rect x="462" y="40" width="22" height="14" style="fill:#35b779"/>
<rect x="484" y="40" width="22" height="14" style="fill:#6ece58"/>
<rect x="506" y="40" width="22" height="14" style="fill:#b5de2b"/>
<rect x="528" y="40" width="22" height="14" style="fill:#fde725"/>
<text x="330" y="70" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">0</text>
<text x="550" y="70" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">0.036</text>
<text x="440" y="30" text-anchor="middle" font-size="12" font-weight="600">temperature u</text>
<text x="330" y="110" text-anchor="start" font-size="12" font-weight="600">heat produced evenly inside</text>
<text x="330" y="130" text-anchor="start" font-size="12" font-weight="400" style="fill:var(--muted)">walls held at temperature 0</text>
<text x="330" y="150" text-anchor="start" font-size="12" font-weight="400" style="fill:var(--muted)">384 triangles, 225 nodes</text>
<text x="330" y="170" text-anchor="start" font-size="12" font-weight="400" style="fill:var(--muted)">solved in milliseconds</text>
<text x="330" y="215" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">the inside corner is where</text>
<text x="330" y="231" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">the gradient blows up</text>
<line x1="325" y1="225" x2="166" y2="159" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The Poisson equation on an L-shaped room: heat is produced evenly and the walls are kept cold. Each triangle is coloured by the computed temperature.</figcaption>
</figure>

## How accurate is it?

Galerkin has a lovely optimality property (**Céa's lemma**): the FEM solution is the *best* possible approximation from the piecewise-linear functions, measured in the energy norm (up to a constant). So the error is governed by how well piecewise-linear functions can approximate the true solution, and for a smooth solution and triangles of size $h$, that gives

$$\|\nabla(u - u_h)\| = O(h), \qquad \|u - u_h\| = O(h^2).$$

I checked on the unit square with $f$ chosen so the exact answer is $u = \sin(\pi x)\sin(\pi y)$:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="Log-log plot of finite element error against mesh size on the unit square. The gradient error falls with slope one, the error in the solution itself with slope two" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="112.2" y1="230" x2="112.2" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="112.2" y="249" text-anchor="middle" font-size="11" font-weight="400">1/64</text>
<line x1="215.4" y1="230" x2="215.4" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="215.4" y="249" text-anchor="middle" font-size="11" font-weight="400">1/32</text>
<line x1="318.6" y1="230" x2="318.6" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="318.6" y="249" text-anchor="middle" font-size="11" font-weight="400">1/16</text>
<line x1="421.8" y1="230" x2="421.8" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="421.8" y="249" text-anchor="middle" font-size="11" font-weight="400">1/8</text>
<line x1="525" y1="230" x2="525" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="525" y="249" text-anchor="middle" font-size="11" font-weight="400">1/4</text>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="230" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="234" text-anchor="end" font-size="11" font-weight="400">1e-4</text>
<line x1="80" y1="181.2" x2="560" y2="181.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="181.2" x2="80" y2="181.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="185.2" text-anchor="end" font-size="11" font-weight="400">1e-3</text>
<line x1="80" y1="132.3" x2="560" y2="132.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="132.3" x2="80" y2="132.3" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="136.3" text-anchor="end" font-size="11" font-weight="400">1e-2</text>
<line x1="80" y1="83.5" x2="560" y2="83.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="83.5" x2="80" y2="83.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="87.5" text-anchor="end" font-size="11" font-weight="400">1e-1</text>
<line x1="80" y1="34.7" x2="560" y2="34.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="34.7" x2="80" y2="34.7" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="38.7" text-anchor="end" font-size="11" font-weight="400">1e0</text>
<text x="320" y="268" text-anchor="middle" font-size="12" font-weight="400">mesh size h (log scale)</text>
<text x="32" y="125" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 125)">error (log scale)</text>
<path d="M525 38.4 L421.8 52.5 L318.6 67 L215.4 81.7 L112.2 96.4" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<circle cx="525" cy="38.4" r="4" style="fill:var(--red)"/>
<circle cx="421.8" cy="52.5" r="4" style="fill:var(--red)"/>
<circle cx="318.6" cy="67" r="4" style="fill:var(--red)"/>
<circle cx="215.4" cy="81.7" r="4" style="fill:var(--red)"/>
<circle cx="112.2" cy="96.4" r="4" style="fill:var(--red)"/>
<path d="M525 89 L421.8 117.1 L318.6 146.2 L215.4 175.5 L112.2 204.9" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="525" cy="89" r="4" style="fill:var(--blue)"/>
<circle cx="421.8" cy="117.1" r="4" style="fill:var(--blue)"/>
<circle cx="318.6" cy="146.2" r="4" style="fill:var(--blue)"/>
<circle cx="215.4" cy="175.5" r="4" style="fill:var(--blue)"/>
<circle cx="112.2" cy="204.9" r="4" style="fill:var(--blue)"/>
<text x="93.7" y="54.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">error in the gradient: order h</text>
<text x="320" y="173.8" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">error in u itself: order h squared</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">On a square with a known exact answer: halve the triangles' size and the error in the temperature drops 4 times, the error in its gradient 2 times, exactly as the theory says.</figcaption>
</figure>

The measured orders are 0.99 for the gradient and 1.99 for the solution. Quadratic elements (hats replaced by little parabolas) add one more order to each.

The L-shaped room hides a subtlety. At the inside corner, the true solution's gradient is infinite (it behaves like $r^{2/3}$, where $r$ is the distance to the corner), so uniform refinement converges more slowly there. This is where FEM's flexibility pays: **adaptive refinement** estimates the error in each triangle from the computed solution and splits only the worst ones, piling tiny triangles into the corner and leaving the rest coarse. Real crack-tip and stress-concentration analyses work this way.

## Where it goes from here

The same recipe (weak form, mesh, basis functions, sparse solve) extends far:

- **Elasticity**: $u$ becomes a displacement vector, and the stiffness matrix is literally stiffness. This is the bread and butter of mechanical, civil and aerospace engineering.
- **Time-dependent problems**: FEM in space plus an ODE solver from the last-but-one post in time (implicit, because fine meshes are stiff).
- **Fluids**: Navier–Stokes needs extra care (pressure and velocity must be balanced, and convection needs stabilisation), but the framework is the same.
- **Electromagnetics**: antenna design and MRI coil design use special "edge" elements.

And the newest bridge: physics-informed neural networks and neural operators try to learn PDE solutions, and some of the most successful versions are trained on the weak form or on FEM outputs. Classical FEM is still the reference they're measured against.

## What I take from this

**Triangles fit anything.** Meshes handle real geometry and put resolution where it's needed.

**The weak form is the key move.** Integrating by parts lowers the derivative count and reveals an energy being minimized.

**Galerkin gives a sparse, symmetric system.** $K\mathbf U = \mathbf b$, assembled one triangle at a time, solvable in about linear time.

**Errors are predictable.** $O(h)$ in the gradient and $O(h^2)$ in the value for linear elements, and adaptivity fixes corners and cracks.

Next: so far everything has been deterministic. What if the state of the system is uncertain and all you have are noisy measurements? The Kalman filter.

<p class="code-note"><span class="code-tag">Code</span> The mesh, the assembly, the solver, the convergence check and the L-shaped room are in <a href="https://github.com/tqdpham96/blog/blob/main/code/m06_fem.py"><code>m06_fem.py</code></a>, using only NumPy and SciPy's sparse solver.</p>

**References**

1. Courant, R. (1943). Variational methods for the solution of problems of equilibrium and vibrations. *Bulletin of the AMS*, 49(1), 1-23.
2. Turner, M. J., Clough, R. W., Martin, H. C., & Topp, L. J. (1956). Stiffness and deflection analysis of complex structures. *Journal of the Aeronautical Sciences*, 23(9), 805-823.
3. Strang, G., & Fix, G. (1973). *An Analysis of the Finite Element Method*. Prentice-Hall.
4. Brenner, S. C., & Scott, L. R. (2008). *The Mathematical Theory of Finite Element Methods* (3rd ed.). Springer.
5. Larson, M. G., & Bengzon, F. (2013). *The Finite Element Method: Theory, Implementation, and Applications*. Springer. (Very readable, with code.)
6. Alberty, J., Carstensen, C., & Funken, S. A. (1999). Remarks around 50 lines of Matlab: short finite element implementation. *Numerical Algorithms*, 20, 117-137.
7. Babuška, I., & Rheinboldt, W. C. (1978). Error estimates for adaptive finite element computations. *SIAM Journal on Numerical Analysis*, 15(4), 736-754.
8. Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural networks. *Journal of Computational Physics*, 378, 686-707.
