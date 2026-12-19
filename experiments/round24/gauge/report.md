# Can two gravitational-wave polarizations fix light bending?

**They fix the leading long-range answer under specific assumptions.** If exactly two helicity-two states account for the full massless exchange between conserved stress tensors, their polarization sum fixes the trace coefficient to $1/2$ in four spacetime dimensions. A finite-range interaction can still change the mass inferred from an orbit and hence the bending predicted from that orbit.

## What the polarization experiment measures

Take Minkowski signature $(+---)$ and symmetric real test sources $T,S$ at a null four-momentum $k$, with $k_\mu T^{\mu\nu}=k_\mu S^{\mu\nu}=0$. These are algebraic probes. They need no material equation of state. For a Lorentz-invariant simple pole, take the leading exchange numerator between conserved sources to have the form

$$
N_c=T^{\mu\nu}S_{\mu\nu}-c\,\mathrm{tr}(T)\mathrm{tr}(S).
$$

We normalize the tensor coefficient to one. With universal linear coupling and only the metric and momentum available, other index contractions containing momentum vanish by conservation. A pole is the part of the response proportional to $1/k^2$. Its numerator on the light cone determines the residue.

For an observer with four-velocity $u$, choose orthonormal spacelike vectors $e,f$ perpendicular to $u$ and $k$. Write $T_{ef}=T^{\mu\nu}e_\mu f_\nu$. The two amplitudes are

$$
P_T=(T_{ee}-T_{ff})/\sqrt{2},\qquad X_T=\sqrt{2}\,T_{ef}.
$$

Rotating the transverse axes by $\theta$ rotates this pair through twice the angle. Changing observer allows a shift $e\mapsto e-k(e\cdot u')/(k\cdot u')$ and likewise for $f$. Conservation removes every such shift from the amplitudes. In the basis $k,e,f$ spanning $k^\perp$, all factors of $k$ also drop out of the trace and double contraction. Expanding in the remaining two axes gives

$$
P_T P_S + X_T X_S
= T_{ee} S_{ee}+T_{ff} S_{ff}+2T_{ef} S_{ef}
-\tfrac12(T_{ee}+T_{ff})(S_{ee}+S_{ff})=N_{1/2}.
$$

The coefficient is unique if these two states exhaust the residue and we may probe nonzero traces. Conservation alone permits every $c$. If either source is traceless in each pair, the derivative of $N_c$ with respect to $c$ vanishes identically. A light probe alone cannot distinguish the coefficients at fixed tensor coupling.

## Numerical checks and counterexamples

Run `python3 run.py` in this directory. The script uses the Python standard library and seed 243911. For each of 1,000 pairs, six independent uniform coefficients per source span symmetric tensors in $k,e,f$. A random boost with speed up to 0.85 changes the frame. Four additional observers use independent boosts and random transverse rotations. Least squares fits $c$ to explicit polarization products with the tensor normalization fixed.

The fit gives $0.500000000000$. The largest absolute error in the identity was $1.16\times10^{-14}$ or less. Observer changes shifted the sum by at most $3.11\times10^{-15}$. Adding 0.1 to the boosted $T^{00}$ breaks conservation. All 1,000 controls then showed changes above $10^{-7}$, with median maximum change 0.0165. The traceless control had zero sensitivity. These are checks of the implementation of the identity. They provide no empirical measurement of its premises.

Add a scalar amplitude $\sqrt a\,\mathrm{tr}(T)$ with $a\geq0$. The extra positive contribution to a source's self-residue changes $c$ to $1/2-a$ while preserving observer independence. For the pure screen trace $T=S=e\otimes e+f\otimes f$, the residue is $2-4c$. Thus $c>1/2$ gives a negative self-residue, impossible for a sum of positive-norm physical polarizations with real universal coupling in this ansatz.

## How a static experiment distinguishes the models

Static transfer is spacelike. To connect the two experiments we assume the same Lorentz-covariant residue continues to small spacelike momenta, with no other long-range exchange, minimal photon coupling, weak fields and linear response. Analytic contact terms do not affect the leading exterior field. Projecting static dust directly onto radiative polarizations would discard its density.

Take transfer $(0,1,0,0)$, dust $T=t\otimes t$ with $t=(1,0,0,0)$, and a light ray $S=l\otimes l$ with $l=(1,0,0,1)$. Both are conserved for this transfer. The slow-probe numerator is $N_c(T,T)=1-c$, while $N_c(T,S)=1$. After matching slow attraction, bending relative to the two-helicity prediction is

$$
B=\frac{1}{2(1-c)}=\frac{1}{1+2a}.
$$

Equivalently the static metric response is proportional to $T_{\mu\nu}-c\,\eta_{\mu\nu}\mathrm{tr}(T)$, giving spatial-to-temporal perturbation ratio $\gamma=c/(1-c)$ and $B=(1+\gamma)/2$. Across 200 boosts per coefficient, the ratio varied from the formula by less than $8\times10^{-15}$. For $a=1/6$, $B=0.75$. The same fraction occurs in the linear small-mass limit reviewed in [Hinterbichler, sections 3.3 and 4](https://arxiv.org/pdf/1105.3735#page=28). The scalar construction here does not require a massive spin-two theory.

## What a massless polarization count misses

Give that scalar inverse range $\mu>0$. Its response is regular at the massless pole. The massless residue still has $c=1/2$. For a point source, take the magnitude of the slow potential in tensor units to be $(1+2a e^{-\mu R})/R$. Differentiation gives a force enhancement $1+2a(1+\mu R)e^{-\mu R}$. The scalar has no direct linear coupling to a traceless photon. Consequently the ratio of actual bending to the prediction based on a Newtonian orbit mass is the reciprocal of this enhancement.

At $\mu R=0.01,1,5,20$, the fractions are respectively 0.75001, 0.80305, 0.98670 and 0.99999999. Here $R$ is the orbital calibration radius, distinct from the photon's impact parameter. A centered difference checked the force at five radii to absolute error below $2\times10^{-10}$ in units of the tensor force. Comparing masses inferred from multiple radii would test this ambiguity.

The open microscopic question is whether the dynamics enforce conservation, a common Lorentz symmetry, universal coupling and precisely the required pole spectrum. These calculations assume that structure and test its consequences. They establish neither nonlinear gravity nor the emergence of these properties from arithmetic.
