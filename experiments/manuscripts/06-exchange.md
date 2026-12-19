# When does reversible exchange give different waves a common speed?

## Abstract

We let 125 fields exert forces on the bonds that carry their waves. The stiffnesses on a bond exchange energy through a connected internal graph. Near the unstrained vacuum, fast exchange gives the fields a common limiting energy speed if all bonds have the same conserved mean stiffness. In one eight-bond calculation the maximum relative difference between dispersion coefficients fell from 3.29% with frozen bonds to 3.82 parts per million with rapid exchange. The same dynamics also yield a counterexample to a stronger interpretation. For small perturbations about a uniformly strained equilibrium the reduced equations have squared principal speeds $B$ and $B-s^2$, where $B$ is the mean stiffness and $s$ is the strain. We derive both limits and test the nonlinear reduction against the full equations.

We also test whether calibrated internal oscillations track a common elapsed time. In a radial model, weak simulations predicted the late drift of two readings for six stronger disturbances within 18% on the finer grid. All three waveform families still violated the proposed clock law at the chosen tolerance.

## 1. What the microscopic model assumes

Why should two internally different waves agree on a speed? Specifying an identical spatial wave operator gives that agreement directly. Here we permit different instantaneous stiffnesses for each field and ask whether local dynamics can account for the agreement. High-frequency averaging is an established approach. For example, [Rahav, Gilary and Fishman](https://doi.org/10.1103/PhysRevA.68.013820) derive effective Hamiltonians for periodically driven systems. Here the rapidly varying coefficients are dynamical variables. The force exerted on them by the waves determines the scope of the result.

Take a one-dimensional lattice with spacing $h$. The labels at each site are triples $(x,y,z)$ modulo five. The two internal steps take a label to $(x+1,y,z)$ and $(x,y+1,z+x)$. Let $D$ collect the differences along these steps divided by $\sqrt{8}$, and $M=D^*D$. Repeated steps and their inverses reach every label. Thus the only null direction of $M$ is the uniform vector.

Write $G$ for the forward spatial difference divided by $h$. Each site holds a real vector $X$ of 125 components with velocity $v$. Each spatial bond carries the strain $e=GX$, a stiffness variable $q$ for every label and a variable $p$ on each internal edge. With sums over the appropriate sites or bonds, the energy is

$$
H=\tfrac12\|v\|^2+\tfrac18\langle X^2,M X^2\rangle+
\tfrac12(\|q\|^2+\|p\|^2+\langle b(q),e^2\rangle).
$$

Squares inside inner products are componentwise. We assume a smooth positive stiffness function $b$ equal to the identity above 0.1. All calculations below use this range. In it the equations read

$$
\dot X=v,\qquad \dot v=-G^*(q e)-X M(X^2)/2,
$$

$$
\dot q=\Omega D^*p,\qquad
\dot p=-\Omega D(q+e^2/2).
$$

The second pair applies a constant skew operator to the bond energy derivatives. The coupled equations conserve energy and reverse under reversal of $v,p$ and time. Since $D$ kills constants, the label average of $q$ on each bond is conserved. We choose this mean to be $B$ everywhere. Its value and spatial uniformity are inputs. We also introduce a rate $\Omega$ and ask what happens as it increases.

## 2. How agreement arises near the vacuum

At $X=1$, $v=0$ the bonds obey $\ddot q=-\Omega^2 M q$. Contrasts oscillate even if there is no wave. The first variation of strain squared vanishes, so field perturbations evolve in this moving background independently of perturbations of the bonds.

Two different measurements matter. First consider a periodic cell. For each rest branch define $c_j$ by the coefficient of $k^2$ in the expansion $\omega_j(k)^2=\mu_j+c_j^2k^2+o(k^2)$. A massive packet at very small wave number has small group velocity even when $c_j$ is large. Second, ask how far appreciable energy from a localized disturbance can travel, allowing all wavelengths.

In the [dispersion experiment](../round1178/exchange/report.md), the contrast on each bond oscillates in the lowest nonconstant eigenspace of $M$, with independently chosen phases and directions. Write $r=\Omega h\sqrt{\mu_1}$, where $\mu_1$ is the smallest positive eigenvalue. At $h=.1$, $B=.95$ the maximum of $|c_j/c_0-1|$ over all 125 branches was as follows. The reference is the neutral branch.

| Cell length | Frozen | $r=8$ | $r=16$ | $r=32$ | $r=64$ |
|---|---:|---:|---:|---:|---:|
| 4 bonds | 3.933% | 555.6 ppm | 132.4 ppm | 32.72 ppm | 8.16 ppm |
| 8 bonds | 3.290% | 258.1 ppm | 61.8 ppm | 15.30 ppm | 3.82 ppm |
| 16 bonds | 1.697% | 183.1 ppm | 44.2 ppm | 10.96 ppm | 2.73 ppm |

Each row represents a single realization. Disconnecting the exchange graph leaves several independent means. On eight bonds the corresponding fast limit retained a gap of 2.096%. An independent evolution of 1,000 basis vectors in the four-bond cell reproduced the calculated coefficients within $8.7\times10^{-8}$ in speed units. With many internal frequencies the coefficients need not be periodic in time. A separate trajectory test (`../round1178/exchange/generic.csv`) then gave a relative energy-norm error of .111% at $r=64$ against the mean medium.

### A sharp exterior energy estimate

In scaled time $\sigma=t/h$ write the linear field state as $(u_\sigma,c\Delta u,hDu)$ with $c=\sqrt B$ and $\Delta=hG$. Its generator is the sum of the skew mean generator $A$ and a contrast $N$ mapping spatial differences to velocities. The primitive $K$ of $N$ starting at zero is uniformly $O(1/r)$ for bounded contrast amplitudes. This uses the frequency gap and the fixed number of internal modes. Because $NK=K^2=0$, substituting $\psi=(I+K)z$ gives exactly

$$
z_\sigma=(I-K)A(I+K)z.
$$

The error relative to $A$ remains $O(1/r)$ after multiplying states by a spatial exponential with exponent $\kappa$ per lattice site. Place edge states at bond midpoints. The upper bound on the Hermitian part of the weighted mean generator is $2c\sinh(\kappa/2)$. Given $\epsilon>0$, choose $\kappa>0$ small, then $r$ sufficiently large. Initial data to the left of zero obey

$$
\|\psi(t)\|_{x\ge R}\le C_\epsilon
\exp[-\kappa(R-(c+\epsilon)t)/h]\|\psi(0)\|.
$$

The [sharpness argument](../round1178/exchange/derivation.md) uses a right-moving neutral pulse followed for $\sqrt r$ lattice time units. The comparison error with the mean system vanishes on this scale, while a slower bound would exclude a finite fraction of the pulse. This establishes a sharp uniform exponential bound over launch scales. It permits early tails at fixed spacing. Direct trajectory agreement at fixed physical time by the same estimate requires the stronger condition $hr\to\infty$.

The frequency hierarchy matters. At $r=4\sqrt{.95}$ a resonance calculation (`../round1178/exchange/resonance.log`) gave a growth multiplier of 1.13183 per period for an alternating spatial mode at $h=.1$. The moving bonds can supply energy to a wave even though total energy is conserved.

## 3. What happens when the wave changes the medium?

Write $P$ for subtraction of the label mean on each bond. Completing the square in the energy at fixed mean gives the instantaneous center $Q=B-P(e^2)/2$ and the reduced spatial energy

$$
V_{\mathrm{spatial}}=\tfrac{B}{2}\|e\|^2-\tfrac18\|P(e^2)\|^2.
$$

The discarded terms are the constant mean energy and the energy of the fast variables relative to their center. Their rapid oscillations can persist. The slow stress is $Qe$. Extrapolating this quartic formula past the assumed stiffness range would be invalid.

For a fixed finite grid and bounded time, suppose the reduced solution exists and each component of its $Q$ exceeds .1 by more than the maximum free oscillation amplitude plus a positive margin. Then the slow field and velocity differ from the reduced solution by $O(\Omega^{-1})$. To see the cancellation, set $w=D^*p$. On the contrast space $q-Q=-M^{-1}\dot w/\Omega$. Integration by parts moves the derivative onto the slow strain in the velocity integral. The remaining slow error is bounded by the Lipschitz estimate on a bounded neighborhood. The [proof with cutoff control](../round1179/limit/report.md) bounds the fast oscillation about the moving center and closes this argument by continuation. The constants depend on the spatial grid.

### Direct nonlinear comparison

On 32 periodic spatial sites with $h=.1$ we initialized $X-1=.2\cos(2\pi j/32)\cos(2\pi x/5)$, where $j$ indexes physical position and $x$ is the first internal coordinate. Both momenta were zero. We compared the full evolution to the predicted stress and to fixed $q=.95$. The error is the largest joint displacement and velocity difference at 200 times through $t=2$, divided by the initial displacement norm in simulation units. Here the rate column uses $\Omega h$, without the internal frequency factor.

| Initial stiffness | Reduced at 16 | Reduced at 128 | Constant at 128 |
|---|---:|---:|---:|
| At the instantaneous center | .0000325 | .000000501 | .06267 |
| Random contrasts, seed 1181 | .00980 | .001081 | .06275 |
| Random contrasts, seed 1182 | .01027 | .001148 | .06275 |

The [matched-step runs](../round1181/feedback/report.md) resolve a numerical error in the first comparison, where a coarser time step for the controls masked the smallest differences. Halving the matched steps left the last two random errors at .001101 and .001162. Doubling a weak launch from .01 to .02 multiplied the discrepancy between the reduced and constant controls by 4.00057. The feedback survives increasing frequency and weakens with decreasing strain.

## 4. A counterexample on a strained background

With fixed endpoints take $X_j=(a+s jh)1$, $q=B$, $p=v=0$. This is an exact equilibrium. The internal force vanishes and the spatial stress is constant. Although $P(e^2)=0$ on the equilibrium itself, the derivative of the reduced stress there is

$$
\delta(Qe)=(BI-s^2P)\delta e.
$$

The uniform component retains squared principal speed $B$. Every contrast has squared principal speed $B-s^2$. At $B=.95$ and $s=.5$ the corresponding speeds are .97468 and .83666. These are characteristics of the reduced differential equations. The fixed-grid convergence proof alone cannot identify the front in a simultaneous continuum and fast-exchange limit.

Larger slopes can make the spatial contribution negative. The internal restoring force can still stabilize some finite-grid modes. In a four-interior-site Hessian test (`../round1179/limit/hessian.log`) at $h=.4$ the slope .5 had no negative squared frequencies. At slope 1.1 there were 434 at each of $\Omega=32,128,512$. The smallest squared frequency approached the reduced prediction of $-5.73636$, reaching $-5.73173$ at 512. All the microscopic stiffnesses were .95 at equilibrium.

## 5. When is a split unavoidable?

Consider a single bond with internal coordinates $z$ restricted to a fixed set of conserved quantities. Let its energy be

$$
E(e,z)=V(z)+\tfrac12\sum_i b_i(z)e_i^2 .
$$

Assume there is a stable interior stationary point in the independent fast coordinates at strain $s1$. Let $H$ be the positive definite Hessian there with respect to those coordinates. Differentiating the stationarity equation gives the relaxed stress derivative

$$
K=\mathrm{diag}(b)-CH^{-1}C^T,\qquad C=s\,\partial_z b.
$$

Suppose the sum of the stiffnesses is stationary under allowed changes of $z$. Then $C^T1=0$ and $K1=b$. For unit inertias a common positive principal speed would require $K=c^2I$, so every $b_i$ would have to equal $c^2$. This in turn requires $CH^{-1}C^T=0$, hence $C=0$. At nonzero strain, **any first-order response that redistributes stiffness while preserving its sum rules out a common relaxed speed** under these assumptions.

The argument concerns a stationary branch with all label directions accessible. It leaves open other kinetic energies, extra strain interactions and persistently moving fast states. [Independent numerical differentiation](../round1183/response/report.md) checked the stress derivative for seven types of response, including nonlinear response and cases where the sum can vary. The maximum spectral norm error was below $3.7\times10^{-10}$.

### Can a local strain interaction restore agreement?

Give each internal edge on a spatial bond a fast variable $z$ and momentum $p$. Choose the bond energy

$$
\tfrac B2\|e\|^2+\tfrac12\|z+D(e^2)/2\|^2+\tfrac12\|p\|^2 .
$$

The oscillators evolve by Hamilton's equations multiplied by a common rate. Each edge needs only its two endpoint strains. Relaxing the square leaves precisely the mean elastic energy. Expanding the square explains the cancellation. The additional quartic term $\|D(e^2)\|^2/8$ compensates the change in stress from the edge variables. Multiplying that term by $\kappa$ instead gives the relaxed derivative $BI+(\kappa-1)s^2M$ at equal strain. The coefficient matters even at arbitrarily fast response.

In a five-label dynamical check (`../round1183/response/edge.log`) with freely oscillating initial contrasts, the maximum velocity error relative to the constant medium at rate 512 was .000547 with the square intact and .028735 after removing its quartic term. The cancellation is possible with local interactions. The chosen coefficient and common $B$ remain microscopic assumptions.

The cancellation has a further limit. In the [linear principal system](../round1188/front/report.md) about equal slope .5, consider a spatial Fourier mode with $d=2\sin(k/2)$ and internal eigenvalue $\mu$. Put $a=.25\mu$ and $R=\Omega h$. The two squared frequencies in lattice time are the roots of

$$
x^2-[R^2+(B+a)d^2]x+BR^2d^2=0.
$$

The acoustic branch has slope $\sqrt B$ at zero wave number. At $R=.1$ and $\mu=.9045085$, a packet on the upper branch traveled at 1.06019 against the acoustic .97468. This calculation isolates the spatial and oscillator terms, omitting the lower-order on-site Hessian. It holds the exchange rate relative to grid crossing fixed. The fast-exchange bound in Section 2 concerns a different model and a diverging rate ratio.

### Can fast motion suppress the response at finite energy?

A different [canonical oscillator test](../round1184/canonical/report.md) uses energy $E_f=\Omega(q^2+p^2)/2$ and a linear readout $\alpha q$ for stiffness variation before subtraction of the label mean. Its static susceptibility is $\chi=\alpha^2/\Omega$. A free oscillation with readout amplitude $a$ satisfies $\chi E_f=a^2/2$. Holding $a$ fixed while sending $\chi$ to zero therefore requires diverging stored energy.

A bounded readout can change this conclusion. Take $a q/\sqrt{q^2+p^2+2/\Omega^2}$. At positive oscillator energy bounded away from zero it approaches a function of the rotation angle. In this regime the angular velocity is $\Omega+O(1)$ and the amplitude correction is $O(1/\Omega)$. Integrating over the rapid oscillations again recovers the constant medium over bounded times on a fixed grid. At rate 512 the measured maximum velocity error was .001368 with initial energy .5 per oscillator. The corresponding linear readout scaled to keep finite energy and finite contrast gave .109582.

This construction requires a frequency-dependent regularization and enough oscillator energy throughout the evolution. The projection onto contrasts also acts across the entire internal label set. These are additional model choices. Both examples recover a common slow equation under specified conditions. Neither proves a common front for the nonlinear microscopic dynamics.

## 6. Which direction carries the fastest signal?

In the compensated edge system, give each spatial axis its own edge oscillators and take a common affine slope $s$ on each of $n$ axes. Write $d_i=2\sin(k_i/2)$ and $D^2=\sum_i d_i^2$. Only one linear combination of the edge variables couples to the field in each internal mode. The others have constant frequency. Replacing $d$ by $D$ in the preceding polynomial therefore gives the two dispersive frequencies $W(D,R)$, with $R=\Omega h$.

The [group speed calculation](../round1190/diagonal/report.md) gives

$$
\|\nabla_k W\|^2=(\partial_D W)^2
\left(1-\frac{\sum_i d_i^4}{4D^2}\right)
\leq(\partial_D W)^2\left(1-\frac{D^2}{4n}\right).
$$

Equality holds for equal absolute wave numbers. Homogeneity in $D,R$ then reduces the maximum to the one-dimensional calculation at $R/\sqrt n$. A test along the axes can miss the fastest signal. At $s=.5$, $R=.5$ and $B=.95$, every axial wave has speed at most .97468. A diagonal branch reaches 1.00471. Two localized packets on a $192^3$ grid traveled at .99819 and 1.00084.

The slope in that example has magnitude $\sqrt3/2$. We also [fixed its magnitude at .5](../round1191/oblique/report.md) and varied its direction. The following intervals bound the critical $R$ below which some branch outruns $\sqrt B$. The bounds use rational arithmetic and polynomial subdivision. Results within a bracket are unresolved at the precision shown.

| Background slope | Wave directions | Critical rate bracket |
|---|---|---|
| Along one axis, magnitude .5 | Axial | .37828251 to .378283 |
| Equal components, magnitude .5 | All | .35063089 to .350631 |
| Any orientation, magnitude .5 | All | .44575389 to .44575390 |
| .5 on each axis | All | .65520454 to .65520455 |

At fixed total slope the largest critical rate occurs for strain concentrated on one axis and a wave traveling obliquely. Thus a finite rate suffices for this linear problem at a given strain bound. No dimension-independent or strain-independent numerical rate follows.

### From group velocity to an energy bound

For the constant-coefficient principal system write the evolution of its energy variables in Fourier space as $i\partial_\tau W=H(k)W$ with $\tau=t/h$. The matrix is Hermitian for real $k$. Let $V$ be the supremum of group speeds. At a repeated frequency take the directional derivative compressed to its eigenspace. Continuing to $k+i\eta n$ for a unit vector $n$ gives imaginary parts bounded by $\eta(V+o(1))$ uniformly as $\eta$ decreases to zero. Indeed a sequence of normalized eigenvectors has limit points in the real eigenspaces. Their expectation of the directional derivative gives the corresponding first-order bound.

In a unitary triangularization the strictly upper entries are $O(\eta)$ because the anti-Hermitian part has this size. They cost a fixed polynomial in $\eta\tau$, absorbed in arbitrarily small speed slack. The [exponential estimate](../round1192/exterior/report.md) follows by spatial weighting. Conversely, packets on a smooth branch patch with speed above any smaller candidate carry a positive fraction of energy outside its cone. Their initial data can be truncated in energy norm. This proves sharpness with arbitrarily small slack, allowing microscopic tails.

The [internal restoring force](../round1193/affine/report.md) can also be retained. On the affine equilibrium $X_j=(a+h\,s\cdot j)1$, add the energy variable $h(a+h\,s\cdot j)M^{1/2}u_j$ for field perturbation $u$. Its coupling to velocity is skew and of order $h$ on every bounded physical region. Over fixed physical time, the weighted estimate changes by a bounded factor there. Truncating the multiplier well beyond the cone gives an exponentially small error by unitarity and exterior decay. For the lower bound, a smooth principal packet supported away from zero frequency has bounded displacement norm and second spatial moment norm growing at most quadratically in lattice time. The omitted acceleration thus costs $O(h^2)$ in lattice units and $O(h)$ after integration.

In the one-dimensional example at $R=.1$, halving $h$ from 1/64 through 1/1024 reduced the trajectory error from .09627 to .00600 at physical time two. The finest packet retained 99.82% of its energy beyond $\sqrt B\,t+.04$. This extension assumes an exact affine background, compact initial energy support in a common bounded region for the theorem and bounded physical observation times. The perturbations may depend on the grid. It gives no bound for finite nonlinear disturbances.

## 7. Does the result survive motion of the background?

Let every label have the same time-dependent value $a_j$ at a given site and set all internal edge coordinates and momenta to zero. These data give an exact solution when $a$ solves the spatial wave equation with squared speed $B$. The strain $s_i=\Delta_i a/h$ can then vary with both time and position.

For this family the [linear estimate extends](../round1197/variable/report.md) to bounded backgrounds with bounded strains, bounded physical time derivatives of strain and neighbor strain differences of order $h$. The sharp uniform exterior speed over all launch locations and times is the supremum of the principal speeds obtained by holding each limiting local strain fixed. One source need not reach that speed.

The proof includes $hu$ in the energy state to track displacement $u$. Over a fixed number of lattice steps, a spatial window of $N$ cells incurs errors of order $Nh$ from changing coefficients and $1/N$ from the window boundaries. Choose the number of steps large enough to absorb the fixed prefactor of the exponential estimate, then $N$ large, then $h$ small. This gives an upper bound on successive windows. For sharpness a packet concentrated in position and wave number stays close to its original frequency subspace for a sufficiently short physical time. Its mean displacement and second moment give a positive fraction outside any proposed slower cone.

The support convention matters. On the spatially constant background $a(t)=t$, an initially constant displacement on a plateau with zero velocity can carry zero quadratic energy in the interior at time zero. The changing site potential subsequently assigns it energy throughout the plateau. Measuring distance only from cells with nonzero initial energy would incorrectly suggest instantaneous transport. Including the initial displacement support avoids this ambiguity.

### A diagonal packet on a traveling wave

An [independent plane reduction](../round1199/wave/report.md) follows a packet through an exact traveling sinusoid of amplitude .5 and mean 1.5. The strain reaches .5 on each axis. At $R=.5$ its energy centroid traveled at 1.00479 through physical time one, close to the geometric ray prediction 1.00463. At $R=.8$ the same carrier on the upper branch gave .88219 against .88226. Both comparisons use the full internal site force.

For a [nonlinear check](../round1200/nonlinear/report.md), we used fields depending on the sum of the first two internal coordinates modulo five. Both graph steps increment this label, so all five resulting components evolve in a closed subsystem. We checked a smaller grid against a separate implementation with all 125 labels. We launched a compact packet along the spatial diagonal on 8,192 planes, allowing 31 planes on either side for its initial support. We measured the fraction of the final squared disturbance farther from this interval than $\sqrt B\,t+.005$ at $t=1$. This quantity sums squared differences of velocity, gradient, edge and site energy variables between the two solutions. It need not be conserved.

| Launch strain scale | Fraction beyond at $R=.5$ | Fraction beyond at $R=.8$ |
|---|---:|---:|
| Linearized | .85916 | $1.77\times10^{-12}$ |
| .001 | .85917 | $3.74\times10^{-12}$ |
| .02 | .85930 | $7.89\times10^{-10}$ |
| .1 | .58120 | $1.99\times10^{-8}$ |

Halving the final time step changed the largest-amplitude result at $R=.5$ by .00123. Counting only field velocity and gradients gave .60824. The launch width is fixed in lattice cells, so the initial disturbance per unit transverse area decreases with spacing. The example supplies evidence for finite gradients at this resolution. It leaves a nonlinear bound for fixed-energy launches open.

### Can the medium amplify a signal even when its speed is bounded?

A separate [standing-wave experiment](../round1198/parametric/report.md) found amplification by a factor of 1.08254 per background period for a mode dominated by the edge oscillators, despite a rate above the critical value for the tested strains. That resonance occurred at twelve sites per wavelength. At 24 and 48 sites the growth dropped below numerical resolution. A different low-frequency mode retained a multiplier of 1.07772 at 64 sites. These periodic linear tests distinguish growth from transport. They do not model depletion of the background by the amplified wave.

## 8. Which waves approach the original field equation?

A smooth material wave and a packet whose carrier wavelength shrinks with the lattice spacing can probe different limits of the same model. For the compensated edge system let $g=GX$ and $F(g)=D(g^2)/2$. On a periodic domain of one to three spatial dimensions, start from samples of a smooth solution of

$$
u_{tt}=B\Delta u-u M(u^2)/2.
$$

Set $z=-F(g)$ and $p=0$ on every bond at launch. Suppose the continuum solution has bounded derivatives through order six over the fixed interval. For any fixed positive $R=\Omega h$, the [nonlinear comparison](../round1201/slow/report.md) gives errors of order $h^2$ in displacement, velocity and strain in the discrete volume-weighted norm. The comparison strain is the forward difference of the sampled solution. The time variable is continuous in this statement.

The main cancellation uses $y=z+F(g)$ as the fast coordinate. Its derivative contains $F'(g)Gv$. In the squared difference of energy variables, this cancels the work of the corresponding stress against the velocity difference. One remaining spatial difference can cost a factor $1/h$ but is multiplied by a reference oscillation of order $h$. Correcting the reference velocity by a term of order $h^2$ accounts for that oscillation. Thus a material wave can approach the original continuum equation even when the fastest microscopic signal travels faster than $\sqrt B$.

Free initial bond oscillations of fixed amplitude can violate this conclusion. At $R=.5$ a periodic perturbation (`../round1201/slow/nonlinear.log`) to a spatially uniform oscillating background grew from an initial norm of $1.17\times10^{-12}$ to approximately .001 at a fixed observation time. These are specially chosen seeds near a resonance. They rule out uniform stability for all such preparations.

For a smooth Lorentz transform of a rest solution, elapsed rest time on the boosted center advances by $\sqrt{1-v^2/B}$ per laboratory time. The convergence argument transfers this behavior to a continuous phase reading on a fixed time span if the signal stays away from zero and calibration remains regular. It prescribes the transformed initial data. Whether a freely formed object acquires the required state is a separate question.

## 9. Two clocks on the evolving lattice

The [two-clock experiment](../round1203/tilt/report.md) uses the five-label cycle embedded in the 125-label graph. On a periodic line of length 320 take $B=.95$, $\Omega h=.8$, $v=\sqrt{B/5}$ and $\gamma=\sqrt{1.25}$. At rest each packet is a Gaussian perturbation of the unit vacuum with width 12 and amplitude .00920815. The two internal modes have $m_k^2=(1-\cos(2\pi k/5))/4$ for $k=1,2$. Evolve them separately.

For each nonlinear rest solution $U$, prepare the moving packet at laboratory time zero by evaluating

$$
X(x,0)=U(\gamma x,-\gamma vx/B),\qquad
X_t(x,0)=\gamma(U_t-vU_x)(\gamma x,-\gamma vx/B).
$$

The rigid control contracts and advects the envelope and transforms the carrier as if the resting shape were constant. Both launches start with equilibrated bonds. At $x=vt$ invert each mode's rest phase calibration to infer its age. Divide the difference in elapsed ages by the proper duration of the interval. The table gives the largest absolute difference (`../round1203/tilt/pairs.csv`) in parts per million across 45,753 overlapping intervals with proper duration at least 20, sampled every .125 through laboratory time 60.

| Grid spacing | Evolving rest solution | Rigid shape |
|---:|---:|---:|
| 1/2 | 238.58 | 2263.88 |
| 1/4 | 59.33 | 2123.35 |
| 1/8 | 14.85 | 2088.23 |
| 1/16 | 3.75 | 2079.45 |
| 1/32 | .97 | 2077.25 |

We added the finest grid after examining the first four. Its two individual peak errors relative to proper time were .948 and 1.740 ppm for the evolving preparation. Changing the calibration interpolation shifted interval rates by up to .040 ppm. Halving the time step at spacing 1/8 changed rates by less than .00010 ppm.

A [separate calculation](../round1202/edgeclock/report.md) reproduces most of the first rigid clock's residual with a free dispersing packet. For the evolving preparation, the leading spatial discretization term $Bh^2 U_{xxxx}/12$ accounts for most of the remaining error. Removing the extra bond stress at the finest spacing changed individual interval rates by at most .000105 ppm. These weak, smooth waves barely sample the additional dynamics.

## 10. Local corrections and acceleration from rest

The [local launch experiment](../round1206/local/report.md) approximates the tilted solution using only the envelope, its derivatives, the carrier mass and prescribed motion. Correcting the envelope curvature in the initial velocities of both moving and resting packets reduced the largest [pair difference](../round1207/pair/report.md) from 2077 to 383 ppm. A derivative expansion preserving the original rest calibration gave 371 ppm. At four times the amplitude, including [nonlinear site evolution](../round1208/site/report.md) in this expansion reduced a 932 ppm discrepancy to 478 ppm. The narrowest packet still failed.

Over [three times the duration](../round1210/transfer/report.md), the two original corrected preparations both passed a 500 ppm individual and pair test at speeds .2 and .447 times $\sqrt B$. Both failed at .7 and .85. A separate higher-order calculation of the limiting equation preserved these decisions.

### Two phase readings in a single field

In the [acceleration test](../round1211/together/report.md), initialize both harmonics at rest in the same field with the width and amplitude of Section 9. Calibrate each phase in an independent stationary run containing both modes. Multiply the internal potential by $a=1-g$ or $a=(1-g/2)^2$, with

$$
g(x,t)=\frac{x}{128}\exp[-x^2/(2\cdot96^2)]\sin^2(\pi t/128)
$$

for the first 128 time units and zero thereafter. Taper the spatial profile to zero between absolute positions 240 and 288. The pulse supplies momentum without prescribing the moving waveform or velocity. We use the full energy centroid for both readings. The reference age is the sum of $\sqrt{\Delta t^2-\Delta x^2/B}$ along its sampled path.

For the first profile at spacing 1/16 the measured speed after release was $.22632\sqrt B$. During the next 80 time units the path predicted 77.92431 and the phases indicated 77.92036 and 77.91906. Over all 17,955 sampled intervals of at least 32 proper units, the largest individual errors were 172.6 and 142.8 ppm. The largest pair difference was 102.2 ppm. The squared profile gave 76.3, 40.8 and 50.4 ppm respectively. The finest grid was an extension. An independent integrator (`../round1212/independent/audit.csv`) reproduced the original test at coarser spacings.

Extending observation to time 360 retained agreement within 500 ppm on all 318,003 eligible post-release intervals for both profiles. A detector moving uniformly from the release point at $BP/E$, with $P$ the measured field momentum and $E$ the energy at release, also passed. Tracking squared displacement gave pair errors above 1800 ppm. By time 360 the minimum fraction of energy inside radius 24 along the energy path was only .575 and .594 respectively. The two oscillations interact and spread. The results also depend on the minimum interval length and the use of measured rest phases.

During the pulse the path prediction alone incurred discrepancies reaching 14,174 ppm. The factor $a$ multiplies the small-amplitude squared frequencies. In a subsequent exploratory test (`../round1211/together/whole.csv`) we multiplied the proper time increment by $\sqrt a$ evaluated along the path. Across the full record including acceleration, each profile then gave individual errors below 360 ppm over intervals spanning at least 32 corrected units. This response depends on the assumed coupling of both modes to a prescribed potential.

### Which assumptions matter?

[Delaying the pulse](../round1213/delay/report.md) by 32 or 64 time units and reversing its direction preserved the original pass decisions. A [local detector](../round1216/field/report.md) estimated the group velocity from the ratio of spatial to temporal phase changes multiplied by $B$. Its steering inputs arrived four time units late. It passed both pulses through time 360 on the same intervals as the energy detector, without using the total energy or supplied force profile. It still requires synchronized readings, spatial interpolation, a velocity estimator and a stationary reference.

[Two independent linear waves](../round1215/linear/report.md) passed both drives. This observation rules out a need for nonlinear binding to explain this particular test. With the usual drive and width 12, the linear pair difference peaked at 74 ppm through time 360 at spacing 1/8. Dispersion and the initial balance of positive and negative temporal frequencies influence the result.

The [coupling test](../round1214/coupling/report.md) retained cyclic symmetry. Write $U_s=\sum_j(X_j^2-X_{j+s}^2)^2/64$. Replace $(1-g)U_1$ by $U_1-g[(1-\eta)U_1+\eta U_2]$. The two-step difference swaps the first and second harmonic eigenvalues. At $\eta=.7$ the measured speed changed from $.22630\sqrt B$ to $.22566\sqrt B$ while the maximum post-release pair difference rose from 103 to 9408 ppm. [Separate phase-guided paths](../round1217/split/report.md) failed to restore general agreement. The common response of the two frequencies to a changing background is an important part of the construction.

We also [changed the clock itself](../round1218/central/report.md). Replace the second harmonic by a mode proportional to $\exp(2\pi i z/5)$ times the lowest eigenvector of the internal difference operator in that sector. The commutator of the arithmetic generators multiplies this mode by a fifth root of unity while preserving the first harmonic. The resulting 25-component evolution lifts exactly to the 125 labels. Over 80 post-release units the two phases gave 77.95437 and 77.95390 against a prediction of 77.96236. Only 57.6% of the energy remained within radius 24 at the end of the interval. A mode can be sensitive to a commutator without its timing alone identifying the graph.

## 11. Acceleration from an initial wave of the same field

Can the forcing come from the field equations? An aligned profile $X_j=\rho(t-x/c)$ has zero internal potential and solves the smooth equation for $c=\sqrt B$. A small perturbation $q$ in any internal eigenmode of squared frequency $m^2$ obeys

$$
4q_{uv}+m^2\rho(u)^2q=0,\qquad u=t-x/c,\quad v=t+x/c.
$$

Set $U'(u)=\rho(u)^2$ and choose $U=u$ ahead of the pulse. Then $4q_{Uv}+m^2q=0$. Given a free solution, evaluate it at $T=(U+v)/2$ and $X=c(v-U)/2$. This reproduces the whole linear waveform for compatible initial data. Along $X=0$,

$$
T=t+x/c,\qquad \frac{dx}{dt}=c\frac{\rho^2-1}{\rho^2+1},\qquad dT=\rho\sqrt{1-(dx/dt)^2/B}\,dt.
$$

The same change of coordinates makes the metric $\rho^2 du\,dv$ flat. It needs one spatial dimension, a positive profile depending on one traveling coordinate, a common kinetic law and a common dependence of squared frequencies on $\rho^2$. [Independent linear evolution](../round1220/null/report.md) checks both central and off-center predictions. The coordinate change gives no general nonlinear identity.

For a [single transition](../round1219/wave/report.md) ending at $\rho=1.25$ the predicted final speed is $.21951c$. With both clock amplitudes reduced sixteenfold, the measured energy speed after subtracting the common component was $.22152c$. During the last 72 time units the clocks read 87.81014 and 87.81039 against 87.80488. At full amplitude the largest interval discrepancy reached 2.21%. The packet also changed the local background. A subsequent comparison matching the integrated field magnitudes in the moving and resting runs reduced the worst discrepancy to 757 ppm.

### A pulse that returns the background to unity

After a compact pulse passes, $U=u+\Delta$ with $\Delta=\int(\rho^2-1)\,du$. The predicted center lies at $x=c\Delta/2$ and its time differs from laboratory time by $\Delta/2$. Two [pulse shapes with equal integrals](../round1221/memory/report.md) produced nearly equal offsets. The table shows the quintic pulse at time 240, spacing 1/8. The extremum refers to the incident background.

| Extremum | Amplitude scale | Prediction | First offset | Second offset |
|---:|---:|---:|---:|---:|
| .8 | 1/16 | −6.05176 | −6.05276 | −6.05317 |
| 1.25 | 1/16 | 9.01173 | 9.01403 | 9.01409 |
| .8 | 1 | −6.05176 | −6.40146 | −6.40936 |
| 1.25 | 1 | 9.01173 | 9.67324 | 9.67692 |

In the last row the two clocks agreed within 42 ppm on all tested intervals from time 200 through 256 while each missed the predicted rate by over 3200 ppm on some intervals. Agreement between readings alone cannot establish the proposed time law.

### Timing and arithmetic in the same field

In the [25-component reduction](../round1223/combined/report.md), one phase is unchanged by the commutator of the generators. The other advances by a fifth of a cycle under that operation. At one-sixteenth amplitude and spacing 1/8, the positive quintic pulse produced offsets of 9.012818 and 9.012827. The negative pulse gave −6.052355 for both. The largest individual timing discrepancy across both records was 29.48 ppm. By time 256 less than half the nonconstant energy remained within radius 24. A free dispersive calculation reproduced that spreading. The [active graph test](../round1226/joint/report.md) used copies of these pulsed clocks at spacing 1/4. It recovered the hidden interactions even though a commuting graph also passed the weak timing test.

At full amplitude each phase missed every post-pulse interval in both tests. Matching the integrated measured mean field to its counterpart in the resting simulation reduced the worst individual discrepancy over each complete record to below 242 ppm. This is an exploratory comparison using two measured backgrounds. It does not change the failed prediction based on the incident pulse alone.

For the five-label transition, a [perturbation calculation](../round1224/forecast/report.md) separates two sources of error. After the coordinate change the quadratic and cubic perturbation forces acquire factors $1/\rho$ and $1/\rho^2$. Feedback through the mean field explains most of the common drift. Mixing of the oscillations explains most of the difference. Reversing the signs of the initialized oscillations tests the odd and even terms separately. The approximation loses quantitative accuracy at full amplitude.

### What if two waves arrive together?

In a [collision test](../round1222/collision/protocol.md), put $\rho=1+\delta[Z(u)+Z(v)]$ with two identical incoming profiles. Compare a prescribed coefficient $\rho_*=\sqrt{1+2\delta Z(u)}\sqrt{1+2\delta Z(v)}$. At the fixed center $u=v$ both give the same background at every time. Only the latter has the separable form allowing independent redefinitions of the two traveling coordinates.

At $\delta=.2$ the linear measurements (`../round1222/collision/scores.csv`) at spacing 1/16 gave peak individual discrepancies of 3492 and 2367 ppm relative to the integrated central field for the additive collision. Both fell below .2 ppm for the prescribed separable control. At laboratory time 240 the additive readings exceeded the central prediction by .32017 and .23001 units. The off-center field affects the extended clock even when the detector sits at rest. The separable control is imposed and generally fails to solve the aligned field equation.

A [scale test](../round1225/slow/report.md) increased pulse durations and lengths by a factor of 16 and the initial clock width by four. For the positive collision, the first peak fell to 206 ppm. For the opposite sign it fell from 11,244 to 1,881 ppm. With negative pulses the pair difference fell to 324 ppm even as the two individual errors exceeded 1,600 ppm. We find no common accuracy guarantee for extended packets.

## 12. Can two rhythms stay localized and track a changing scalar field?

The [one-dimensional focused launch](../round1234/compact/report.md) uses a single preparation for either pulse sign. The detector steers from delayed local field and velocity measurements. All [16 held-out cases](../round1237/holdout/report.md) across four pulse shapes, two signs and two meshes passed. At least 80.46% of both launch and current nonneutral energy remained inside radius 24 at all recorded times through 256. The worst rate error was 278.3 ppm against the incident scalar path integral. A slower phase-only detector failed on every double pulse. Timing therefore depends on the measurement procedure even in this favorable geometry.

### Free dispersion and nonlinear concentration in three dimensions

We now assume the smooth equation

$$
X_{tt}=B\Delta X-\tfrac12 X M(X^2),\qquad B=.95,
$$

with the same 25-label invariant sector as in Section 11. The product is componentwise. This calculation assumes spatial isotropy and a shared kinetic term. The dynamic stiffness variables of Section 1 are absent. Linearization at unity gives Klein–Gordon masses .415627 and .359436 for the ordinary and central modes. The [free continuum bound](../round1233/ball/report.md) limits the mean energy fraction in a stationary ball of radius 24 at times 0, 256 and 512 to .496861 for any fixed mixture of the two masses. The [moving version](../round1239/moving/report.md) forces a fraction below half at one of 0, 384 and 768 for any ball moving at most at half the wave speed. These bounds allow arbitrary angular structure, both frequency signs and unlimited bandwidth.

[Radial integration](../round1242/binding/report.md) of the nonlinear equations gives a different outcome. We evolve $u=r(X-1)$ with regular origin and an outer boundary beyond the continuum domain of dependence of the core. The density used for the clock subtracts the kinetic and gradient energies of the label mean and keeps the entire potential. At $h=.5$, a Gaussian of width 16 and initial amplitude .08 per mode retained at least 77.30% of the current nonneutral energy inside radius 24 through 3072. The [weak-field envelope preparation](../round1240/ground/report.md) retained at least 53.24%. These are sampled minima in spherical symmetry. The matched linear runs were already below 1% by 768.

The [independent implementation](../round1243/audit/report.md) confirms combined retention through 768. The central mode alone in the envelope run dipped to 47.9% of its own initial quadratic energy. A static prescribed mass depression also retains waves, so concentration alone does not identify the binding mechanism. Finite-energy tapering of the incoming background far outside the observation region left the local response unchanged to numerical precision.

A [release experiment](../round1247/release/report.md) separates the prepared mass depression from the response of the mean field. Write $X=\rho+y$ with $\rho$ the label mean and $\langle y\rangle=0$. The reduced potential $\rho^2\langle y,My\rangle/2$ gives

$$
y_{tt}=B\Delta y-\rho^2 My,\qquad
\rho_{tt}=B\Delta\rho-\rho\langle y,My\rangle.
$$

The initial mean is identical in the fixed, released and responding cases. Holding it fixed retained at least 76.71% of the Gaussian launch nonneutral energy through 768. Evolving it freely by removing its source reduced that minimum to .63%. Restoring the displayed source recovered 77.51%. The corresponding envelope values were 80.00%, .57% and 60.39% at $h=.5$. These are finite-time minima with the launch denominator. The reduced interaction suffices to maintain concentration for these initial states. This mechanism uses the quadratic form and requires no noncommuting labels.

### What the detector measures

At the first radial site let $q$ be the complex projection on one mode and $m$ its vacuum mass. Invert the unwrapped negative phase against a matched undriven record. For an additional local readout use

$$
q_+=(q+i\dot q/m)/2.
$$

This suppresses the opposite rotation for a nearly monochromatic mode. On the fine grid with recording every .125, the raw ordinary projection first failed the amplitude or phase criterion at 1629.75 for the Gaussian and 2660.125 for the envelope. Both filtered readings remained monotone with amplitude above 5% of launch through 3072. This checks readability independently of timing accuracy.

The [commuting control](../round1245/splitting/report.md) changes the eigenvectors of the internal operator while keeping all 25 eigenvalues. For the Gaussian, the peak smoothed share of opposite rotation (`../round1245/splitting/measurements.csv`) at $h=.5$ falls from .70676 to .00234. The diagnostic compares the two demodulated ordinary quadratures. It is a local signal ratio, not an energy fraction. This control uses a signed convolution and changes the mode shapes. It shows that the eigenvalue list alone fails to determine nonlinear clock behavior. It cannot isolate noncommutativity as the unique cause.

### A scalar cycle with no change of initial clock state

For an incoming spherical disturbance let the empty central background be

$$
1+b\left[S((t-112)/d)-S((t-368)/d)\right],
$$

where $S(x)=10x^3-15x^4+6x^5$ on $[0,1]$, extended by zero and one, and $b=\pm .02$. The incident field changes no initial clock data near the origin. The integral of this background predicts a final age shift $256b=\pm5.12$ for any tested ramp duration $d$. This target describes the externally incident scalar. The evolving clock itself perturbs the local field. Even in a homogeneous vacuum the [exact dilation law](../round1241/scalar/report.md) compares matched rescaled initial states, a different intervention.

The single-change envelope experiment passed the 500 ppm criterion on the plateau. In the [complete cycle](../round1244/cycle/report.md) with $d=96$, the envelope passed on each transition and the intervening plateau separately. The largest discrepancy appeared after return. The table gives worst absolute rate errors in ppm rounded upward across both signs and all tested meshes. Each entry includes both individual errors and their difference over intervals of predicted duration at least 32 within the specified window.

| Preparation | 112–208 | 224–352 | 368–464 | 480–768 |
|---|---:|---:|---:|---:|
| Envelope | 239 | 384 | 402 | 681 |
| Gaussian | 250 | 519 | 622 | 645 |

The [duration sweep](../round1246/adiabatic/report.md) tested 24, 48, 96, 144, 192 and 224 on three grids with both launch shapes and signs. The 96-unit case repeats the earlier test. At each duration we evaluated the interval from 16 to 304 units after the return. All 72 records contained a rate discrepancy exceeding 500 ppm. The smallest record maximum was 548 ppm. All retained over half the nonneutral energy on both normalizations. Slower ramps reduced the envelope’s worst final age error on the finest grid from .1233 to .0257, while the Gaussian error reached a minimum at an intermediate duration. This finite sweep gives no asymptotic conclusion.

The [feedback-only return test](../round1248/feedbackclock/report.md) uses the reduced scalar source above, with the same shell and $d=96$. Both preparations remained readable and retained over half their nonneutral energy. Across signs and three discretizations, the largest post-return errors were 515.48 ppm for the envelope and 635.81 ppm for the Gaussian. None of the twelve driven records met both the rate and final-age criteria. The positive envelope pulse at $h=.5$ illustrates why the distinction matters. Its worst rate error was 489.26 ppm, yet the ordinary age missed the target by .07435 units against a tolerance of .05. The higher-order interactions among internal modes are unnecessary for this residual.

### Does starting in equilibrium eliminate the discrepancy?

The reduced feedback equations admit circular rotations with stationary radial envelopes $A_j$ and a static mean $\rho$. For each of the ordinary and central modes, use a complex vector of unit mean square modulus, with orthogonal real and imaginary parts of squared norm one half. The stationary equations are

$$
B\Delta\rho=\tfrac12\rho\sum_j m_j^2 A_j^2,\qquad
-B\Delta A_j + m_j^2\rho^2 A_j=\omega_j^2 A_j.
$$

The [boundary value calculation](../round1249/exact/report.md) fixes each radial squared amplitude integral to the value of the earlier envelope launch. With vacuum one the frequencies are .392273 and .341079. The stationary state places 73.68% of the nonneutral energy inside radius 24. The full equations have additional couplings, so stationarity need not transfer.

The [matched test](../round1251/stationary/report.md) and [six durations](../round1252/ramps/report.md) use this new profile. The reduced model passed all 36 combinations of duration, sign and resolution through 304 units after return. The original potential passed none with the identical preparation. In the reduced system, [extending the standard 96-unit ramp test](../round1253/late/report.md) to time 3072 reveals failures for both signs. With spacing .25 the negative case first violates the rate limit at 1181.5, long after the scalar returns at 464. Both modes together retain over 70% of the initial nonneutral energy. Equilibrium preparation delays the first rate failure.

### A prediction for two successive disturbances

A [linear response calculation](../round1250/susceptibility/report.md) at this equilibrium predicts a slow oscillation with period near 720. Let $F(t)$ be the incident unit cycle with a 96-unit rise and fall. Replace $bF(t)$ by $b[F(t)+F(t-L)]/2$. At first order a response component of angular frequency $\Omega$ is multiplied by

$$
e^{-i\Omega L/2}\cos(\Omega L/2).
$$

A delay of 360 should suppress that component, whereas 720 should restore it. Both schedules and the single pulse have the same predicted final age shift of $\pm5.12$. The delays were selected in the reduced model before simulating the two delayed schedules.

The [reduced-model experiment](../round1254/echo/report.md) tests the prediction using half the difference of opposite-sign residuals. On 32-unit intervals from 1200 to 3072, the predicted peak ordinary error with delay 360 was 74.70 ppm and the measured value was 74.72 ppm at spacing .25. The corresponding pair errors were 167.35 and 167.26 ppm. This comparison excludes effects shared by both signs. The original coarser linear calculation was sensitive to division by a small radial tail. The report retains the failed prediction and a cutoff check.

The table uses actual signs separately, taking the maximum across both signs, both rhythms and their difference. Each entry uses every sampled interval of predicted duration at least 32 over the entire record through 3072. The [full transfer](../round1255/nativeecho/report.md) retains the original 25-label interaction and the initial data from the reduction. No delay was adjusted using the full runs.

| Delay | Reduced, h=.25 | Full, h=.5 | Full, h=1 |
|---|---:|---:|---:|
| 0 | 594.31 ppm | 696.42 ppm | 706.95 ppm |
| 360 | 218.45 ppm | 283.81 ppm | 284.49 ppm |
| 720 | 511.00 ppm | 605.48 ppm | 611.14 ppm |

With delay 360, both signs in the full model also kept the absolute age error below .01758 throughout and retained over 66.5% of launch nonneutral energy within radius 24. Raw ordinary phase eventually failed even in the undisturbed reference. The successful detector needs local field velocity and a matched rest calibration. The controlled comparison establishes sensitivity to the history of the field. Three spacings cannot establish an optimal delay or a universal clock law.

### Can the same incoming field work across preparations?

Changing the [relative strengths of the two rhythms](../round1256/composition/report.md) exposed a weakness in testing clocks individually. With delay 360, two ordinary readings each passed against predicted time yet differed by 598 ppm on one interval. Changing [both strengths together](../round1259/scale/report.md) shifted the preferred delay. A [linear calculation](../round1257/predict/report.md) selected 510 and 266 for scales .8 and 1.2 by minimizing the late ordinary RMS error odd in the incident sign. Neither delay worked across all three scales.

We combined both delays by summing four quarter-strength copies starting at 0, 266, 510 and 776. The two cosine factors multiply in linear response. This [common input](../round1260/shared/report.md) was applied in separate full-model simulations. The table covers six calibrated readings at three scales, both signs and all eligible intervals through 3072 at h=.5. The last column gives the largest accumulated difference between two readings at any sampled time.

| Pulse starts | Worst individual rate error | Worst pair rate error | Maximum pair age difference |
|---|---:|---:|---:|
| 0, 360 | 571 ppm | 767 ppm | .09741 |
| 0, 266, 510, 776 | 330 ppm | 475 ppm | .04077 |
| 0, 259, 517, 776 | 353 ppm | 483 ppm | .04810 |
| 0, 100, 676, 776 | 1338 ppm | 1306 ppm | .20073 |

Keeping the second schedule fixed, we [added two preparations](../round1261/transfer/report.md) with squared-amplitude ratios 2 to 1 and 1 to 2 at the baseline total. All ten readings and 45 pairs passed at h=1 and .5. The [last two schedules](../round1262/control/report.md) match the four-pulse duration and area. Nearly even spacing also worked. Clustering failed, although overlap also increased the peak forcing. The experiment demonstrates a shared response under selected inputs. It leaves open whether different species can agree without intervention. In a [separate reduction](../round1258/distinct/report.md), replacing the second species already defeated the 360-unit delay.

## 13. Can we predict clock drift under an unfamiliar disturbance?

The preceding pulse sequences were chosen to improve agreement. A different question is whether we can predict an entire error history before observing it. We keep the baseline radial preparation of Section 12, the two forward phases and the undriven calibration. All tests here use the smooth equations with a common spatial coefficient. They do not require a rapidly exchanging lattice.

For a prescribed waveform $P(t)$ made of squared sine pulses and a dimensionless multiplier $s$, define

$$
 T_s(t)=t+.02s\int_0^t P(u)\,du,\qquad
 E_s(t)=(\tau_{1,s}(t)-T_s(t),\tau_{2,s}(t)-T_s(t)).
$$

Here $\tau_{j,s}$ is the time obtained by inverting the corresponding undriven phase record. The target uses the incident field at the empty center. The clock perturbs the field where it sits. We compare the errors after the incident signal has passed, at 3,745 half-unit samples from 1200 through 3072. For any predicted vector history $\widehat Y$ and measured history $Y$, use $\|\widehat Y-Y\|_2/\|Y\|_2$, summing over both readings and all samples. Predicting zero drift scores 100%. We set a 20% forecast threshold before the comparisons. This is distinct from the 500 ppm rate and .05 age tolerances on the original clock readings over the entire record.

### Which parts of the reduced model transfer?

The [first test](../round1263/blind/protocol.md) froze [linear forecasts](../round1263/tangent/report.md) at spacing .25 before either nonlinear run. The target was the part that changes sign under reversal, $Y=(E_1-E_{-1})/2$. The first two columns compare the same forecast with two different evolutions at spacing .5. The third asks whether retaining nonlinearity in the reduction helps. The last columns take maxima over both actual signs, both readings and their difference, using the full dynamics.

| Incident history | Linear to reduced | Linear to full | Reduced to full | Peak ppm | Peak age |
|---|---:|---:|---:|---:|---:|
| Unequal positive pulses | 1.43% | 86.15% | 87.15% | 443 | .06894 |
| Opposite equal areas | 3.30% | 85.74% | 88.41% | 656 | .10934 |
| Rapid alternation | 1.56% | 99.17% | 99.80% | 294 | .02291 |

The equal-area pulses give $T_s=t$ after time 1018. At 3072 the ordinary reading for the positive multiplier was still .05396 ahead. Conversely, the rapid input passed the actual timing criteria even as the forecast missed nearly all the sign-reversing residual. See component errors (`../round1263/blind/results.csv`) and the [independent numerical audit](../round1263/check/report.md). The decisions held at spacing 1.

A [retrospective diagnostic](../round1264/weak/report.md) repeated each waveform at one tenth and one twentieth strength in the full equations. Extrapolating the weaker sign difference linearly gave relative errors of 6.59%, 1.89% and 4.73% against the target-strength sign difference. Even at that weak amplitude, the reduced tangent missed the scaled full response by 86%, 86% and 99%. Reducing the incident amplitude leaves a quantitative discrepancy between the two dynamical models.

### What does a weak simulation of the same waveform tell us?

For $a=1/20$, separate the two weak runs into estimates of the first two coefficients of a Taylor expansion about the calibrated rest record,

$$
 L=\frac{E_a-E_{-a}}{2a},\qquad Q=\frac{E_a+E_{-a}}{2a^2},\qquad
 \widehat E_{\pm1}=\pm L+Q .
$$

The subtraction isolates terms odd in amplitude. The sum isolates terms that have the same sign in both runs. Calibration fixes $E_0=0$. Higher powers can contaminate either coefficient. This is an empirical extrapolation over a factor of 20 in amplitude.

In a [second prospective test](../round1265/prospective/report.md) on three new histories, $L$ predicted the odd part within 4.41%, 3.89% and 7.04% at spacing .5. Using $\pm L$ alone for the two individual runs left pooled errors of 15.69%, 72.93% and 78.24%. This motivated a [third test](../round1266/quadratic/protocol.md) with three further waveforms. We saved both coefficients (`../round1266/quadratic/forecast.sha256`) before launching either target-strength simulation. Each sign had to pass separately. Signs refer to the multiplier of the specified waveform.

| Waveform | Linear pooled | Quadratic pooled | Positive | Negative | Worse sign at h=1 |
|---|---:|---:|---:|---:|---:|
| One long pulse | 22.97% | 13.06% | 17.07% | 11.03% | 18.28% |
| Opposed pulses | 61.25% | 1.81% | 1.35% | 3.46% | 3.46% |
| Irregular sequence | 40.32% | 1.20% | .94% | 2.13% | 2.30% |

The first four columns use $h=.5$. The pooled norm includes both signs. Each of the six individual sign tests passed on both meshes. The longest pulse still gave a 55% error in the even part alone. Refinement changed both grid spacing and time step together, with $\Delta t=h/4$.

All three [full-strength histories](../round1266/quadratic/report.md) failed the original timing test. Worst interval errors were 553, 626 and 713 ppm, with peak age errors .15241, .11274 and .18995. The apparent contrast has a simple explanation. A clock's deviation from the proposed time law can itself be predictable. The successful forecast requires two simulations of each new waveform with the same clock at lower strength. It confers no demonstrated computational saving and supplies no evidence of universal time for arbitrary matter.

## 14. Which conclusions carry over?

This model gives a mechanism for a shared speed of weak disturbances. It assumes a connected graph, a common mean and sufficiently rapid exchange. It neither selects the numerical speed nor explains the hierarchy. The affine example shows why measurements confined to the vacuum can miss a dependence on the state of the medium.

The same issue arises when combining propagation with [approximate rotation charge](05-charge-scaling.md). When all spatial springs are identical, fields depending only on the first label form an exact five-component subsystem. This preparation [hides some distinguishing modes](../round1176/embed/report.md). With label-dependent static springs, even the linear equation can change the charge. For one [smooth packet](../round1177/full/report.md) that effect decreased from 771 to 1.81 ppm as the number of spatial sites increased from 1,000 to 64,000. A claim about a common microscopic origin therefore needs the limits of amplitude, grid spacing and exchange rate specified together.

In the [reduced exchange model](../round1180/charge/report.md), the sampled fractional charge variations retained a near-cubic dependence on amplitude for a single harmonic and a near-linear dependence for two. The coefficient changed substantially. For a narrow packet in the five-component subsystem the reduced stress increased the peak variation by a factor of 12.72 on the finest grid tested. A narrow packet exciting the central rotation of all 125 labels gave a factor of 2.69. These ratios depend on packet shape and resolution. In the full system an initial oscillating contrast can also change the measured charge at order $1/\Omega$. This can exceed the cubic signal at small amplitude.

The same compensated lattice supports two phase readings after an external push and, in a [separate intervention test](../round1204/probe/report.md) on a rigidly launched clock, allows recovery of the internal graph. The common speed scale and the common coupling of the phases to the external potential are assumptions. Formation of persistent, physically distinct clocks that agree under a range of accelerations remains open.
