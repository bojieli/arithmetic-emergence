# R469 | Locality changes the observer bound

**With a radius-one interaction prior, one addressed site per trial suffices if a single local detector observes its time history.** Even a constant external force works in the ideal identifiability problem. A detector that reads only initial acceleration needs two-site trials. With edge-only support, one site suffices immediately. These are sharp worst-case counts under the stated access model.

## Assumptions

Keep R464's homogeneous quartic, canonical kinetic term, 625-component graph, known uniform vacuum X=1, Hessian M=(6I−A)/8 and all 10,000 vertex permutations. No independent component sign assumption. The detector is fixed, but labels are known and the source can move to any site between identical resets. All tests are spatially uniform. Locality here concerns the *internal graph*. Edge support permits a monomial involving one site or two adjacent sites. Ball support permits any monomial whose distinct indices lie within one closed ball of radius one. The latter includes pairs at distance two. These are extra physical priors. The matrix M alone does not imply them.

## Exact instantaneous ranks

The group is transitive. Every allowed monomial can be translated into the closed ball at the identity. localrank.py enumerates all multisets of four sites there and deduplicates their orbits under the full graph group. Give each orbit one real coefficient per unordered monomial, without factorials. Expand the negative force at the detector in powers of the displacement by removing one occurrence of the detector from each contributing term, multiplying by its multiplicity, then expanding the remaining three factors about 1. Scalar monomials accessible with k sources have at most k distinct displaced labels. Exact rational matrix ranks include the known Hessian.

| Interaction class | Parameters | Hessian rank | With one active site | With two active sites |
|---|---:|---:|---:|---:|
| Arbitrary graph-invariant, R464 | 653699 | 54 | 172 | 17526 |
| Closed ball of radius one | 38 | 7 | 19 | 38 |
| Nearest-neighbor edge | 5 | 3 | 5 | 5 |

The two free edge coefficients at fixed Hessian can be taken as sums of fourth powers of differences over w edges and over x,y edges. Each is nonnegative and invisible to the Hessian. For a ball-supported nonnegative example, add a positive multiple of the full orbit sum of (X_a−X_b)²(X_c−X_d)² for four distinct neighbors of the center. Its force is identically zero on all single-site displacements from vacuum. Thus the lower bounds survive a requirement of nonnegative potential. Initial acceleration anywhere fails in this example. A two-site displacement can activate both factors.

## Dynamic proof with one constant source

Translate the driven label across trials. Each fixed-detector response is thereby a component of the trajectory relative to a source at the identity. More explicitly, to observe component j of the trajectory driven at o, apply a graph symmetry taking j to o and stimulate the image of the source. This yields the full displacement history for one reference source through repeated trials. The proof uses exact repeatability and no sensor noise.

Expand a constant force of magnitude s at o switched on from rest, writing q=X−1=s u+s²v+s³w+… and D=∂²_t+M. Write the unknown nonlinear force as Q(q,q)+C(q,q,q) with symmetric multilinear maps. Then

    Du=e_o
    Dv=Q(u,u)
    Dw=2Q(u,v)+C(u,u,u).

The linear trajectory is known. Its t^(2d) coefficient is (−M)^(d−1)e_o/(2d)!. First recover all Q from Dv. Then subtract the known 2Q(u,v) and recover C. This staging is essential because direct cubic fitting mixes both effects.

The unrestricted coefficient map to all quadratic forces plus M has exact rational rank 15. constant.py computes Taylor convolutions of u with the force monomials modulo 10007, which divides none of the relevant factorials or hopping denominators. Every displayed modular rank is a lower bound over the rationals. A lower bound equal to the number of independent target parameters proves sufficiency.

| Highest time power in differential residuals | Quadratic plus M | Total |
|---:|---:|---:|
| 6 | 15 | 21 |
| 8 | 15 | 26 |
| 10 | 15 | 31 |
| 12 | 15 | 37 |
| 18 | 15 | 37 |
| 20 | 15 | 38 |

The acceleration residual through t²⁰ requires displacement through t²². This is a sufficient order. The computation does not prove that every lower order fails. Independent Krylov-vector probes in graded.py recover rank 38 using combinations through A³e_o. The dynamic lower bound of one follows already from the ambiguity left by the Hessian without any driven trials.

## What survives finite precision?

**Immediate measurements.** At fixed Hessian, use orthonormal coordinates in the unknown coefficient subspace. Take one seeded direction per class of norm .01. Use all signed single-site displacements in the detector neighborhood, plus every signed distinct pair for ball support. There are 14 scalar readings for edge and 1,682 for ball. Use the same design for 256 independent Gaussian noise trials, then predict the acceleration excess over orig on 128 unseen dense profiles drawn uniformly in ±.1. In the simulations, responses are calculated directly from the expanded polynomial of force differences, with an exactly known baseline. Test vectors are linear sensitivity directions, without a global positivity constraint.

| Class | Amplitude | Worst coefficient gain 1/σ_min | Relative RMS prediction error at noise 10⁻⁷ | At 10⁻⁵ |
|---|---:|---:|---:|---:|
| Edge | 1/16 | 3393 | 3.37% | 348% |
| Edge | 1/4 | 53.0 | 0.0535% | 5.07% |
| Ball | 1/16 | 3873 | 0.260% | 25.6% |
| Ball | 1/4 | 60.6 | 0.00457% | 0.458% |

The noise figures are absolute standard deviations per acceleration sample. The excess over orig has RMS 1.36×10⁻⁵ in the edge example and 2.58×10⁻⁴ in the ball example. Different signals and trial counts preclude ranking experimental efficiency by this table. The larger probes help considerably because the least visible terms are cubic in the displacement.

**Finite constant drive.** Add λ/4 times the sum of horizontal edge differences to the fourth power with λ=.25. Apply unit force on a single x-neighbor. At short times the displacement difference at the detector is λ t⁸/448 to leading order. A leapfrog integration at dt=1/512 gives 3.32×10⁻¹¹ at t=1/8, 8.43×10⁻⁹ at t=1/4, 2.10×10⁻⁶ at t=1/2 and 4.65×10⁻⁴ at t=1. At t=1, dt=1/128,1/256,1/512 yield 0.000465064, 0.000465141 and 0.000465160. The earliest signal is already below 10⁻⁷ readout precision. At t=1 the leading asymptotic formula gives λ≈.208 instead of .25, requiring a full forward model or higher-order correction. The logarithmic timing sensitivity of the leading inversion is eight times fractional time error.

**Radius-one time series.** practical.py grants perfect subtraction of Q and access to the coefficient of s³ in the differential residual. For 32 uniformly spaced times up to T and all translated labels, test the 23 remaining directions after quadratic reconstruction. At independent RMS noise 10⁻⁷ per residual coefficient and one direction of norm .01, the number of singular directions above signal-to-noise one is 11/23 at T=1, 22/23 at T=4 and 23/23 at T=8 and T=16. Smallest singular values at T=4,8,16 are 2.15×10⁻⁶, .00916 and .0457. The T=1 smallest singular value lies at floating-point precision. These are optimistic sensitivity calculations. They do not show that a real observer can differentiate noisy data or extract the cubic response with this accuracy.

## Replay and interpretation

Run `uv run --with numpy --with python-flint sh run.sh` here. It reuses the graph group generator from R464. All scripts and text outputs are local. No GPU was used.

The original question hinges on which mathematical structure is operationally accessible. The same measured transport permits hundreds of thousands of interaction coefficients if graph support is unrestricted. Imposing microscopic graph locality makes a single source informative through propagation. Establishing this locality independently and determining how reliably it can be tested with real wave packets remain open.
