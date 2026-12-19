## Measurement and blinding

The R178 law is unchanged. The new read.inc records tick 1176 (t=29.4) only. Each trial uses d=8, twist +1, launch distance 30, amplitude 3, a centered chirped clock, γ=.032 and initial physical noise of magnitude $10^{-11}$. The known encounter position is W=0. An identical 5 by 5 transverse pattern repeats across any lifted plane. All measurements use 73 axial samples from −36 to 36, or −.9 to .9 physical units. Each selected transverse position supplies all five real counter values at each such sample. A one-position detector therefore receives 365 scalar values, a central row receives 1,825 and the original tile receives 9,125. The experiment tests information available at the scheduled first read, without propagating the resulting feedback decision.

The acquisition program shuffled all 25 products, eleven missing-input preparations and three uncoupled preparations. Each used independently drawn pseudorandom phases and noise seed. A masked slot replaces each omitted sender. For each candidate detector a Python subprocess in an empty temporary directory received only the specified sensor values, preserving no setup or target fields in its input. The fixed formula scores each trial independently. It has no training stage. The simulator saves complete local frames so that panels can be compared on identical fields. Each decoder receives its own subset directly. The generator and scorer can access the deterministic design. This is blinding of the decoder by data separation, without an external custodian. A local checksum records each prediction file before scoring. Checksums support replay and cannot authenticate creation time.

## Phase rule

Write $\delta=2\pi/5$, let $h_j$ be R178’s 18-fold convolution of a uniform five-point filter, rescaled to its original norm, and let $\langle\rangle_S$ average the transverse positions in panel S. Define

$$
m_S(j)=\left\langle\tfrac15\sum_z u(x,y,z,j)\right\rangle_S,\qquad
f_S(j)=\left\langle\tfrac25\sum_z u(x,y,z,j)e^{-i\delta z}\right\rangle_S.
$$

The three projections can use different local panels P, Q and R.

$$
A=\tfrac{.005}{8}\sum_j h_j f_P(j),\quad
B=\tfrac{.005}{8}\sum_j h_j e^{-i\delta j} f_Q(j),\quad
V=\tfrac{.01}{8}\sum_j h_j e^{-i\delta j} m_R(j).
$$

Require $|A|,|B|>10^{-6}$ and $|V|>10^{-12}$, with $10^{-10}$ separately, and output $3\,\mathrm{round}(2\arg(VA\bar B)/\delta)\bmod 5$. Doubling removes an unknown sign. Three inverts two modulo five. A common phase convention for the first counter cancels in $A\bar B$ and a common carrier-origin convention cancels in $V\bar B$. Sampling at another physical position need not preserve the result.

## Why different panels might help

The original protocol conjectured that averaging the row y=0 would be sufficient. Before inspecting any frames, the B reference revealed a problem in that conjecture. In the linear first-charge problem the transverse operator is

$$
(LF)_{xy}=4F_{xy}-F_{x-1,y}-F_{x+1,y}
 -e^{i\delta x}F_{x,y+1}-e^{-i\delta x}F_{x,y-1}.
$$

The B write on y=b belongs to the invariant subspace $F_{xy}=e^{i\delta x(b-y)}g_y$. Applying L replaces $g_y$ by $(4-2\cos(\delta(b-y)))g_y-g_{y+1}-g_{y-1}$. Hence the entire x sum of B vanishes for every row except y=b. At x=0 the extra phase is always absent. Conversely, A’s reference can be read on y=0 because y reflection conjugates the transverse phases. The shear $x'=x-a,\ z'=z-ay$ puts A at the origin and adds $\delta ab$ to B’s launch phase. This suggests averaging the neutral response over a complete x row to combine opposite offsets about a. At fixed axial frequencies the linear data can have real responses up to phase. Window leakage, propagation phases, nonlinear terms and noise all limit that argument in the actual readout.

The auxiliary protocol therefore tested a row with origin-only A and B references, a three-site segment with those references and a nine-position cross with A from y=0, B from x=0, and V from y=0. Moving the origin B sensor one column to x=1 is predicted to subtract b from the result. The gauge identity and B-subspace invariance are independently tested in symmetry.py.

## Perturbations of recorded measurements

For a calibrated scalar observation error bounded in magnitude by η, each of the three complex projections can change by at most $r=\eta(.01/8)\sum_j h_j$ by the triangle inequality. This uses the same sensor weights and assumes exact subsequent arithmetic. For an active case all amplitudes must exceed their gates by more than r. The total angular change is then bounded by $\sum_{Z\in\{A,B,V\}}\arcsin(r/|Z|)$. Compare to the distance to the nearest decision boundary in the correct sign-insensitive phase bin. An omission remains silent if any amplitude is below its gate by more than r. The file bound.txt gives the minimum of these sufficient tolerances across the tested active cases and controls separately. Zero indicates an existing error or lack of strict margin. The bounds concern additional perturbations of the recorded normalized field. They do not bound trajectory error caused by changing the initial noise, coupling or timing.


