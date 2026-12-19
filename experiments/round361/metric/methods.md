# Operational tests and derivation

## Uniform clock law

Take one canonical pair at each graph vertex. With τ(q)=tanh q the Hamiltonian is

    H=Σᵢ exp(2aτ(qᵢ)) pᵢ²/2 + Σ_ij expb(τ(qᵢ)+τ(qⱼ)) (`qᵢ−qⱼ`)²/2

where each undirected edge occurs once. On the static configuration q=Q, p=0, linear displacement u satisfies ü=−C² L u, C=exp[(a+b)τ(Q)] and L the positive graph Laplacian. The result holds for every eigenmode of any fixed weighted graph. Thus any ratio of linear rest frequencies measured at the same Q is independent of Q. The ratio of the long-wave neutral signal speed and any such frequency is independent of Q as well. Numerical diagonalization over nine (a,b), three Q and ten bands gave maximum discrepancy 1.34×10⁻¹⁵.

Local observations using this clock standard define proper rest time C dt, up to a global calibration. The neutral characteristic speed fixes the spatial radar scale to unity in graph coordinates. For a static slowly varying neutral background the continuum principal symbol is ω²=C² |p|². The full neutral kinetic and gradient prefactors in the Lagrangian are exp(−2aτ) and exp(2bτ). Fitting only these two coefficients to a minimally coupled massless field in the metric −N²dt²+S²dx² would instead yield S³/N=exp(−2aτ), NS=exp(2bτ), hence S=exp[(b−a)τ/2], N=CS. This alternative has the same null rays, but its rest-frequency prediction for a constant proper mass is N times that mass. Matching the graph frequencies then requires a proper mass varying as 1/S. Choosing S from the kinetic normalization alone does not demonstrate a different spatial curvature relative to the graph's own clocks.

In the smooth neutral continuum the field change F(q)=∫₀^q exp[bτ(u)]du makes the spatial energy |∇F|²/2. The kinetic coefficient of F becomes C⁻². On a static harmonic F background, the linearized equation is C⁻² δF_tt=ΔδF. This statement concerns the continuum scalar. Finite graph differences and charged bands must be checked separately.

## Counter bands and the phase test

On an XY square of the graph a positive loop advances the counter modulo five. Resolve its Fourier character r=1 or 2. In a five-site X cell the transverse Bloch matrix is

    L_r = diag(4−2cos(p_Y+2πr x/5)) − exp(i p_X)U − exp(−i p_X)U*,

where U cyclically shifts the five entries. The axial contribution is 2−2cos p_W. Let λⱼ be the ordered eigenvalues of L_r at zero transverse momentum. In the determinant of L_r−λI all X-phase terms cancel except the two full cycles, contributing −2cos(5p_X). Shifting p_Y by 2π/5 is a permutation of the diagonal conjugate to the original matrix. Thus the determinant is periodic with that period and has Y harmonics at most 5. The product of all five diagonal phase factors contributes −2cos(5p_Y). This gives equal quadratic coefficients in X and Y,

    Aⱼ=25/Π_{k≠j}(λ_k−λⱼ),      mⱼ=√λⱼ.

The eigenvalues are distinct in the cases tested. Direct finite differences with p=.0003 check this formula. The curvature is positive in the lowest band and alternates sign with the ordered index at this point. In particular the excited-band p=0 that we use is a stationary point, not a minimum in every direction. The axial coefficient is always one.

For unphased release from rest, semiclassical evolution of a narrow band obeys ẋ=∂ₚω and ṗ=−∂ₓω. At p=0 it predicts ẍ_X=−A C ∂_X C, ẍ_W=−C ∂_W C. Although m multiplies the momentum force, the inertial factor A/m enters the velocity change. A static field inhomogeneity can therefore distinguish bands despite the universal C. Small transverse group velocity v also gives the phase rate on the moving center relative to rest,

    (ω−pv)/(Cm)=1−v²/(2AC²)+O(v⁴).

The candidate metric predicts 1−v²/(2C²)+O(v⁴). score.py evaluates the exact Bloch frequency and derivative at p=.02 and .1 for X and W. This test compares dispersion relations without imposing an initial Lorentz factor.

Adding undirected fifth links of weight n² in each direction contributes 2n²Σ(1−cos 5pᵢ), since a fifth step is counter neutral. The resulting curvature ratio is (25n²+A)/(25n²+1). This is a dispersion control, not a new field simulation. Physical comparison of limiting speeds requires rescaling the common spatial or temporal unit.

## Independent field propagation

A neutral gradient varying only along X leaves p_Y=p_W=0 invariant. The exact one-dimensional linearized reduction retains the periodic potential V(x)=2−2cos(2πrx/5). Along W take the transverse p_X=p_Y=0 eigenvector, leaving the constant potential V=λⱼ. The real field uses a conjugate pair of counter characters. Transverse directions are plane modes. The measured energy center is along the gradient per transverse cell, not a fully localized three-dimensional packet.

Set fixed boundary values at ±K with K=7σ+600 and impose zero perturbation there. For b=0 the static profile Q(x)=gx solves the graph equations exactly. For general b set the boundary values from gx−b(gx)²/2, then solve the interior equilibrium by iterating a tridiagonal weighted-Laplacian correction. For an edge write u=Q_i−Q_j, E=exp[b(τ_i+τ_j)]. Its first derivative at i is E(u+bτᵢ′u²/2). Its second derivatives are

    Lᵢᵢ=E[1+2bτᵢ′u+(bτᵢ″+b²τᵢ′²)u²/2],
    Lⱼⱼ=E[1−2bτⱼ′u+(bτⱼ″+b²τⱼ′²)u²/2],
    Lᵢⱼ=E[−1+b(τⱼ′−τᵢ′)u+b²τᵢ′τⱼ′u²/2].

Assemble these on the chain and add exp(2bτ)V on the diagonal. With D=diag(exp(aτ)) and physical perturbation δq=Dw, the tangent dynamics become ẅ=−DLDw. Initially w=0. The velocity is proportional to exp[−x²/(4σ²)], times the zero-momentum five-cell eigenvector on X. It is normalized to unit squared norm. There is no imposed traveling phase. Assign each edge's quadratic variation to its midpoint and local terms to their vertices. For the resulting center X_E(t) the reported acceleration coefficient is −2[X_E(t)−X_E(0)]/(g t²). The prediction for general b uses the actual central gradient (τ₁−τ₋₁)/2 and C(0)². The tests compare these finite-time numbers to the narrow-band, weak-gradient limit.

The first velocity-Verlet pass for b=0 showed endpoint errors up to .08886 in this acceleration coefficient at dt=.025 for σ=160, g=.000005. Its maximum sampled energy error over all stepsizes was .00146. The center is a small residual of the energy distribution, so checking only total energy was inadequate. We retained these rows in fall.txt and repeated the calculation using independent.py. It propagates w and its velocity by sin(t√H)/√H and cos(t√H) with H=DLD. A cosine transform constructs the polynomial coefficients on [0, max diagonal+2 max absolute off-diagonal+.01]. Chebyshev recursion applies them to the initial velocity. The results at 1024 and 2048 terms agreed to 8.26×10⁻¹¹ in acceleration, with sampled energy error below 8×10⁻¹⁴ and static equilibrium residual below 3.5×10⁻¹⁸. The remaining discrepancies measure finite packets, times, gradients and preparation effects. They do not all improve monotonically with width.

## Deflection in a weak prescribed exterior

Set a=1,b=0 and Q=−μ/r outside a central region. This solves the static continuum equation outside the origin, independent of the probing field. It is not an exact global static solution on a finite periodic graph. The rays assume a long variation scale compared with the wavelength and a fixed band. Let the incoming momentum be along W with impact parameter B along X. In units of B, ε=μ/B and C=exp[tanh(−ε/√(X²+W²))]. Write ω=C√h(p). The integration uses W as the independent variable,

    dX/dW=h_X/h_W,
    dp_i/dW=−2h ∂ᵢlog C/h_W,

where h_X,h_W in the denominators and numerator of the first equation denote momentum derivatives. The integration starts at W=−60 with X=1,p_X=0 and ends at W=60. Inputs p_W=.1,.2 and ε=10⁻⁵,10⁻⁶,10⁻⁷ require no boost. The continuum control uses h=m²+|p|². The lattice calculation uses the exact band along the ray with the Hellmann–Feynman derivative.

To first order in ε the outgoing transverse momentum change is −√h times the integrated transverse gradient of log C divided by the incoming group speed v. The corresponding change of transverse group velocity is A/√h times this momentum change. Thus the signed inward angle is

    δθ = (2μ/B) A/v² + O((μ/B)²)   at fixed v.

A neutral mode has A=1 and v→1 at long wavelength. The normalized ratios in rays.txt divide by (2ε/v²)60/√3601 to account for the finite path. In a weak metric with lapse 1+Φ and spatial scale 1−γΦ, Φ=−μ/r, light's coordinate speed is 1+(1+γ)Φ to first order. Integrating its transverse gradient gives 2(1+γ)μ/B. The radar metric corresponds to γ=0. The weak GR comparison takes γ=1. The normalization uses axial motion because transverse slow fall has no universal strength in the unit graph. No observational data or strong-field interpretation enters the comparison.

## Reproduction

Run `sh replay.sh` to send the Python files to a fresh cloudml directory, execute under single-threaded NumPy/SciPy and retrieve checksums and numerical outputs. All numerical computations were run on cloudml. continuous.txt columns are r, zero-based band, axis, a, b, σ, g, predicted acceleration coefficient, observed values at 80,160,320, maximum sampled energy drift, static background residual and maximum change on doubling polynomial order. fall.txt records r, band, axis, σ, dt, g, a, prediction, three observations, energy drift and boundary energy fraction. rays.txt gives r, band, axial momentum, law, speed, prediction and the three normalized deflections in decreasing ε order. report_data.txt and score.txt summarize the tests.
