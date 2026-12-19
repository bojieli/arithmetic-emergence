# A three-dimensional focus for a 9.9-unit interval

A free positive-frequency wave can keep over half its intensity and signed charge inside a sphere of radius four throughout the time interval [29.4,39.3]. It requires a coherently prepared incoming wave over a large region. It then disperses. The construction shows that the interval required for a separate feedback experiment is feasible for a free three-dimensional receiver in isolation. No operand or feedback drive is present. The calculation says nothing about successful decoding in this geometry.

## Radial reduction

Take c and m from the low-energy second character of the affine lattice, c≈1.09951 and m≈.537. Write ω(p)=√(m²+c²p²). For a radial positive-frequency solution in three infinite spatial dimensions the radial displacement multiplied by radius and √(4π) is the sine transform

    V(r,t) = √(2/π) ∫₀ᴾ f(p) sin(pr) exp[−iω(p)(t−34.35)] dp.

Use P=2π/5, and define W by replacing f with ωf. Regularity at the origin follows by taking the limit of V/r. The total intensity is ∫|f|²dp and the total signed charge is proportional to ∫ω|f|²dp. Their fractions inside R=4 are ∫₀ᴿ |V|²dr and ∫₀ᴿ Re(conj(V)W)dr divided by these respective totals. The constant relating canonical momentum to the time derivative cancels. Signed charge can have negative density.

## Choice of spectrum

Maximize the average intensity fraction at the four offsets ±4.95 and ±4.05 around 34.35. For the unit-norm radial spectrum this is a Rayleigh quotient with real kernel

    K(p,q) = (2/π) ∫₀ᴿ sin(pr)sin(qr)dr
             × [cos(4.95(ω(p)−ω(q)))+cos(4.05(ω(p)−ω(q)))]/2.

Use Gauss–Legendre grids of orders 72 in momentum and 32 in radius. For quadrature weights w choose the top unit eigenvector v of √wᵢ K(pᵢ,pⱼ)√wⱼ. Its eigenvalue is .585393. The witness is the explicit smooth interpolation f(p)=Σ K(p,pᵢ)√wᵢ vᵢ/λ on [0,P], zero outside, with the same 32-node inner quadrature. recipe.json (`recipe.json`) fixes the real vector and λ. The result uses this finite witness only. It needs no claim that the exact optimizing solution was found. The preparation was selected using these four times, and the dense interval is the additional test.

## Bounding unsampled times

At 0.05 spacing the lowest intensity and charge were .55404159 and .55603093. Both occurred at the endpoints. At the center they were .75176 and .73564. Symmetry about the focus follows because f is real. For the interpolation check let A be the orthogonal projection onto [0,R] conjugated by the sine transform and restricted to the band. Its operator norm is at most one. For normalized f the intensity fraction has the form ⟨f,exp(iΩt)A exp(−iΩt)f⟩, Ω the multiplier by ω. Twice differentiating gives a double commutator. Replacing Ω by Ω minus the midpoint of its spectral interval leaves the commutator unchanged and gives the bound

    |I″| ≤ (ω(P)−m)².

For charge replace A by (AΩ+ΩA)/(2〈Ω〉), multiplying the bound by ω(P)/〈Ω〉. Linear interpolation of a twice differentiable function incurs at most h² sup|F″|/8 between samples. This gives intensity ≥.55376 and charge ≥.55552 throughout the interval using the measured quadrature values. The same argument for the local phase numerator Re(conj(∫pf exp(−iωt)dp)∫pωf exp(−iωt)dp) uses the rank-one operator with norm ∫₀ᴾ p²dp=P³/3. Its lower bound .08796 ensures strictly increasing negative phase in the specified interval.

The time inequalities are analytic. Evaluation of the witness uses floating-point quadrature. Three quadrature orders, 72×32, 96×64 and 128×96, agree to better than 10⁻¹⁰. For a scale check, the ellipse with Bernstein parameter 1.5 on [0,P] has imaginary extent π/12<m/c, so the principal square root is analytic there, with |Im ω|≤c|Im p|. All finite kernel terms are analytic. The elementary Gauss error estimate for an analytic function bounded by M on this ellipse is 4PM·1.5^(−2n)/(1−1/1.5), by truncating its Chebyshev expansion at degree 2n−1 and using positive weights. The spatial integrand is entire in r, using the analytic product of the t and −t transforms for squared magnitude. This check and independent grids support numerical convergence. No directed-rounding certificate is claimed.

## Upper bound on lifetime

Temporal Plancherel with the strictly increasing frequency ω(p) gives, for every radial positive-frequency state in this band,

    ∫ I(t) dt = [∫ |f(p)|² 4 J(p)/ω′(p) dp] / ∫ |f(p)|²dp,
    J(p) = ∫₀ᴿ sin²(pr)dr = R/2 − sin(2pR)/(4p).

The removable zero at p=0 is harmless since J≤p²R³/3. Therefore the total length of the set of times above one-half cannot exceed twice the supremum of 4J/ω′. The script bounds it on 100,000 subintervals. On [a,b], J≤J(b)+(b−a)R²/2 and ω′≥ω′(a). The second bound 4R³ b ω(b)/(3c²) on the quotient also covers the first subinterval. With the specified parameters this yields a numerical upper bound of **24.25 time units**. This fixed-origin result applies to the infinite, free, radial positive-frequency equation. Periodic echoes, externally supplied waves and nonlinearity are outside the proof.

## Transfer to the finite lattice

For each occupied vector p take displacement coefficient f(|p|)/|p|, interpreted continuously at zero. Use the same second-character cell and positive branch on each of five bands. The first preparation uses the continuum phase 34.35ω(p). The follow-up uses the corresponding forward discrete eigenangle θ for four substeps, replacing the imposed phase by 34.35θ/(4δ). Both require global preparation. An exact finite-mode calculation reconstructed all physical sites inside the sphere. The table reports the smallest of both fractions over the four times, with the full unprojected denominators. The discrete tests in this table do not bound intermediate times.

| d | L | Continuum launch phase | Matched lattice phase |
|---|---:|---:|---:|
| 2 | 90 | .46811 | .56668 |
| 2 | 120 | .46810 | .56668 |
| 8 | 90 | .54901 | .55482 |
| 8 | 120 | .54901 | .55482 |

At d=2 the original preparation missed the first sample. Correcting the phase after observing that failure restored the four checks. The positive phase rate during the interval does not imply a monotone clock from launch. The finite records contain 11–15 nonpositive phase steps outside the focus interval on a .1 grid.

## Replay

Run `sh replay.sh scores` in this directory using Python 3 only. [verify.py](verify.py) reconstructs the explicit continuum witness, recomputes all three quadratures, bounds interpolation and lifetime, and reads the four-time finite lattice measurements from test.json and match.json. The larger parent study provides the C++ lattice reconstruction. The portable CPU calculation does not resimulate the discrete trajectories. The first [protocol](protocol.md) followed a preliminary continuum pilot. The [matched preparation](matched.md) was declared after the coarse-mesh miss.
