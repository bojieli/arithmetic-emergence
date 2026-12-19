# R671 • Which internal modes can emit massless radiation?

**A third growing mode was missing from the R666 list.** At ω=.4154 the unassigned projection of the squared carrier predicted a rate near 1.55×10⁻¹³. A targeted outgoing solve then gave 1.547×10⁻¹³. This exceeds the two known rates by factors of 4.1 and about 150. The three massless contributions can also be estimated independently using only the weak envelope and internal matrices. That calculation agrees within 7% near .4154. It degrades at stronger binding.

## Selection and prediction

Write A for the j=1 carrier vector and χ for a j=2 perturbation in the b=.81765014 band. The uniform neutral source from the direct cubic interaction is proportional to

    S = ⟨A²,χ⟩,    D = m²+b²/2,    m=.41562694.

The inner product conjugates the first argument. Two virtual processes carry the same internal overlap at leading weak order. The orientation enters through |S|/(‖A²‖ ‖χ‖). Exact inversion symmetry forces this overlap to vanish for odd χ. The tested even projection has rank three.

At .4154, the normalized projection of A² onto the b band has norm .06050. The two earlier poles have normalized overlaps .02674 and .00440. The remaining projection has norm approximately .0541. Multiplying the .02674 pole's massless rate by (.0541/.02674)² gives about 1.55×10⁻¹³. This prediction used the two observed orientations and assumed a common radial shape. [third.py](third.py) targeted the remaining direction. The resulting mode (`tracks.txt`) has Ω=.0137699514 and overlap .054094. Changing R1200 to R1500 or raising the perturbation truncation N4 to N5 changes its rate by less than .01%.

At .414 the third pole has γ=4.0653×10⁻¹¹, compared to R666's two poles at 1.2301×10⁻¹¹ and 6.0623×10⁻¹². Halving h changes this rate by less than .001%. Massless radiation accounts for 46.1% of outward power and 96.1% of the signed growth rate. The difference arises from frequency weighting in the energy flux. At .413 it grows at 1.988×10⁻¹⁰, below the earlier 3.101×10⁻¹⁰ branch. Near .407 the same orientation gives 2.576×10⁻⁸, while the two other even ground modes have very different rates. The first guess at .407 selected the neighboring 2.308×10⁻⁸ pole. The full continuation (`tracks.txt`) separates these by their overlap and frequency.

## Independent weak calculation

The [reduction](universal.py) starts from the R482 carrier vector u with mean squared modulus one and the R666 radial Schrödinger–Poisson profiles F,U. Use x=r√(2mδ), δ=m−ω, and A=(δ/m)Fu. For each harmonic j write Mⱼ for the 25-site internal matrix. For a vector v, let [v] denote a diagonal matrix. To leading order the static massive neutral correction is (δF/m)²C with

    C = 1−|u|²−2m² M₀⁺ |u|².

The superscript + denotes the pseudoinverse omitting the uniform direction. Project the following matrix onto the even b² eigenspace of M₂.

    H = [M₀(|u|²+C)] + [C]M₂ + M₂[C]
        + Σⱼ { Vⱼ† Mⱼ Vⱼ − Jⱼ† (Mⱼ−[b+(j−2)m]² I)⁻¹ Jⱼ }
    V₁ = [conj(u)],    V₃ = [u],    Jⱼ = m² Vⱼ + Mⱼ Vⱼ + Vⱼ M₂.

The first line comes from the diagonal second-order variation. The sum includes direct products and the Schur complement of the two first-order sidebands j=1,3. This uses the weak, low-spatial-momentum denominators and omits the outgoing on-shell contributions to the frequency shift. The three eigenvalues are −23.78439, −15.79337 and −1.59580. Let q denote the transformed radial eigenfunction in the b band normalized by ∫q²dx=1. Differences in Ω/δ² are predicted by differences of −eig(H)∫q²F²dx/(2bm²).

|Weak eigenvector in this order|Predicted overlap|Computed at .4154|Predicted ΔΩ/δ²|Computed ΔΩ/δ²|
|---|---:|---:|---:|---:|
|R666 neighbor|.026366|.026741|0|0|
|R666 continued|.004460|.004403|−16.44|−16.01|
|Third|.054110|.054094|−45.65|−44.51|

The values in the computed columns are from the full harmonic pencil. The projected-matrix calculation was performed after discovering the third pole and has no fitted parameters.

## Why the leading massless amplitude is small

With A now denoting the conjugate carrier field including its radial envelope, let φ=sin(Ωr)/(Ωr) and I=∫χ A² φ d³x after the internal contraction. The outgoing source has direct term DI and two mediated terms. They involve the carrier's second harmonic B and induced j=1 perturbation ψ. Suppressing internal projection symbols and weak corrections, the radial equations are

    L_b B = −D A²,           L_b = −Δ+b²Y²−4ω²
    L_m ψ = −2D χA,          L_m = −Δ+m²Y²−(ω−Ω)²,

where Y denotes the neutral mean. Merely replacing the operators by homogeneous detunings gives an amplitude factor −1.5125 multiplying DI. This overestimates the .4154 result by a factor of 1.54. The cancellation depends on the radial projection.

Set p=2ω−Ω. Using the leading bound equations for χ and A, one obtains

    L_b(χφ) = −2Ωp χφ−2∇χ·∇φ
    L_m(Aφ) =  2ωΩ Aφ−2∇A·∇φ.

Move these operators by integration by parts onto B and ψ in the mediated terms 2b²∫Bχφ and 2m²∫ψAφ. Approximating b≈p and m≈ω in the resulting leading factors gives DI times 1+(p−2ω)/Ω=0. In the remaining gradient terms use B≈D A²/(2bΩ) and ψ≈−D χA/(mΩ). The result is −D∫∇(χA²)·∇φ/Ω²=−DI. This is a leading estimate in a weak, nearly resonant band with δ small compared to Ω and Ω small compared to m. It is not uniform at arbitrarily large outgoing wavenumber times core radius.

The full source decomposition (`analyze.txt`) confirms the cancellation. At .4154 on the continued mode, in units of the direct term the two mediated terms have real parts −60.81 and +58.83. Including the direct term and smaller channels gives −.98187−.00023i. Integrating the full source against φ reproduces the massless flux amplitude. At .407 the analogous continued mode gives −.03011−.00115i, far from the weak value. The three-term approximation (`thirdsource.txt`) using the actual carrier B and a radial solve for ψ is accurate to .1% on the third mode at .4154 and misses by 55% at .407.

With a unit Euclidean eigenvector v in the b band, s=|v†u²|/5 and k=2ω−b+λδ, λ=2.73119, the resulting signed rate contribution is

    γ₀ ≈ D² (δ/m)⁴ s² |∫F²q sin(kx/√(2mδ)) dx|² / [2bk√(2mδ)].

Predicted rates (`universal.txt`) for the three modes at .4154 are 3.809×10⁻¹⁴, 1.090×10⁻¹⁵ and 1.604×10⁻¹³. Full signed flux gives 3.788×10⁻¹⁴, 1.026×10⁻¹⁵ and 1.547×10⁻¹³. On the third mode at .407 the weak estimate is 4.773×10⁻⁹ versus 1.392×10⁻⁹ computed for the massless contribution alone. At this binding j=−1 supplies most of the growth.

## R631 commuting comparison

For the x,y-uniform R631 carrier, transverse momentum is conserved in the linearized equations. The Cswap Fourier check (`swapcheck.txt`) locates the b=.81765014 band at qx=2 for j=2. Its projection onto a uniform source vanishes to numerical precision. The entire uniform j=0 channel is forbidden for this perturbation. The qx=qy=0 state instead has b=.62228279 and overlap one. [R609](../../round609/commuting/report.md) finds that state radiates through the massless channel at γ≈2.82×10⁻⁶ for the mixed reference. Another Cswap mode at qx=1 couples to a massive neutral channel.

The native carrier populates several bands because the internal eigenvectors and their pointwise products differ. The distinction is an exact momentum constraint in the commuting uniform case and orientation-dependent coupling in the native mixed case. Both can have radiative instabilities. No conclusion about all commuting operators, formation, or permanence follows.

Run `bash replay.sh` to verify the reduction and rescore the stored data. Set STATIC=1 to recalculate the outgoing poles and full source terms. The calculations depend on the R482, R609, R641 and R666 files. The convergence tests refer to the perturbation operator on N4 approximate backgrounds. The tiny rates have no independent time-domain verification at these weak endpoints.

### Inversion-odd control

The same projected matrix on the two odd directions gives eigenvalues −23.06996 and −1.70923 and normalized massless overlaps below 4×10⁻¹⁶. Using the higher-frequency even line at .4154 as a common reference, the odd frequencies (`oddweak.txt`) were estimated before the outgoing test (`oddcheck.txt`). The difference divided by δ² is predicted to be 43.95. The two computed Ω values .01377217225 and .01376996358 give 42.89. Uniform j=0 projection vanishes by symmetry. The predicted radiative instability in the even multiplet is absent in that channel for both odd modes. At this endpoint the tiny remaining odd flux lies below reliable rate precision. The raw real parts around ±10⁻¹⁷ disagree with the flux balance and cannot establish the sign of growth.

### Two weaker held-out cores

The frozen weak predictions (`holdout.txt`) for the newly identified third mode give γ₀=2.12505×10⁻¹⁵ at ω=.41555 and 2.51961×10⁻¹⁸ at .41560. The full outgoing flux calculation (`finer.txt`) gives 2.09617×10⁻¹⁵ and 2.50455×10⁻¹⁸, within 1.38% and .61% respectively. Its normalized overlap at .41560 is .05410789 compared with .05410981 predicted. Radial h=1 and 2 agree to within 5×10⁻⁸ relative on both fluxes, with R2400 and R4000 respectively. These checks use the signed massless flux, not a fit to real-time loss. The raw real eigenvalue at .41560 differs by up to 56% from the flux estimate. The arbitrary precision needed for a comparably accurate direct real part was not used.

Use `python holdout.py` to recompute the predictions. The costly remote calculation in finer.sh uses the R666 directory layout. Running `python finer.py` locally with the same R666 files is equivalent, with four parallel large sparse solves. Only the compact text log is needed here. [R677](../../round677/crossover/report.md) extends the weak reduction to the competition between j=0 and j=−1.
