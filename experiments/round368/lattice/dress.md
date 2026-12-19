# Launch correction control

The same microscopic flow admits alternate launch data. This test changes only the preparation, while matching the local initial angular proxy of each site in the original launch. This procedure does not solve a nonlinear eigenproblem.

For a spatially uniform carrier with period five, the five-step rows vanish. In canonical Q, q=Q+Q²/2+O(Q³), so the wave equation through order two reads

    Q_tt + L Q = −Q L Q − L(Q²)/2.

On v(x)exp(iθ), θ=2πz/5−mt, H_r=[diag(4−2cos(2πrx/5))−X−Xᵀ]/8 is the cell Laplacian. Here X shifts the five x residues and all primitive steps reduce to ±1. H_1 v=m² v. Matching the static and second harmonic terms of Q=2η v cos θ +η²(Y₀+2Y₂ cos 2θ) gives

    H₀ Y₀ = projection off constants of (−2 m² v² − H₀ v²),
    (H₂ − 4 m² I) Y₂ = −m² v² − H₂ v²/2.

The omitted mean is handled by the slow Poisson profile s. Y₀ has zero average. The smallest absolute denominator for Y₂ is 0.03872. Finite carrier width may couple to other frequencies. This is a local asymptotic expansion, with no prediction of an exact breather. For each site the proposed launch uses

    Q = F(s) + 2η v cos θ/√c(s) + η² (Y₀ + 2Y₂ cos 2θ),
    P = 2mη v √c(s) sin θ + 4mη² Y₂ sin 2θ.

F(q) is the primitive of 1/c with F(0)=0. The first harmonic is an oscillator at the local frequency mc(s). The second harmonic uses the vacuum frequency to the stated order. In the local-only control Y₀ and Y₂ are both zero. For each site fix η≥0 by 2mη²v²+8mη⁴Y₂²=J_original where J_original is computed directly from the launch Fourier coefficient of F(s+a cos θ) and P=m a sin θ. This matches the initial local J=J₁+2J₂, up to roundoff. It changes total energy, transverse gradients and bare mode occupation. No fit to future evolution.

Compare local-only, second-order, original, and zero-seed second-order through at least 4 tB. Test radii 16, 20 and 28 where feasible. Forecast reduced early transient energy export and reduced first harmonic breathing for the second-order seed compared with local-only at large radius. Quantify by export at 4 tB, standard deviation of J(<R)/J(0) over 1 to 4 tB, and J(<2R)/J(0) over 3 to 4 tB. Inspect persistent leakage separately. Changes at small radii are uncertain given finite width.

An initial implementation double-counted the second-harmonic contribution to J. The true J₂ is 4mη⁴Y₂², hence its contribution to J is 8mη⁴Y₂². The first two R16 attempts gave initial discrepancies −.018526 and −.016022. They are preserved separately under predressed16 and predbare16, with source preliminary.cu. The mismatch was diagnosed by the prespecified initial-data check before the R20 second-order cases started. All corrected cases use the coefficient eight and the R16 cases were rerun. Local-only data have zero second harmonic in Q and are unaffected. Use only the corrected cases for matching comparisons.
