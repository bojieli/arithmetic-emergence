# Does the rectangle product determine wave dispersion?

**No.** Even fixing every zero-wave-number frequency, the entire neutral dispersion and a uniform upper bound of one on base group speeds leaves different propagation laws. A signed directional measurement separates two examples. If reflection symmetry is imposed, a different counterexample changes the spectrum of higher harmonics while preserving the first gap.

**Correction from the ring test in round 22.** Zero wave number need not be the point of zero group velocity. The mixed derivative shifts the minimum. The directional difference below assumes a marked phase reference, and by itself does not distinguish limiting speeds.

## What stays fixed

Use dimensionless units, $h=1/n$, $p=12n^2$. A marked commutator $S=XYX^{-1}Y^{-1}$ advances one internal residue, with $[X^a,Y^b]=S^{ab}$. Use the round 18 effective relative rotor with independent common base translations commuting with S. As in the lift study, common translations alone do not generate this relative move. We grant the same microscopic commutator and access to its rotor in every experiment.

For harmonic r and base momentum k along W, write
$$
t=2\pi r/p,\quad q=kh,\quad B=2\pi r/12,\qquad
C=4h^{-4}\sin^2(t/2),\quad K=4h^{-2}\sin^2(q/2),
\quad J=h^{-2}\sin t,\quad D=h^{-1}\sin q.
$$
C and K are positive Laplacian symbols. The real centered differences have symbols $iJ,iD$. The baseline squared frequency is $1+C+K$. Additional Cartesian directions simply add their K terms. Each model below changes one term at a time. The coefficients are chosen for discrimination, with no claim that arithmetic predicts their values.

## A counterexample with the same spectrum at zero wave number

Add $2\rho JD$ to the squared frequency for $|\rho|\le1$. This term is a real cross term between the internal and spatial centered differences. It has fixed range in both coordinates and a standard unit kinetic term. It preserves joint reversal of k and r, but selects the W direction and breaks their separate reflection symmetries. Every rest value at $k=0$ and every neutral value at $r=0$ remains unchanged. The rest wave at zero momentum need not have zero group velocity.

The exact identity
$$
\omega^2=1+C-\rho^2J^2+(D+\rho J)^2+h^{-2}(1-\cos q)^2
$$
proves stability since $J^2\le C$. The last two components before squaring have derivative vector $(\cos q,\sin q)$ of length one with respect to k. Differentiating the norm proves $|\partial_k\omega|\le1$. For the full base, each extra direction adds an orthogonal pair of this form with zero shift, so the same bound holds for the gradient norm.

A directional observable is
$$
A_r(k)=\frac{\omega_r^2(k)-\omega_r^2(-k)}{4k}
=\rho J\frac{\sin q}{q}\ \longrightarrow\ \rho B .
$$
For $r=k=1$, $\rho=1/2$, it is 0.210368 at unit spacing and 0.261789 at $h=1/64$, approaching 0.261799. The baseline gives zero. Averaging the two internal orientations erases this signal. This measurement requires a marked orientation and momentum reference. It compares physical translation labels held fixed across models.

## Reflection-symmetric controls

Let $G_r=\omega_r^2(0)-1$, and $C_1$ be C for the first harmonic.

* **Positive graph hops.** Replace C by $(C+J^2)/2$. The second part uses two-step central hopping with one quarter the single-step normalization. The ratio $G_2/G_1$ changes on a coarse mesh but converges to four. Generally a bounded set of positive hops with symbol $4h^{-4}\sum_{m=1}^R c_m\sin^2(mt/2)$ and $\sum m^2 c_m=1$ differs from $B^2$ by at most $h^4 B^4 R^2/12$ via the cosine remainder. This restriction explains the common low-harmonic limit in this class.
* **Higher difference energy.** Add $b C(C-C_1)^2$ with $b\ge0$. This is the squared norm of the forward internal difference divided by $h^2$ applied to $(C-C_1)u$, weighted by b, interpreting C as its operator. It has central range three and may include signed stencil coefficients. It leaves neutral propagation and the first gap exactly fixed. It uses an explicitly calibrated $C_1$. At $b=1$, $G_2/G_1\to4(1+9(\pi/6)^4)=6.705808$. The difference survives refinement. In both controls K is unchanged and the base speed bound follows as above.
* **Mixed inertia.** Use kinetic matrix $M=I+aC$ and stiffness $M(I+C)+K$ for $a\ge0$. Both are positive local forms and the squared frequency is $1+C+K/(1+aC)$. This preserves the whole rest spectrum and separate reflections. The base speed is bounded by $1/\sqrt{1+aC}$. The ratio of the squared-frequency increment from zero to k to the same increment in the neutral sector is $1/(1+aC)$ for nonzero K. At $a=r=1$ it tends to 0.784833. Solving explicitly for acceleration requires an inverse generally nonlocal in the internal coordinate. This example applies to local actions, with a weaker locality requirement than an explicit local update.

|Spacing|Baseline $G_2/G_1$|Positive hops|Higher difference|
|---|---:|---:|---:|
|1|3.732051|3.378710|5.732051|
|1/64|4.000000|4.000000|6.705808|

The fixed-harmonic continuum limits use $C\to B^2$, $J\to B$, $D\to k$ and $K\to k^2$. The speed bounds apply only to base group velocities. They do not bound internal frequencies or establish exact causal support. These models lie outside the single scalar function of a fixed Laplacian assumed in round 17.

## Reproduction

Run python3 run.py. The script evaluates the symbols at seven spacings and scans each model at 66,300 combinations of harmonic and axial momentum over four meshes, including every harmonic on those meshes. Minimum squared frequency was one and maximum sampled absolute speed was 0.939451 or less. The inequalities above cover unsampled values. All results concern linear dynamics in the assumed rotor sector.
