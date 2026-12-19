# R352. Does a random field concentrate on the arithmetic graph?

**A uniform random field on the fixed-charge sphere stays uniform in distribution.** The exact linear update and the added focusing and defocusing phase kicks all preserve that distribution. No macroscopic capture occurred in the finite runs.

A different preparation gave a different answer. With extra power at low frequencies and added focusing, initially random fields developed intense local peaks. A peak chosen at a fixed time usually moved or faded at that location. Removing the magnetic twist left the effect present. We found a conditional non-dispersion result after cutting out small regions, under a continuous-time equation with an added attractive interaction. Neither the cut nor the interaction follows from arithmetic alone.

## Model and conserved quantity

Fix the R344 quartic graph at n=1 on periodic cubes with side L a multiple of five. Use one complex counter harmonic r=1, so ψ has N=L³ complex amplitudes. Let Θ be the spectral operator with eigenphases θ=arccos z(λ(Y)) from R344. A positive-frequency strobe has ψ′=exp(−iΘ)ψ, one step per four microscopic ticks. The evolution on this projected branch is spatially nonlocal even though the underlying real two-slice linear recurrence uses finite shifts. No random variation of couplings is imposed. Randomness is in the initial data.

For a step of duration d use

    K(ψ)ₓ = exp[i d g ρₓ/(2(1+ρₓ/4))] ψₓ,     ρₓ=|ψₓ|²,
    ψ′ = K(exp(−i d Θ) K(ψ)).

Compare g=0,+.5,−.5 at d=1. The saturating attractive phase near a positive dispersive minimum is a nonlinear model choice. Each operation preserves Q=Σρ exactly. This is the phase-space norm of the complex branch. It is not an electromagnetic charge measurement or the energy of the original scalar. All random launches have Q=N, so the mean density is one. Increasing L increases total charge.

The implementation uses independent five-by-five Hermitian cell operators and Fourier transforms in the y,w directions and x-cell index. blocks.py constructs the spectral blocks, including the phase inside the x cell. run.cpp applies unitary transforms in both directions. An independent direct sum over the 1,000 modes of the L=10 point impulse agreed within 7.80×10⁻¹⁴ in norm. Across the primary runs and controls, relative charge drift stayed below 3.57×10⁻¹³. Eight-step reversal on the first seed gave relative amplitude errors below 4.30×10⁻¹⁴. For the flux-free control a negative eigenvalue from rounding the constant mode to about −10⁻¹⁶ was set to zero before taking the inverse cosine.

## An exact null prediction

A vector of independent circular complex Gaussians rescaled to Q is uniform on the complex sphere. A unitary preserves this law. The independent nonlinear phase rotations also preserve it because the angles conditioned on all site powers are uniform and the powers are unchanged. The conclusion applies at each time, without temporal independence, and also to the continuous Hamiltonian limit.

For normalized powers pₓ=ρₓ/Q the joint law is Dirichlet(1,…,1). Hence E[N Σ pₓ²]=2N/(N+1). A fixed contiguous 3³ cube has total share distributed as Beta(27,N−27). For M trajectories through time T, counting every center and time,

    Pr(any share ≥.1) ≤ MN(T+1) Σⱼ₌₀²⁶ binom(N−1,j) .1ʲ .9^(N−1−j).

This follows by a union bound and the integrated beta density. With M=18, T=1280 the base-ten logarithms of the bounds are −11.80, −307.69 and −1162.81 at L=10,20,30. The prediction concerns macroscopic concentration in finite windows. It allows small rare hot sites and does not exclude eventual returns.

## Primary experiment and recurrence

Use six independent random seeds at each L=10,20,30, shared across laws. In addition to the sphere ensemble test independent phases with all amplitudes one, and random Gaussians passed through exp[−2(1−cos Θ)] before normalization. The latter is spectrally biased with no planted center. The resulting 162 trajectories were followed through 160 steps. No run reached even one observation of 10% in any contiguous 3³ cube. The largest observed fraction was .05854. A candidate would have required 16 consecutive steps. The cube is measured in ordinary short-hop coordinates. The graph also couples sites five positions apart, so this score can miss structure within a single residue class.

Define return fidelity as |ψ₀†ψ_t|²/Q². From step 32 the highest value over those trajectories was .3281 or less. Extending the first sphere seed at L=10 and 20 through 1280 steps for all three laws produced no return above .95 and no capture. At any fixed time the linear sphere expectation equals (N+|tr exp(−itΘ)|²)/(N(N+1)), by the second moment of a uniform complex unit vector. Its maximum from step 32 through 1280 was .15070 at step 33 for L=10 and .04320 at 403 for L=20. Those single-seed maxima were .13277 and .04390. This compares a maximum of expectations with one trajectory. The two operations need not commute.

For an implanted point the focusing fidelity reached .97369 at L=10, falling to .43255 and .22837 at L=20,30. A no-hopping point kept unit fidelity and unit cube share. Finite cells can make a prepared return look strong. Removing the preparation changed the result. No infinite-time conclusion follows.

## Local peaks and a fresh holdout

The normalized inverse participation N Σ pₓ² measures mean squared density. In the L=30 sphere runs its late mean over steps 80–160 and seeds was 1.9991 free, 1.9943 focusing and 1.9987 defocusing. The phase-only starts reached approximately 2.00 in free evolution and 1.81 with focusing. The low-frequency preparation gave 1.999 free, **10.843 focusing** and 1.871 defocusing. In that focusing sample the largest site densities over each run were 188–246 times the mean but the largest ordinary cube share remained under 1.30%. At L=10 and 20 the corresponding late mean participation statistics were 2.761 and 5.527. The strong size dependence precludes a thermodynamic extrapolation.

After seeing this difference, holdout.md fixed a local test. On seeds 11–14 at each of L=25,30,40 choose the hottest site at step 160. Keep that site fixed through step 320. With filtered focusing, selected densities were 57.9–90.6, 90.5–148.4 and 149.9–181.0 respectively. For the 36 matched linear, defocusing and unfiltered sphere-focusing controls every selected density was below 13.72. None of the 12 selected focusing sites sustained density 30 throughout the second half. At L=40, 121–159 sites per run still exceeded 30 at the end. The phase-increment coherence of the selected point over the second half ranged from .397 to .730 at this size.

For L=40 the charge averaged over time within the center and its six fifth-step neighbors ranged from 123 to 179. The same score using nearest neighbors ranged from 29.9 to 39.7. A fifth-step neighborhood stayed above 60 for at most 98 consecutive observations. These neighborhoods are not contiguous in physical coordinates. With magnetic flux removed, seed 11 still yielded selected density 173.5 and 133 hot sites at the end. The test does not establish a need for the arithmetic twist.

Two and four substeps per unit on the L=30 filtered preparations for seeds 11 and 12 gave selected densities 195.1 and 134.1, then 150.4 and 126.6. Each run selected its own hottest site at the same time. Amplification survived refinement while the details remained sensitive to the step.

## Isolation is a separate intervention

From L=30 filtered focusing runs retain only the 27 sites at offsets {−5,0,5}³ around the chosen site at time 160. Zero everything else without rescaling. Evolve these four compact preparations for 160 more units. With original unit steps the late time-averaged fraction on the exact retained support ranged from 11.7% to 79.0%. With linear evolution it was 1.02% to 1.15%. Randomizing the retained phases and applying the original focusing steps yielded 11.0% to 14.3%. With the original coherent data and quarter-step focusing the range was 47.6% to 86.3%. These trials test different dynamics after extraction. They cannot show that the regions were isolated in the original environment.

In the continuous-time limit the split map has

    i ψ̇ = Θψ − g ρψ/(1+ρ/4),
    H = ⟨ψ,Θψ⟩ − 4g Σ [ρ−4 log(1+ρ/4)].

Differentiating H with respect to ψ* gives the equation. Q and H are conserved by this continuous flow. On the infinite array Θ is bounded and the saturating nonlinearity is globally Lipschitz, so the flow on square-summable states exists for all times. The split dynamics conserves Q and generally changes H. The maximum sampled deviation of H/Q was .5433 or less for the isolated focusing runs at unit steps, .00940 or less at half steps and .00202 or less at quarter steps. The following bound applies to the continuous flow.

### Infinite-volume energy test

On the infinite r=1 graph, the lowest free frequency is about .37174. For a conservative proof, the maximum XY adjacency eigenvalue with either hopping modulus ≤1 is bounded by the maximum with both moduli one. Indeed the largest eigenvalue is convex in each complex coefficient and its conjugate over the unit disk. At unit modulus R251 gives P(t)=t⁵−10t³+(15−10cos(2π/5))t equal to a number in [−4,4]. P(3)>4 and P increases for t≥3. Thus Y>κ>.2089, since the W and long-hopping terms are nonnegative. The quartic λ increases then decreases, with λ(24.43)>8. Its value is above .2087 throughout this charged range. The R344 half trace gives θ≥√[2(1−z)]>.36.

For the upper bound use R344/full's temporal speed polynomial up to Y=21. It implies |θ′(Y)|≤√Q₀/(10√Y), where Q₀<16.001. Integrating yields θ(Y)≤√(Q₀Y)/5. For Y>21 the right hand side exceeds π. Jensen's inequality therefore gives

    H/Q ≤ √(16.001 ⟨Y⟩)/5 − 2 Σ [ρ−4 log(1+ρ/4)]/Q,

where ⟨Y⟩ is normalized by Q and g=.5. For an extracted patch supported on just one residue class modulo five, the corrected short shifts have zero overlap. They contribute 6κ. The other part of ⟨Y⟩ is B times the sum over axes of the fifth-step convolution with central and ±1,±2,±3 coefficients (49/18,−3/2,3/20,−1/90). Interpret the stored patch on the infinite lattice with zeros outside it. No periodic continuation, lost phase or generated background is needed to evaluate the bound.

certify.py reads the stored decimal amplitudes as exact rationals and uses an upper bound for each logarithm from the positive atanh series and a geometric remainder. Square roots are rounded upward. The upper bounds on H/Q for the four original patches were .10450, .31669, .09662 and .23141 or less. The four additional preparations from seeds 11 and 12 using two and four substeps also passed. These eight data sets comprise four independent seeds. The same sufficient test passed for none of twelve matched patches extracted from control runs and then considered under the same continuous focusing equation. Failure of a sufficient test gives no dispersal theorem.

Finally 2[ρ−4 log(1+ρ/4)]≤ρ²/4. Conservation gives

    supₓ ρₓ(t) ≥ Σρₓ(t)²/Q ≥ 4(.36−H/Q) > .173

for every stored focusing patch at every time of the infinite continuous flow. This excludes complete dispersion. It permits several moving peaks, substantial radiation and change of shape. The bound is much weaker than retention of the initial peak or a stable three-dimensional particle. It is conditional on the added interaction and extraction, and does not transfer automatically to the original discrete updates.

## Replay

Run ./replay.sh with clang++, Python, LAPACK and the sibling R344 code. The scripts use one CPU core and temporary directories for binaries and spectral blocks. Protocol hashes cover the primary design and three sequential follow-ups. The primary and holdout time samples are dependent. Controls use the same seeds. Raw file layouts are in columns.md. Checksums are for this compiler and machine.
