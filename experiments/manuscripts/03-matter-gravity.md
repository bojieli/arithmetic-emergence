# Long-lived matter and conditional scalar gravity in an arithmetic field

## Abstract

Can the same field that carries finite arithmetic form persistent objects and mediate their attraction? We study a classical multiplet whose internal interactions penalize differences of squared amplitudes on a twisted graph. With a common canonical kinetic term in four spacetime dimensions, the magnitude of the multiplet defines a conformal metric for its orientation. For localized periodic solutions approaching a nonzero vacuum, the mean scalar source equals the rest energy divided by the vacuum amplitude. We derive the boundary conditions behind this result and test its interpretation during formation. A rotating Gaussian in the original theory assembles into a concentrated oscillating core. After ten million time units it retains 99.3% of its early core energy and 80.3% of its launch energy within the measurement radius. At one hundred million units the first fraction has fallen to 78.3%. A related interaction protects a continuous charge by changing the finite selection rule. Separate controls show how spatial concentration can accompany increased typicality of momentum partitions in reversible dynamics. The scalar mechanism predicts attraction, yet gives exactly zero exterior deflection of the neutral wave. The graph, interaction degree, kinetic law and spatial dimension enter these results in different ways.

## 1. Field and assumptions

We ask three questions about a proposed connection between arithmetic and physics. Can initially diffuse fields concentrate without a supplied equilibrium shape? Does the energy of a localized object determine the long-range field that it produces? Does that field act as a gravitational metric for other excitations? A positive answer to any one question leaves the other two open.

The [microscopic construction](../round372/canonical/protocol.md) uses three spatial axes and a five-state counter. In a smooth description each point carries fields indexed by the three spatial residues modulo five and the counter, giving $N=625$ real components. In one primitive direction a step also increments the counter by the first spatial residue. This twist makes the order of steps observable. Let $L$ be the Laplacian of the connected undirected cell graph including edge multiplicities, $M=L/8$, and $\langle\cdot\rangle$ the uniform component average. Write $X=1+Q_{\mathrm{micro}}$ for the shifted field. The chosen microscopic feature becomes $(X^2-1)/2$.

We take continuous time, smooth spatial envelopes at fixed physical scales, common positive kinetic energy, and a shared limiting speed set to one. With signature $(-+++)$, the original smooth theory has

$$
\mathcal L=-\tfrac12\langle\partial_\mu X\,\partial^\mu X\rangle-V(X),
\qquad
V=\tfrac18\langle X^2 M X^2\rangle
=\frac{1}{64N}\sum_{\{i,j\}}(X_i^2-X_j^2)^2 .
$$

Products and powers on the internal components are pointwise. Each undirected edge occurs once. Variation in the averaged inner product gives $\Box X=X M(X^2)/2$, with $\Box=\Delta-\partial_t^2$. The spatial derivative term acts on all components alike. The graph enters the potential.

The [continuum comparison](../round404/geometry/report.md) aligned staggered cell samples before comparing lattice and continuum histories. In one smooth periodic test at time four, reducing the microscopic spacing from 1 to 1/16 reduced the normalized endpoint discrepancy after temporal extrapolation from 0.00291 to $6.59\times10^{-8}$. This supports a finite-time approximation under smoothness assumptions. It gives no error bound for millions of time units. The long evolutions below discretize the smooth equations directly.

Connectedness and positivity make the zero-potential states $X=\rho s$, where $s_i=\pm1$ and $\rho\geq0$. The continuous scale direction is massless at a nonzero vacuum. Every connected graph with these positive edge costs shares that property. The twist affects the massive modes and their interactions. The [comparison with related scalar theories](../round589/literature/report.md) explains the extent of this generality.

## 2. Two interactions with different prospects for matter

A real counter wave has signed Fourier labels $k=-2,-1,0,1,2$. Counter translation requires the signed labels in a quartic term to sum to zero modulo five. The possible ordinary sums are $0,\pm5$. The distinction matters because the phase rotation $U(\alpha)$ multiplying mode $k$ by $e^{ik\alpha}$ preserves only the zero-sum terms for arbitrary $\alpha$.

There is a direct obstruction to a continuous internal rotation of the original canonical fields. For an infinitesimal orthogonal generator $A$, the coefficient of $X_i^3X_j$ in the variation of the potential is proportional to $A_{ij}(M_{ii}-M_{ij})$. The bracket is positive for every distinct pair. All off-diagonal entries must vanish, and antisymmetry removes the diagonal. This excludes connected linear internal rotations of the full theory. It leaves room for approximate invariants, special solutions and other mechanisms of long persistence.

The [revised potential](../round406/lift/report.md) explicitly averages $V(X)$ and $V(U(\pi/5)X)$. This cancels precisely the terms of signed sum $\pm5$, giving an exact continuous phase symmetry and a conserved charge $J$. Both laws have the same vacuum spectrum. They even assign the same energy to a field containing only the mean and one conjugate pair. Their force into the absent pair can differ.

In a 25-component radial reduction, two numerically constructed revised rotating profiles had energies 1.604% and 2.220% below the free-wave threshold $mJ$, where $m\approx0.415627$ in the chosen normalization. Conservation then excludes complete dispersal into vacuum linear waves at that charge. Splitting and partial radiation remain possible. Evolving the same profiles for 800 time units generated substantial initially absent counter components under the original law. Under the revised law their normalized amplitudes stayed below $3\times10^{-14}$. This comparison tests the changed force. Starting the original theory with another theory’s equilibrium can exaggerate transients. Indeed, [preparing four harmonics under the original force](../round466/native/report.md) reduced early charge oscillations by factors of hundreds. Energy transport and unconditional core measurements are therefore essential.

## 3. Assembly and loss in the original theory

### A diffuse preparation

The [formation experiment](../round649/formation/report.md) suppresses variation in one internal spatial residue, leaving 125 fields, and imposes spherical symmetry in physical space. It evolves the original interaction without pinning the mean. The initial displacement is proportional to

$$
e^{-r^2/(2W^2)}\operatorname{Re}Y ,
\qquad W=70 .
$$

The initial velocity uses the same envelope multiplying $0.41562694\operatorname{Im}Y$, with a common normalization chosen for launch energy 14. The complex vector $Y$ lies in the fivefold lowest counter-two eigenspace. The selected direction comes from [minimizing the weak quartic interaction](../round486/mixed/report.md). This supplies substantial internal order. The Gaussian supplies neither an equilibrium radial profile nor a preassembled neutral tail.

The long runs use radial spacing 1, time step 0.05, a fourth-order spatial stencil on the transformed radial field and a domain ending at radius 800. Cubic damping increases beyond radius 400. The [radial code](../round661/gaussian/run.cu) advances the field by a centered time recurrence. The selected long run includes a small perturbation of scale $10^{-5}$. Let $E_R$ denote the spherical energy inside radius $R$, including the $4\pi$ factor. The primary retention statistic divides the last 100,000-unit mean of $E_{100}$ by its median over 30,000–40,000. This measures survival after the first concentration and loss of excess energy. The absorber makes the simulated interior an open system.

### Results and controls

In the initial formation study, $E_{50}$ increased from 2.99 to 10.37 and the squared overlap with the reference rotating field rose from 0.408 to 0.981. The late angular frequency was 0.40681 through time 120,000. Three random rotating controls also produced weak cores, with different internal fields. Frequency alone would have obscured that difference.

The [ten-million-unit comparison](../round654/formation/report.md) shows how much the preparation matters. Each row is an individual history.

| Preparation at energy 14 | Early median $E_{100}$ | Final mean $E_{100}$ | Retention |
|---|---:|---:|---:|
| Selected rotating direction | 11.318 | 11.241 | 99.32% |
| Random rotating direction | 11.331 | 8.266 | 72.95% |
| Uniform internal orientation | 11.277 | 9.407 | 83.42% |
| Random resting preparation | 6.697 | 3.485 | 52.04% |

The selected core ends with 11.241 of the original 14 energy units. At launch energy 16, the selected run retains a smaller fraction of its early core energy, 89.80%, while ending with slightly more absolute energy, 11.389. The resting control changes more than rotation, so the table cannot assign the entire difference to angular motion.

The [extended selected run](../round661/gaussian/report.md) agrees exactly at all 2,001 shared samples with the shorter archive. This is a consistency check on a repeated history. The trailing mean first drops below 90% of the 21-sample early median at 25.790 million units. At 100 million the retained fraction is 78.33%. A sparser early median moves the crossing to 24.920 million and the final fraction to 77.71%. During the decline from 20 to 25 million, $E_{150}$ falls from 11.124 to 10.282 alongside the smaller aperture. The signal extends beyond redistribution near radius 100.

[Reversing the launch velocity and halving the time step](../round672/late/report.md) in separate runs gave crossings at 25.505 and 27.560 million. The shift under refinement cautions against assigning a precise lifetime. Neither control reverses the entire radiated history. Direct measurements of [outgoing energy](../round444/radiation/report.md) in other original-rule preparations also show how a surviving core can coexist with radiation.

Two symmetry controls address different omissions. Releasing the suppressed residue in [625-component spherical evolutions](../round660/assembled/report.md) left retention near 99.41% at six million for perturbations up to 0.001. A [Cartesian octant experiment](../round675/open/report.md) instead retained 125 fields and stretched one physical axis by 1.15 while contracting another by the same factor. At spacing 4 and step 0.25, mean $E_{100}$ during 30,000–40,000 was 11.116. Halving the step changed this by 0.0095%, enlarging the box by 1.27%, and removing the sponge while retaining outgoing faces by 2.32%. Three reflection planes remained. No experiment here combines unrestricted three-dimensional perturbations, all internal components and the longest observation time.

## 4. Scalar geometry and the mass identity

Where $\rho=\sqrt{\langle X^2\rangle}>0$, write $X=\rho n$ with $\langle n^2\rangle=1$. The radial and tangential derivatives are orthogonal. Defining $K=\langle\partial_\mu n\,\partial^\mu n\rangle$ gives

$$
\mathcal L=-\tfrac12(\partial\rho)^2-\tfrac12\rho^2 K-\rho^4V(n).
$$

For $g_{\mu\nu}=\rho^2\eta_{\mu\nu}$, the last two terms are the ordinary constrained matter action with volume factor $\sqrt{-g}=\rho^4$. The radial equation, angular stress trace and scalar curvature satisfy

$$
\Box\rho=\rho K+4\rho^3 V(n),\qquad
T=-K/\rho^2-4V(n),\qquad R(g)=-6\rho^{-3}\Box\rho=6T .
$$

This is a Nordström-type scalar theory in the stated conventions. The trace excludes the radial field. The local magnitude is generally different from a component mean inside matter. The geometric description becomes singular at $\rho=0$. The original field equations remain defined there.

Consider now a smooth, finite-energy, exactly periodic solution on $\mathbb R^3$ tending uniformly to $\rho_\infty s$ with $\rho_\infty>0$. Put $u_i=s_iX_i$ and $m=\langle u\rangle$. Projection of the original equation gives

$$
\Box m=f=\frac1{16N}\sum_{\{i,j\}}(u_i-u_j)^2(u_i+u_j).
$$

In a fixed sign sector $u_i\geq0$, this source is nonnegative. Its period average is integrable since outside a large ball $f\leq4V/\rho_\infty$. Let $Q_s=\int\overline f\,d^3x$. Integrating the averaged equation over balls gives an outward gradient flux increasing to $Q_s$. The spherical mean of $\overline m$ consequently approaches the vacuum as $\rho_\infty-Q_s/(4\pi r)+o(1/r)$. Gradient flux measures active scalar charge, distinct from radiation power and from the revised phase charge $J$.

Write $T_k,G,U$ for period-averaged integrated kinetic, gradient and potential energies. Multiply momentum balance by position, and separately contract the field equation with $X-\rho_\infty s$. The two identities are

$$
3T_k-G-3U=0,\qquad 2T_k-2G=4U-\rho_\infty Q_s .
$$

The first follows from the spatial stress trace. The second uses quartic homogeneity. The [cutoff proof](../round670/boundary/report.md) averages on a bounded domain before sending its radius to infinity. Finite exterior gradient energy controls the shell term even though a Coulomb tail need not be square integrable. Elimination yields

$$
E=T_k+G+U=\rho_\infty Q_s .
$$

At fixed $\rho_\infty$, this fixes the active charge per unit rest energy including the energy of binding and the exterior tail. A vanishing surface term imposed at finite radius would discard precisely the scalar flux needed to balance that energy. The [finite-volume derivation](../round405/mass/report.md) also exhibits the contribution from the Coulomb tail outside a spherical aperture.

The signed identity survives core sign crossings under the stated asymptotic conditions. Positivity and monotonicity require the sign restriction. An exactly periodic nontrivial object cannot have a faster-decaying mean monopole under these assumptions. Existence remains an independent question. In a finite-energy periodic solution, every nonzero temporal harmonic of the massless source must have vanishing spatial Fourier amplitude on its radiation sphere. Failure at even one harmonic implies a persistent outgoing or standing wave incompatible with finite total energy.

For a forming object, temporal endpoints and shell stress matter. The [finite-window balance](../round680/charge/report.md) replaces the equality by $\rho_\infty\overline S=\overline E-\Delta D/\Delta t-\overline H$, where $S$ integrates the source with a spatial window, $D$ is a momentum and field moment, and $H$ contains the shell stress and field gradient. In [nonspherical formation](../round682/charge/report.md), the initial 0–50 source-to-energy ratio was 0.99954 while the gradient flux ratio was only 0.11818. The distant field takes time to arrive. A [discrete correction test](../round688/charge/report.md) reduced a late balance residual from 1,223 to 0.40 parts per million. This checks accounting within a trajectory. An independent force measurement is required to infer how a second object falls.

## 5. Attraction and its limits

A slowly moving point probe with action proportional to $-\int\rho\,ds_\eta$ accelerates as $-\nabla\log\rho$ in a static field. The positive monopole charge thus predicts attraction and an inverse-square leading acceleration. In a [detached neutral-wave experiment](../round697/passive/report.md) the incident gradient had known time integral. Two prepared cores acquired centroid speeds within 0.1% of the infinitesimal prediction. Two forming profiles missed by about 3%. Independent boost controls explained most of the difference. [Changing matter stiffness](../round705/split/report.md) while keeping the scalar wave speed fixed changed the translation response to about 0.81 or 1.21 times the unit impulse. Shared kinetics has observational consequences.

A [two-body distance scan](../round769/distances/report.md) with no prepared mean tail found an acceleration exponent 2.016 over seven separations from 200 to 320 on the finer axial mesh. This was a layered, axisymmetric extension with prescribed radial propagation. Its limited range and detector sensitivity make it supporting evidence for attraction. The mass identity alone gives no guarantee of universal finite-body timing. [Direct sampling](../round1073/direct/report.md) found accurate overall clock curves alongside a second-half violation of a necessary point-age bound.

The [neutral propagation test](../round777/null/report.md) gives a decisive limitation. On any aligned exterior $X=s\rho$, the linearized force is $\rho^2SMS$ with $S=\operatorname{diag}(s)$. Its neutral eigenvector $s$ is constant and has eigenvalue zero. The neutral wave therefore satisfies the free wave equation even across a spatially varying exterior. Conformal metrics preserve null trajectories. There is no exterior bending or extra coordinate travel time for this signal. Matter scattering or endpoint clock shifts can change measurements. This construction contains no independent dynamical tensor metric. The [exchange comparison](../round474/exchange/report.md) also distinguishes scalar and tensor responses to moving sources. The conclusions are classical. [Static loop sensitivity](../round459/quantum/report.md) leaves the rotating quantum problem unresolved.

## 6. Dimensionality and entropy

In spacetime dimension $D$, a single conformal factor $\Omega$ absorbing both angular terms for degree $p$ must obey $\Omega^{D-2}=\rho^2$ and $\Omega^D=\rho^p$. Thus $p=2D/(D-2)$. Quartic interactions give three spatial dimensions. The [dimension control](../round514/dimension/report.md) multiplies each edge cost by $(X_i^2+X_j^2)/2$, producing a positive sextic with the same vacuum Hessian at unity and a conformal interpretation in two spatial dimensions. The quartic compatibility result supplies a conditional selection criterion. The dynamics that makes three directions extended remains unspecified.

The formation histories also raise a thermodynamic question. A [separate reversible experiment](../round462/entropy/report.md) used a periodic one-axis reduction with 128 sites, 25 components, a pinned mean and eight seeds per preparation. At fixed configuration and energy the remaining momentum, after conditioning on two instantaneous rotation readings, is uniform on a sphere under microcanonical counting. Its squared fractions in three counter sectors follow a Dirichlet law with parameters half their respective dimensions. The log density relative to its mode per remaining dimension measures conditional typicality.

For energy fractions $w_j$ across $n$ sites, the concentration measure is $n\sum_j w_j^2$, equal to one at uniform energy. Spatial entropy is measured relative to that uniform state by $-\sum_j w_j\log(nw_j)$. Neither quantity counts the full phase-space volume.

For nearly flat initial site energies the median original-rule change in this score was +2.548, while spatial concentration increased by 0.458 and spatial entropy decreased by 0.242. A linear control produced comparable concentration but only +0.014 in typicality. Negating biased initial momenta also gave an increase. Reversing all momenta after evolution returned the fine nonlinear trials to their initial configurations with relative errors below $5.51\times10^{-12}$. Thus the coarse variables can change together under reversible dynamics. The special preparation and partition enter the apparent arrow of time.

## 7. Reproduction and open tests

From the repository root, the following commands rescore archived histories with Python and NumPy.

```sh
(cd round654/formation && python3 score.py)
(cd round660/assembled && python3 score.py)
(cd round661/gaussian && python3 score.py)
(cd round672/late && python3 score.py)
(cd round462/entropy && python3 table.py)
```

The [long-run solver](../round661/gaussian/run.cu) and [initial preparation protocol](../round649/formation/protocol.md) specify the evolution. The [review of rule and detector confounds](../round442/review/report.md) explains why every run must record the potential and why missing charge detections cannot be counted as vanished objects.

Three tests would sharpen the interpretation. Follow the selected original-rule cloud with unrestricted spatial perturbations while measuring outward energy and aperture retention together. Compare active charge, boost inertia and passive impulse on the same evolving body with independently measured shell terms. Finally, require any extension intended to explain light bending to predict both massless propagation and the motion of those same bodies. The existing scalar description makes these questions quantitative while leaving each open.
