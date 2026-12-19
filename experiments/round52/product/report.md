# Does the transport rule itself need a multiplication law?

The primary experiment [protocol](preregister.md) tests a relative readout of a rectangular operation under X and W motion. Separate [secondary controls](mechanism.md) ask whether the propagation graph can be replaced while leaving preparation and measurement untouched. Both protocols were written before any R52/product field output. The motivation comes from the [earlier axial test](../../round49/algebra/report.md), where the label remained readable after most of the tag had left the moving aperture.

## Model and exact obstruction

On each visible vertex $(x,y,w)$, z runs around five internal sites. X increments x, Y increments y and adds x modulo 5 to z, and W increments w. In path order a rectangle gives

$$X^aY^bX^{-a}Y^{-b}=S^{ab},\qquad S:z\mapsto z+1.$$

This is an identity of the preparation graph. Since S commutes with every step and with the local scalar force, any two initially shifted solutions remain shifted at all times, including for leapfrog. Their separate central aggregates, tag powers and energies are identical at every visible site. The relative information can be read only with a common origin, such as coherent interference against a reference. A full detector recovery alone cannot establish whether anything carried the tag to a prescribed location.

Write $D_A=A+A^{-1}-2I$ for a paired difference. The simulated equation is

$$u_{tt}=\sum_{A=X,Y,W}(D_{A^L}+\kappa D_A)u-u+0.1u\log\max(u^2,10^{-100}).$$

The main case has L=5, $\kappa=.25$, physical unit of long displacement H=1 and microscopic spacing h=.2. Thus the long coefficient $1/H^2$ is one. In the fixed-h control only the stride changes, to L=4. The long coefficient stays one, making the physical long displacement .8. A separate fixed-displacement test uses h=.25 at L=4 while keeping coefficient one. It changes the physical box and the relative microscopic spacing. These comparisons have distinct geometric interpretations.

For L=5, $Y^5$ adds $5x=0\bmod5$ to z. The long hops in every direction agree exactly with those of a graph where Y has no internal action. Moreover, $[X^5,Y^5]=S^{25}=I$. With $\kappa=0$ the propagator thus factors into independent scalar dynamics on each fixed $(x\bmod5,y\bmod5,w\bmod5,z)$ sublattice. The potential remains site-local. One can substitute flat propagation without changing a single update. The same group word can still be imposed at preparation and compared at reception. With $\kappa=.25$ the nearest hops couple these copies through a twisted magnetic cell. The complete propagator does depend on the twist, even though the leading long transport term does not. In contrast, for L=4 we have $[X^4,Y^4]=S^{16}=S$, so the long steps themselves retain the generator.

## Kinetic Bloch check

This is a curvature calculation for the positive spatial kinetic operator, not a claim about the freely propagating particle velocity of the nonlinear packet. At fixed internal harmonic r=1, transverse y momentum zero and X momentum k in physical units, write $Tg_j=g_{j+1}$ on the periodic five-site cell. A hop length d contributes

$$M_d(k)=4I-2\operatorname{diag}\cos(2\pi d j/5)-e^{ikdh}T^d-e^{-ikdh}T^{-d}.$$

The W dispersion is independent and has quadratic coefficient $c_W^2=h^2(L^2+\kappa)$, equal to that of the neutral sector in each direction. Define $M=M_1(0)$ and choose its positive ground state G normalized to norm one for this derivation. Its eigenvalue is $\lambda=1.03355201$. Let

$$A=\langle G,TG\rangle,\quad b=(T-T^{-1})G,\quad S_*=\langle b,(M-\lambda I)^+ b\rangle.$$

Here + is the inverse on the orthogonal complement. Numerically $A=0.7416120$ and $S_*=0.5565625$. The second-order Taylor coefficient of the lowest eigenvalue of $M_L(k)+\kappa M_1(k)$ follows by expanding both phase factors and applying second-order perturbation theory. At L=5, $T^5=I$ and the long term is a scalar. At L=4, $T^4=T^{-1}$, so the first derivatives add with factor $\kappa-4$, the second derivatives with $\kappa+16$, and the zero-momentum matrix is $(1+\kappa)M$. Consequently

$$c_X^2=\begin{cases}
h^2[25+\kappa(A-S_*)]& L=5,\\
h^2[(\kappa+16)A-(\kappa-4)^2 S_* /(1+\kappa)] & L=4.
\end{cases}$$

The zero-nearest, L=5 case follows directly by the scalar formula despite its degeneracy. [bands.py](bands.py) verifies these coefficients by numerical diagonalization at finite k and a Richardson extrapolation, with a required absolute error below $10^{-7}$.

| L | κ | h | Tagged X coefficient | W coefficient | X/W ratio |
|---|---|---|---|---|---|
| 5 | .25 | .2 | 1.00185 | 1.01 | .99193 |
| 5 | 0 | .2 | 1 | 1 | 1 |
| 4 | .25 | .2 | .23159 | .65 | .35630 |
| 4 | .25 | .25 | .36187 | 1.015625 | .35630 |
| 4 | 0 | .2 | .11843 | .64 | .18505 |

Equalizing long physical displacement does not restore equality of X and W curvature for the coprime stride. This result concerns the ratio of squared coefficients. The curvature predicts a directional perturbation to investigate, not a quantitative nonlinear drift speed.

## Preparation, readout and criteria

Let q be the physical coordinate along X or W. For $v=.35$, $c^2=h^2(L^2+\kappa)$, $\gamma=(1-v^2/c^2)^{-1/2}$, $T=\gamma(t-vq/c^2)$ and $R^2=|\mathbf x|^2-q^2+\gamma^2(q-vt)^2$, prepare the two initial samples at 0 and $-\Delta t$:

$$u=e^{-.05R^2/c^2}\big[f(T)+.004 G_{x\bmod5}\cos(2\pi z/5+FT)\big].$$

For the launch, normalize G to maximum one. The real oscillator solves $f''=f(.1\log f^2-1.3)$, $f(0)=1$, $f'(0)=0$ by RK4 with maximum step 1/256. Use $F^2=1.3+\lambda(\kappa+\mathbf1_{L=4})$ for product preparation. With the entire graph made flat use $G=1$ and $F^2=1.3$. The secondary flat-propagation comparison instead retains the nominal twisted launch. At zero nearest hopping and L=5 the nominal G is simply a chosen texture within a degenerate eigenspace. These are approximate launch data.

The signal undergoes an explicit walk of each rectangular word on both initial arrays, while the reference remains unshifted. Evolve both arms independently on a periodic $300\times120\times300\times5$ grid in double precision through time 120. The 25 signed pairs reduce to five distinct permutations in the product case, and one in the wholly flat case. These are exhaustive deterministic cases. Equivalence reduction is by path, not by passing a product into the solver.

Let U and V include the real field and centered derivative of the reference and signal. The detector measures $\|V-C^jU\|^2/(2\|(I-P)U\|^2)$ for $j=0,1$ where P averages the hidden sites and C is the physical unit square. The denominator is available from the summed intensities and visible means. The two paths are fixed. The decoder sees only the normalized intensities and chooses the nearest of the five ideal pairs $1-\cos[2\pi(k-j)/5]$. The conservative margin is half the distance gap from the best to the second-best template, minimized across labels. A single-path result and a whole-box result serve as controls.

The primary aperture is a sphere of physical radius six centered at the **prescribed** location vt. Tag power is $\|(I-P)U\|^2$, with spatial measure $h^3/5$. We track total-energy and tag centers by circular first moments along the launch axis, unwrapped at ten-unit sample intervals. Low concentration warns of unreliable centroid estimates. A pass requires 25 correct signed results, aperture tag fraction greater than 50%, absolute aperture tag power greater than 25% of the launch total, and tag displacement within 10% of 42. The periodic box wraps once past its midpoint, which is why moving the aperture to the observed center would be a weaker test.

## Results at time 120

| Propagation | Axis | Tag displacement | Energy displacement | Tag in aperture | Aperture / launch tag | Signed hits | Joint pass |
|---|---|---|---|---|---|---|---|
| L5 coupled | X | 39.98 | 39.79 | 85.98% | 1.161 | 25 | yes |
| L5 coupled | W | 39.92 | 39.79 | 85.61% | 1.062 | 25 | yes |
| L5 no nearest | X | 39.69 | 39.72 | 86.10% | 45.69 | 25 | yes |
| L5 no nearest | W | 39.69 | 39.72 | 86.48% | 46.20 | 25 | yes |
| L4 fixed h | X | 6.33 | 38.81 | 0.04352% | .000489 | 25 | no |
| L4 fixed h | W | 38.50 | 38.81 | 90.15% | .920 | 25 | yes |
| Entirely flat L5 | X | 39.73 | 39.79 | 86.43% | 45.86 | 9 | no |
| Entirely flat L5 | W | 39.73 | 39.79 | 86.43% | 45.86 | 9 | no |

The L4 X result provides a direct false positive for using only the decoder. The main energy arrives near the predicted location, the tag lags by most of the distance, and the noise-free tail still identifies every relative label. In all nonflat rows one channel scores 17/25, two global channels score 25/25, and the aperture decoder has a normalized distance margin of at least .486. This scale-free margin can coexist with an arbitrarily weak absolute signal. Tag power is not conserved. The large growth at zero nearest coupling and on the wholly flat graph precludes interpreting accurate labels as a conserved weight.

The secondary fixed-H, L4 X displacement was 6.70 with an aperture fraction $1.46\times10^{-6}$. At half the time step it was 6.78 with fraction $5.18\times10^{-7}$. W passed at both resolutions with displacements 39.75 and 39.55 and aperture fractions 84.46% and 84.32%. The tiny absolute X tail is resolution sensitive. The large directional separation persists. In the fixed-H test the box has physical length 75 along the launch axis, so the target is more distant from the origin on the torus than in the 60-unit fixed-h box.

**Replacing only the dynamics with flat propagation** at L5 while keeping the twisted preparation and detector gave 25/25 and joint passes in both directions. With κ=.25, aperture tag fractions were 86.05% and 86.08%, but the aperture tag grew to 29.74 and 29.60 times its initial global weight. With κ=0 all archived diagnostics agreed bitwise with their primary counterparts. Thus relative label recovery and transport do not identify the propagation law. A controlled measurement of tag gain, spectrum or direction can distinguish dynamics even where label accuracy cannot. The nearest twist affects the coupled packet, while an independent transport channel suffices for retaining the word.

These are finite nonlinear trajectories with a prepared common phase origin. They do not establish stable asymptotic particles, universal isotropy or an arithmetic implementation inside a low-energy sector.

## Reproduce

Run `python3 run.py` to check the primary archive and recompute the bands and `python3 mechanism.py` for secondary analyses. Run `python3 gpu.py` and `python3 mechanism.py --launch` only for trajectory regeneration with access to the authorized cloudml GPU 3. The SSH scripts use isolated temporary directories. The CUDA source also accepts the corresponding config rows via stdin with one visible device. [mechanism.py](mechanism.py) shows the two controlled source substitutions. The 25 archive columns are kind, axis, width, a, b, duration, inverse step, speed, tag amplitude, time, total doubled energy, total tag power, two global channel differences squared, squared mean difference, aperture tag, two aperture channel differences squared, aperture energy, origin tag and energy, then the real and imaginary circular moments of energy and tag. Kind 0 is coupled, 1 disables nearest steps, 2 uses stride 4, 3 is wholly flat. Axis 0 denotes X and 1 denotes W.
