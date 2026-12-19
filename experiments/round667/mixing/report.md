# R667 · The original interaction mixes propagation modes but does not select one speed here

**A populated coherent background can narrow a low-momentum spectral gap. It can also widen one.** One original-rule pump reduced a gap of .4 to .3845 or .3925 under exchanged branch speeds. A second gave .4295 or .3438. A normalized comparison always averages bare squared speeds for stable simple Floquet modes, by a general identity below. The effect vanishes toward the chosen vacuum. Competing modes grow, and removing the constraint on the spatial mean destroys the periodic background.

A stronger obstruction holds without a pin. In a periodic spatial box a bounded stationary or periodic solution confined to one sign sector has zero internal potential energy. It cannot sustain the mixed oscillations used for the spectral test. This obstruction applies to the canonical orig kinetic inertia or any constant positive inertia after the modification below.

## No stationary bath inside a single sign sector

Use the orig equations in a periodic box with spatially constant symmetric inertia A>0, constant positive stiffness B in the propagation direction, and primitive graph M=L/8,

    A X_tt = B ΔX − X ⊙ M(X²)/2.

Here B acts on the cell and spatial transport is isotropic. Anisotropic constant divergence-form transport also integrates to zero. Suppose every component retains a prescribed sign sᵢ throughout space and time. Put uᵢ=sᵢXᵢ≥0. Let angle brackets denote the spatial average and N the cell size. Then

    f = ⟨sᵀ A X⟩/N,
    f'' = −⟨Σ_edges (uᵢ−uⱼ)²(uᵢ+uⱼ)⟩/(16N) ≤ 0.

This follows by contracting the equation with s and summing by parts on the internal graph, counting each unit edge once. When A=I this f is the average absolute amplitude. At all times with |Xᵢ|≤K the inequality strengthens to f''≤−2⟨V⟩/K, where V=(X²)ᵀM X²/(8N). Thus sustained nonzero time-averaged V contradicts boundedness. A whole bounded trajectory for both signs of time has constant f by concavity. For a stationary ensemble with fixed s and integrable f and force one can instead average the nonpositive second derivative. In either case connectedness gives X=s g(x,t), hence no internal potential or mixed massive oscillations. Uniform s supports free acoustic waves in the homogeneous examples here. General s may further restrict such waves if Bs and As are not collinear.

This strengthens the distinction in [R639](../../round639/causal/report.md) between static phase weights and dynamical phase equivalence. A canonical position distribution restricted to an orthant need not be invariant under the unmodified dynamics. Crossing a zero changes the sign contraction, an external pin supplies an extra force, and boundary flux can support localized matter in an open volume. The proof does not exclude those situations.

## A controlled nonlinear probe

Use the W ring of the actual H₅ × Z₅ graph, with the 125 other coordinates homogeneous in the preparation. Let A=I and let the W Fourier labels 0, ±1, ±2 have speeds (1,.8,1.2), (1,1.2,.8), or (1,1,1). These are model inputs. Because the orig force contains no spatial derivatives, none of the following changes the principal characteristics. At X=1 the Hessian commutes with B, and each vacuum branch satisfies ω²=μ+ℓⱼ+cⱼ²q for q=|k|², transverse eigenvalue μ and W eigenvalue ℓⱼ=(1−cos(2πj/5))/4. At X=0 the Hessian vanishes and the linearized modes are massless with these same bare speeds.

For a coherent background hold the global mean at one, as in [R531](../../round531/causal/report.md). Integrate the original five-site force with its mean subtracted. Start at rest in the reflection-even subspace with amplitude a times √2 cos(2πjw/5) plus a smaller second cosine. Solve for that second coefficient and a half-period such that both nonconstant velocities vanish. Time reversal closes the orbit. The mean pin is the only change to the homogeneous background equation. No revised potential or rotating continuous symmetry is used.

For each of the 14 distinct transverse graph eigenvalues, spanning 125 modes with multiplicity, the linearized perturbation is a five-site Hill system. With X now the five-vector pump, D=diag(X), M_W the W Laplacian divided by eight,

    y'' + [D M_W D + diag(M_W X²)/2 + μD² + qB] y = 0.

Project to the two odd sine coordinates or three even cosine coordinates, including the constant. Only at μ=q=0 must the pinned coordinate be removed. Thus transverse perturbations include the counter-active graph modes absent from the preparation. The selected spectral pairs use the lowest positive μ=.129194, multiplicity ten. They are gapped even at zero spatial momentum, so low q is distinct from low temporal frequency.

## What the normalized slope measures

For a simple stable Floquet mode y=e^(−iωt)p(t) with periodic p and a nonzero symplectic norm, define the raw squared-speed proxy Dᵣ(B)=∂q ωᵣ² at q=0. Choose the quasifrequency representative continuously from the positive vacuum frequency in each parity. In the periodic eigen-equation the operator (∂t−iω)²+H(t)+qB is self-adjoint for real ω. Differentiate and take the periodic inner product against p. With bars denoting averages over one period,

    Dᵣ(B) = −ωᵣ mean(y† B y) / mean Im(y† y').

At q=0 the spatially homogeneous pump and its modes do not depend on B. If the unit-gradient slope is nonzero,

    Dᵣ(B)/Dᵣ(I) = Σⱼ cⱼ² mean |yⱼ|² / Σⱼ mean |yⱼ|².

The right side lies between the extreme squared speeds, and is strictly inward for an extremal mode sharing power with another speed. The ratio cancels the common quasifrequency convention and the denominator. It needs a second propagation law or independent knowledge of the mode powers. It is not an observed single-system speed. Raw slopes need not contract and can be very large near a Floquet collision. The identity applies to general periodic mass matrices with these kinetic assumptions. It diagnoses mixing and does not prove scale-dependent attraction or a change of signal cone.

## Measured gaps

At a=.06, pump 1 has energy per field .00031259 and period 15.10546. Pump 2 has energy .00081038 and period 9.37095. Entries are absolute differences of the two square roots of the raw or normalized slopes for the branches originating in W labels 1 and 2. The first assignment has c₁=.8.

| Pump and parity | Raw | Raw swapped | Raw equal-speed control | Normalized | Normalized swapped |
|---|---:|---:|---:|---:|---:|
| 1 odd | .39841 | .38568 | .00557 | .39209 | .39053 |
| 1 even | .38451 | .39253 | .00428 | .38615 | .38559 |
| 2 odd | .39602 | .39449 | .00022 | .39328 | .39219 |
| 2 even | .42946 | .34378 | .04077 | .37919 | .37528 |

For pump 2 even, the second branch has 8.08% of its power at W=0. Its common-law squared slope is 1.09472. Even when the prescribed cones agree, the periodic medium produces an apparent gap. In the first ordering the raw even-pair gap increases by .02946. Both pump choices have lower-amplitude comparisons. At a=.001 all normalized gaps are within .000007 of .4 and all raw gaps within .000015. The apparent alignment decreases roughly as a² near this nonresonant sample. Reducing the energy of the medium leaves the original split intact.

Numerical implementation uses fourth-order composed leapfrog for the variational system, with branch identification by positive-frequency projections and differentiation by centered differences at q=±10⁻⁵. Negative q here is only an analytic derivative check. A second estimate uses the physical secant from zero to .001. In the table the raw secant gaps agreed to .00040. At a=.06 and 960 steps per period the worst difference from the mode-power identity for normalized slope entries was below 7×10⁻¹⁰. The discrepancy for the unnormalized identity fell below 7×10⁻⁹. The finite grid induces a small vacuum gap error below 2×10⁻⁷ at 480 steps. The larger-amplitude scan includes an unstable odd pair for pump 2 at .15, which has no real proxy. Large responses near this regime are not used to infer speeds.

## Competing growth and pin release

At a=.06 the selected branches are linearly stable on the sampled tiny q values. The background as a whole is unstable. Across all 625 graph polarizations and 12 nonzero squared momenta from .00001 to .64, the largest sampled growth rate for pump 1 was .01474 in the first ordering and .01937 swapped. For pump 2 it was .03188 and .02411. These are positive real exponents per unit time, dominated by μ=0 even perturbations. Doubling 160 steps per period changed resolved positive rates above 10⁻⁵ by at most 2.0×10⁻⁶ at this amplitude. A small apparent pump 2 growth at q=0 disappeared on refinement. The finite grid of momenta is sufficient to show an instability, without locating its full bandwidth.

Removing the pin and integrating the identical initial state for one nominal period lowers the mean to .96442 and .96430 for pumps 1 and 2. At four periods it reaches .42845 and .42553. Direct integration of the concavity identity and its first temporal moment reproduces the one-period velocity and displacement to 5×10⁻¹⁶. This precludes reading the pinned spectrum as a persistent unforced one.

For a separate unpinned finite-time test launch a unit positive-frequency perturbation at its vacuum frequency and project onto the same outgoing coordinate after one nominal period. Use its phase change unwrapped near the vacuum value to define the proxy frequency. This is a finite-window transmission phase with leakage, not a Floquet eigenvalue. At a=.06 the even pair has raw gaps .38503 and .39927 for pump 1 and .41480 and .35939 for pump 2. Finite-time narrowing survives in some channels. One ordering still broadens. For an explicit sign-crossing escape, excite just one W residue with unit amplitude and keep the other four zero. The populated coordinate solves x''=−x³/8. Each adjacent transverse perturbation solves y''=x²y/16, giving a growing positive solution. The period is 20.97646 with Floquet exponent .16593. This example establishes one instability, without excluding other crossing states.

## Scope and replay

All runs are classical. No temperature, asymptotic thermalization or quantum flow was inferred. The mean constraint changes the theory, and the homogeneous probe is an extended preparation. The finite-time comparison and no-pin identity address that limitation separately. Run `sh replay.sh` here. Orders and timestep checks (`checks.txt`), full transverse scan (`scan.txt`), instability and pin release (`growth.txt`), finite transmission phases (`finite.txt`) and sum rules and crossing orbit (`crossing.txt`) contain the numeric results.
