# What can a residue-uniform probe learn from a moving tag?

**A probe prepared uniformly can distinguish the area and commuting models in this calibrated scattering test. It cannot identify the absolute residue of a single tag, even with unlimited adaptive trials.** The difference matters. The signature uses a nonuniform incident object prepared independently of the probe. An experiment starting entirely uniform cannot produce that object with the stated law. Requiring the probe itself to stay strictly uniform while interacting imposes a further obstruction.

## Symmetry bound on accessible information

A base site b carries five real numbers indexed by $z\in\mathbb Z/5$. Traversing an oriented edge $e:b\to c$ adds $h_e$ to z, with $h_{\bar e}=-h_e$. The two-frame map is
$$
u_{t+1}=1.72u_t-u_{t-1}+\lambda\sum_{\text{neighbors}}u_t+R(u_t),\quad
\lambda=0.04,\qquad R(x)=0.004x\log x^2,\quad R(0)=0 .
$$
All coefficients are shared. Write P for averaging over the five entries. Allow an observer to add any uniform signal at chosen base sites and read means, or any other functions invariant under the stated relabelings. Inputs may depend on past measurements and private randomness independent of the label being tested.

For a nonzero unit $a\bmod5$ and arbitrary functions g of base position, relabel every fiber by
$$
z'=az+g(b),\quad h'_e=a h_e+g(c)-g(b),
\quad u'_t(b,z')=u_t(b,z).
$$
Neighbor sums and the pointwise force commute with this relabeling. Uniform drives are unchanged. Induction on ticks and interventions, coupling the private and measurement randomness identically, gives identical observable transcripts whenever both initial frames and the connection are transformed together. In particular:

* With $a=1$ and constant g the graph itself is unchanged. An arbitrary single object and all its global translations have identical transcripts. For a uniformly random translation K the mutual information of any such transcript with K is zero and the best success probability is 1/5. This covers many repeat probes on the same object. A second nonuniform reference held fixed would change the hypothesis.
* Loop shifts transform by multiplication by a. A choice of residue unit, including sign, is unobservable if the preparation is also unidentified up to this change. Conversely, if all loop sums on a connected base agree up to one unit a, the edge difference $h'-a h$ has zero loop sums. Integrating that difference along any path from a root defines g independently of path. This characterizes equivalence under these affine changes. It does not prove that means distinguish every inequivalent connection.
* With both initial frames uniform, every edge permutation disappears on that subspace. The same base dynamics follows for **every** connection under any sequence of uniform inputs. With a linear onsite force the mean equation closes even in the presence of hidden excitations. With the logarithmic force the term $P R(u)$ can depend on the distribution inside a fiber.

A uniform incident perturbation of amplitude d at a site with background entries $x_z$ acquires the onsite increment $R(x_z+d)-R(x_z)$. This is generically nonuniform. No nonzero d guarantees equality for every possible tag since the derivative of this increment away from zeros is $0.008\log|(x+d)/x|$, which is not identically zero. A probe that is prepared uniformly and read through means can interact through this mixing. A guaranteed closed, strictly uniform subsystem cannot realize this interaction on arbitrary backgrounds. The calculation implements uniform access to a field. It supplies no autonomous observer dynamics or memory circuit.

## A local test of scattering

Use base periods $20,20,61$ along X,Y,W and five residues. X and W have zero shift. In the area graph the forward Y shift is x. In the commuting graph it is one only at $y=9$, giving a connected lift with zero elementary rectangle shifts. Larger tests use transverse sides 30 and seam $y=14$. All distances in the launch use signed minimum images.

To reproduce the moving tag, set $v=0.4$, $\gamma=(1-v^2)^{-1/2}$, $B=2\pi/5$, $\beta=\sqrt{0.01+B^2/4}$ and $F=\sqrt{1.1+2\beta}$. At physical times $\tau=-0.2,0$ write $q=\gamma(w-v\tau)$ and $\xi=\gamma(\tau-vw)$. Set both frames from
$$
u=e^{-0.05(x^2+y^2+q^2)}A(\xi)
+\epsilon e^{-[\beta(x^2+y^2)+0.1q^2]/2}
\cos(F\xi-Bxy/2+Bz).
$$
Here $A''=A(0.1\log A^2-1.3)$, $A(0)=1,A'(0)=0$. A fourth-order Runge–Kutta oscillator with step at most 1/256 supplies only the launch. Main $\epsilon=0.01$. The subsequent dynamics is the full real nonlinear field in all five residues.

At tick 118 add a displacement $p=0.25$ at $(0,0,8)$ on every residue. Compare the mean at $(0,0,10)$ against a separate undriven repeat of the same incoming field. At tick 119 in the unprobed area run, the tag's axial centroid is 8.991 and 98.22% of its weight lies within radius five of $(0,0,9)$. The weight sums squared deviations of the field and its centered time derivative from their fiber means. These diagnostics use access to the simulation state for validation only. The detector uses means.

The probe's first response at tick 120 is exactly $\lambda^2 p=0.0004$ on every graph. Define $x_j$ as the undriven five-component field at $(0,0,8+j)$ and tick $118+j$, $j=0,1,2$. At tick 121 the exact mean response is
$$
S=3(1.72)\lambda^2 p+
\sum_{j=0}^2\lambda^{2-j}P\big[R(x_j+\lambda^j p)-R(x_j)\big].
$$
A route to the receiver in three ticks must use two W steps and a single onsite step. The old-frame term needs two ticks at one position and cannot contribute yet. For each possible onsite location the incident increment is still uniform. This proves the formula without linearizing at possible field zeros.

For the visible prediction $S_0$ replace each term after P by $R(Px_j+\lambda^j p)-R(Px_j)$. This uses only means from the repeated, unprobed trial. The discrepancy $S-S_0$ directly tests hidden heterogeneity beyond the visible carrier history. It uses no hidden template for its evaluation. Repetition and a known local force are experimental assumptions.

| Preparation | $S-S_0$ at tick 121 | Largest absolute response difference from area through tick 180 |
|---|---:|---:|
|Area|−2.8410e−10|0|
|Translate tag by 3|−2.8410e−10|4.44e−16|
|Reverse connection and relabel tag|−2.8410e−10|2.22e−16|
|Double connection and relabel tag|−2.8410e−10|4.44e−16|
|Double with position-dependent relabeling|−2.8410e−10|2.22e−16|
|Reverse connection, original tag|−2.1488e−10|3.22e−5|
|Double connection, original tag|−1.1158e−10|2.59e−5|
|Commuting connection, original tag|−2.0877e−11|8.34e−5|
|Y shift $x^2$, original tag|−7.1835e−11|5.99e−5|
|No tag, either area or commuting|−1.82e−16|8.12e−5|

The position-dependent trial uses $a=2,g=1+xy+2y+w\bmod5$ on stored coordinates, including the appropriate seam corrections. In the fixed-tag comparisons the launch retains its spatial magnetic phase when the connection changes. This externally prepared correlation supplies information absent from the symmetry-matched comparison. In particular, observing sensitivity to reversing the connection with that preparation does not defeat the sign ambiguity.

For area, halving and quartering the tag amplitude gave discrepancies of $-7.106\times10^{-11}$ and $-1.777\times10^{-11}$. At smooth nonzero path values, expanding around the fiber mean removes the first-order term and predicts a leading variance effect. More precisely, the j-th nonlinear increment minus its uniform prediction is approximately
$$
0.004\left[(Px_j+\lambda^j p)^{-1}-(Px_j)^{-1}\right]P[(x_j-Px_j)^2] .
$$
The exact formula remains the test when this expansion is unreliable.

## What survives changing the transverse size?

With side 30 the area and commuting discrepancies become $-2.7814\times10^{-10}$ and $-2.0026\times10^{-11}$. A threshold of $-1.5\times10^{-10}$ between the side-20 values separates the two larger cases. This demonstrates discrimination for a paired, calibrated model family. It is sensitive to unknown launch amplitude and measurement errors. For scale, the side-20 area response is 0.00207380152. The hidden discrepancy is about 0.14 parts per million of that response. No detector noise was included. The later maximum area-versus-commuting difference changes from $8.34\times10^{-5}$ to $9.94\times10^{-5}$ and depends more strongly on the finite domain. It is a descriptive peak selected across a time window.

Run Python 3 on run.py with a C++17 compiler. The program compiles scatter.cpp in a temporary directory and executes 16 configurations. It checks both early response formulas against the simulated field and checks the relabeling and untagged controls. In results.json the configuration gives transverse side, W period, shift law, inverse residue multiplier in the launch, constant shift, position-dependent shift flag, tag amplitude, probe tick, source W, probe strength and last tick. Law 0 denotes the commuting seam and 9 denotes the quadratic shift. Trace columns give tick, undriven receiver mean and driven-minus-undriven mean. A tag can reveal aspects of its coupling through that difference. The data do not reconstruct a whole multiplication table or establish that a uniform observer can prepare such a tag.
