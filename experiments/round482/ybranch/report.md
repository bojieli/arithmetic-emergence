# R482 • An orientational instability and a mixed candidate in orig

## Main result

The lowest k_z=2 multiplet has five equivalent y momenta. In the weak-binding limit their common kinetic, gap and leading long-range terms cannot distinguish their orientation. Quartic terms do. A pure single-y direction is a saddle for orig. A mixture of five y momenta gives a strict local minimum **on the eight-dimensional weak orientational manifold**. This leaves radial, other internal and radiation stability open.

The conclusion uses two independent reductions. A nonlinear weak expansion identifies the orientation. A quantitative coupled radial test on R466 profiles predicts R470's y=1 growth and explains why the other y channel stays quiet. Neither proves exact stationarity. All experiments use real classical fields.

## Mixed-y quantitative test

Write a perturbation as exp(γt+2πiqy/5) times a Fourier sum over temporal harmonics n of exp[in(4πz/5−ωt)] times a radial five-vector. This is one invariant Floquet block of the R466 frozen four-harmonic orig background. The reality partner lives at −q. Each reduced Harper matrix is

    M(n,q) = [diag(4−2cos(2π(2nx+q)/5))−S−Sᵀ]/8.

The linearized kinetic term is −∂r²+(γ−inω)² acting on r times each perturbation. The local Hessian of X² M X²/8 is diag(M X²/2)+diag(X) M diag(X). Multiplication by the background convolves n. The resulting system A(γ) uses cell-centered second differences with odd origin and outgoing close-to-free exterior at the last sampled background. The boundary map is fixed at γ=0, so this estimates the near-core instability. The prepared series has a residual and is held fixed in this test.

Project onto the two degenerate translates at n=±1, shifting the normalized R466 fundamental radial profile as x→x+q/(2n) modulo five. Collect these orthonormal columns in U. Tangency to the fixed-action manifold at first order follows from q≠0. For a strictly periodic variational solution the relevant multiplier fixes averaged action, which need not coincide with any exact conserved charge under orig. Compute

    B = U†A U
    D = (U† A⁻¹ U)⁻¹.

B holds all other amplitudes fixed. D lets them respond linearly. This Schur complement is a curvature in the conservative limit, with a small outgoing imaginary part in this calculation. Negative determinant indicates a saddle here. Confirm by solving Re det D(γ)=0 for an actual positive growth exponent. A positive determinant alone cannot rule out complex instabilities elsewhere.

At ω=.394591845, h=1, R=160, units 10⁻³, entries are real diagonal and absolute mixing.

| harmonic response | q=1 diagonal | q=1 mix | q=2 diagonal | q=2 mix |
|---|---:|---:|---:|---:|
| bare | .028 | 1.425 | −.093 | .567 |
| through ±1 and DC | −.761 | .910 | −.906 | 1.159 |
| through ±2 | .166 | .881 | 2.228 | 1.039 |
| through ±4 | .303 | .874 | 2.596 | 1.005 |
| rev on rev profile | 1.600 | .474 | 1.529 | .396 |

The second harmonic selectively removes the q=2 saddle. This explains why keeping only degenerate linear eigenvectors would predict a false instability. The rev test retains signed-sum-zero couplings on the rev background.

| orig ω | γ, h=.25 R=200 | overlap² with two translates |
|---|---:|---:|
| .3882 | .00106385 | .9773 |
| .394591845 | .00100857 | .9822 |
| .407 | .000348764 | .9932 |
| .4089 | .000237879 | .9951 |
| .412 | .000084491 | .9981 |
| .414 | .000019552 | .9995 |

At .394592, changing h from 1 to .5 to .25 gives .00101103, .00100907 and .00100857. At h=.5 doubling R from 200 to 400 changes γ by <10⁻¹¹, increasing the perturbation truncation from four to six by 1.36×10⁻⁸. R470's full nonlinear early growth is about .00101. The R470 monodromy estimate extrapolates near .0010086. At .414 even one e-fold takes about 51000 time units. Slow exponential growth can look flat in short trajectories. Pure y=0 preparation and later redistribution cannot decide object dissolution.

## Weak orientation calculation

Use complex coefficients c on the unit sphere in C⁵ up to a global phase. Let v be the positive normalized lowest column of M(1,0) with eigenvalue μ=m². Set

    a(x,y) = √(5/2) Σ_j c_j v(x+3j) exp(2πijy/5).
    X = 1 + u [a exp(iθ)+c.c.] + u² [F + Q exp(2iθ)+c.c. on Q] + …
    θ = 4πz/5−ωt.

Here u is the local RMS fundamental. The common slowly varying massless neutral field is treated separately. At weak binding eliminate the massive DC and double-frequency components at zero radial momentum and ω=m. Let D and B be the full 25-dimensional xy twisted matrices at counter momentum 0 and 4, G=D+2μ and H=B/2+μ with identity matrices suppressed. Put b=|a|² and g=a² componentwise. The driven responses and effective quartic coefficient in averaged potential minus temporal kinetic energy are

    F=−D⁺G b,   Q=−(B−4μ)⁻¹ H g,
    25 E₄ = bᵀ[D−G D⁺ G]b/2 + g†[B/4−H(B−4μ)⁻¹H]g.

D⁺ excludes the uniform massless mode. Its source depends only on the chosen norm. The smallest absolute denominator in B−4μ is .02243. The local expansion requires radial derivatives and nonlinear detunings small on this scale. It describes the core algebraic asymptotics, excluding outgoing nonlocal waves. Direct angular quadrature of the original action through order u⁴ agrees with the eliminated result within 10⁻¹⁴.

For pure c=(1,0,0,0,0) the real constrained curvatures (each twice) are

| rule | q=1 | q=2 |
|---|---|---|
| orig | +1.45821 and −2.37774 | +2.22311 and +4.86746 |
| rev | +.64967 and +1.22139 | +.63767 and +1.10772 |

Eliminating the double frequency term is the entire leading difference. In orig the projected first-order symplectic equation gives γ≈2.24006 ∫u⁴/∫u². R466 profiles give .00335 at .394592 versus the radial root .00101. The approximation improves at .414 to .00002158 versus .00001955. Schrödinger–Newton scaling u∝(m−ω) implies this orientational growth is quadratic in detuning asymptotically. No extrapolation of the coefficient to strongly bound states is justified.

## New candidate

Twenty-five random complex starts all minimized to E₄=.09933901668 versus pure .44503735735 in orig. Newton refinement within inversion symmetry gives

    c₀ = .69177581
    c₁=c₄ = .02803415−.46928567 i
    c₂=c₃ = .19001402−.06002362 i.

The full constrained gradient residual is below 10⁻¹⁴. The real Hessian on the orthogonal complement of c and ic has eigenvalues .02702, .06768, 2.45963, 4.16343, 5.38322, 5.43360, 5.69565 and 5.70536. Direct finite differences verify its diagonals to 3×10⁻⁷. One slow oscillatory pair has frequency only .05230 ∫u⁴/∫u². Small higher-order effects could therefore matter appreciably. The found candidate has 50 distinct images up to phase under internal translations and signed axis permutations. Inversion leaves it fixed. The antiunitary exchange conjugate(a(y,x)) exp(−4πixy/5) preserves it up to phase. Global minimality has not been proved.

In rev all 25 optimizations reach −.21493671 including pure or symmetry-related mixtures. The change between these two rules provides an explicit link between finite arithmetic interactions and matter orientation.

## Replay

Use the R408 NumPy/SciPy interpreter at ../../round408/clocks/.venv/bin/python with OPENBLAS_NUM_THREADS=1. Run hill.py and sweep.py for pilot and profile runs, refine.py for convergence (or remote.sh, then copy refine.txt from cloudml3:/public-tools/r482). strong.txt uses diagnose(.3882,.5,200,4,q,False,True) for q=1,2. Run weak.py, candidate.py and sym.py for the orientation calculations. sym.py includes a deliberately wrong plus-sign exchange test, rejected by the eigenvector residual. R486 tests the actual continued branch, separate from this restricted variational prediction.

## Testing the mixed candidate on the actual R486 four-harmonic branch

R486 solved harmonic balance on a 125-component inversion-even background initialized by the weak minimum. To test the suppressed directions, I included **both** inversion parities in the perturbations. Each one has four real orientational tangents. These are built from the low-band projection of the numerical radial profile and all internal orientations orthogonal to its mean complex direction. For inversion-even perturbations I remove the arbitrary global phase and impose a fixed averaged period action via a rank-one update, reducing the fast amplitudes as above. Inversion-odd perturbations require neither constraint.

The smallest eigenvalues below use the symmetrized, static orientation matrix divided by ∫u⁴/∫u². The approximate outgoing matrix has small antisymmetric parts, largest at .412 with relative scale below .00003.

| ω | odd h=1 N3 | odd h=.5 N4 | even h=.5 N4 |
|---|---:|---:|---:|
| .394591845 | −.000870 | −.000952 | .4824 |
| .407 | .014807 | .014819 | 1.2554 |
| .412 | .022840 | .022842 | 1.8233 |
| .414 | .025417 | .025418 | 2.1418 |
| weak limit | | .027016 | 2.4596 |

The slowest odd direction changes sign. Solving the γ-dependent odd radial equations for .394591845 gives **2.46836×10⁻⁵** on h=.5 R=500 N=4, with eigenvector residual 1.17×10⁻¹². At h=.25 R=500 the root is 2.46308×10⁻⁵. At h=.5 R=1000 it is 2.46836×10⁻⁵. The R470 follow-up using this seed reports a direct nonlinear log slope 2.44×10⁻⁵, compared with .00101 on the pure branch. The result identifies a much slower instability even on the mixed candidate at this particular frequency. The static test at the other three frequencies is reassuring only for the projected directions. An off-axis spectral instability, nonradial instability or secular radiation is not excluded. The slow pure .414 growth estimate also calls for a dedicated eigenvector test, because a generic initial seed in R470 gave a smaller finite-time value.

## Inversion-breaking continuation

I continued the mixed branch through ω=.395,.3955,.396,.397. The odd curvature at .396 and .397 is respectively −.000226 and +.000463 (h=.5) or −.000221 and +.000469 (h=.25). At .396 I used the soft eigenvector as a predictor, removed all inversion constraints and solved the full 25 complex amplitudes per harmonic plus real DC amplitudes on each radial shell, allowing frequency to adjust to a fixed projection onto the odd predictor.

For a 10% odd projection the nonlinear harmonic-balance branch gives

| h | R | N | ω | measured odd norm fraction |
|---|---:|---:|---:|---:|
| .5 | 240 | 4 | .39634759 | .100557 |
| .5 | 400 | 4 | .39634759 | .100557 |
| .25 | 240 | 4 | .39634008 | .100535 |
| .5 | 240 | 5 | .39635171 | .100564 |

The pair at ±10% differs by <10⁻¹² after inversion. At h=.25 N=4, the frequency moves from .39633532 to .39636530 as the odd fraction moves from ~2% to ~30%. A small positive shift also occurs at h=.5 N4 and N5. These are truncated harmonic states, with the R486 phase penalty remaining of order 10⁻⁹. No stability or attraction claim follows. In particular, eliminating the parity split in the static constrained test gives a small **negative** normalized curvature of −6.24×10⁻⁶ at 10% odd (h=.5 N4). It is a candidate saddle.

A numerical trap is important here. h=1 Newton iteration jumped nearer .39815, where the symmetric branch has a further near-zero curvature on the coarse grid. Continuation of the symmetric state from .39815 to .399 did not converge. The sign change between .396 and .397 is resolved on the finer grids. Neither uniqueness nor an uninterrupted global stability boundary is established.

### Reproduction of additional tests

Use R486 mixed.py on cloudml3 in /public-tools/r482 with neighboring /public-tools/r486 containing the harmonic solutions. The R482 hill.py, weak.py and finish.py must be on the same path. All scripts use OPENBLAS_NUM_THREADS=1. finish.py takes a single quoted glob of R486 rawm NPZs. vector.py exports unstable.npz for .394591845 and purevector.py exports four pure eigenvectors. mixedcheck.py is the initial equivalent bordered implementation for the coarse test. The finer implementation in finish.py reduces the border analytically to avoid excessive sparse fill. Use the saved final scripts directly.

Run cross.py 0.5 and cross.py 0.25, then seed.py cross0.396_0.5.npz. Run continue.py with four positional arguments h R N sign, for example 0.5 240 4 1. Repeat with sign −1 for parity.py. track.py 0.5 and track.py 1 check the coarse near-degeneracy. asym.py takes a glob of unsymmetrized br NPZs. Its block-tridiagonal solve uses a temporary local regularizer removed in the bordered Schur system. asym3.txt contains the residual-checked outputs. Archive files include representative solutions and raw logs. The initial N=5 job failed on the missing fifth seed harmonic. The corrected version pads the seed and its log is br.5_240_5_1b.txt.

### Independent evolution updates

R470 subsequently evolved the odd seed on the .394591845 mixed candidate through t=160000. Its magnitude grew 49.65 times. Fitted rates from t=100000 through 160000 were 2.43844×10⁻⁵ in nonlinear evolution and 2.43852×10⁻⁵ in the tangent system. The targeted pure .414 seed grew at 1.961–1.963×10⁻⁵ through t=20000 with the damping layer beyond r=600, compared to the .5-grid prediction 1.955146×10⁻⁵. Bringing damping inward to r=200 materially altered the core energy in this weakly bound case. These rates are conditional on the tested sector and perturbations.
