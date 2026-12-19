# Does transverse localization stabilize the embedding?

**The 150-site localized profile suppresses the broad long-wave instability of a uniform oscillation, but it leaves an extremely weak first-band instability and can admit stronger resonances at higher frequencies.** Adding more copies of the same profile preserves every existing unstable mode. This type of spectral gap cannot pick out three dimensions.

This study separates a periodic orbit, where a growth exponent is defined, from a finite written trajectory. The written trajectory is neither periodic nor the moving joint experiment.

## Exact transverse reduction

Use the [round 69 extension](../../round69/extension/report.md) with B = ¼δ₁ + δ₅ on a 150-site cycle, g positive, Bg + 0.2g log g = 0. On an unperturbed field g(j)u(t,x) let the perturbation be v(j)h(t,x). For the ideal log force the transverse operator is

    L = −B − 0.2 diag(log g).
    L v = λ v,
    δ²_t h = A h + [0.2 log|u| − 0.8 − λ] h.

A is the base difference operator. The second equation applies between fixed additive writes, which have identity derivative. It also applies to the sampled orbit below since no background sample reaches the floor. For a scalar oscillation in continuous time the logarithmic singularity at a crossing is integrable. More general fields with extended zeros require separate analysis.

Define hᵢ=vᵢ/gᵢ temporarily. Direct expansion gives

    ⟨v,Lv⟩ = ∑_{edges i,j} wᵢⱼ gᵢ gⱼ (hᵢ−hⱼ)².

Each edge is counted once. Hence the ground state is g, simple at eigenvalue zero. With k added directions the transverse operator is a sum on tensor factors. Its eigenvalues are sums, so its smallest positive eigenvalue equals the single-axis gap for every k≥1. Any unstable mode in k directions remains available in k+1 by tensoring with g. Additional sums can enter other instability bands. A fixed integer selected by the first gap alone is impossible in this family. If the base already contains an unstable perturbation, taking v=g also preserves that instability.

## A mode extremely close to the first band edge

[Round 69 collective](../../round69/collective/report.md) proves the first instability interval for a uniform temporal oscillation is 0 < λ < 0.2 in continuous time throughout the stable well. The observed spectrum begins at approximately 0, 0.2, 0.342832, 0.342832, 0.396589. Binary64 cannot determine which side of the edge the second eigenvalue occupies.

For the specific 150-cycle we certified a strict inequality by an odd trial vector. Refine the even log profile q=log g with decimal Newton iteration, then certify a root in a sup ball of radius 10⁻⁴². The rational contraction proof repeats the procedure in the extension study with a 10⁻⁴⁸ grid and degree 109 Taylor expansion, using 27·3¹¹⁰/110! as the bound for the exponential remainder. The checked bounds are 5.9×10⁻⁴⁸ on the residual, 42.916 on the approximate inverse norm and 3.59×10⁻¹⁴ on the contraction factor. This ball lies inside the earlier locally unique root neighborhood.

Use odd reflection with zeros at indices 0 and 75. Solve the shifted odd problem numerically near 0.2 to propose a vector v, then round to integers. Since g is even this v is orthogonal to g exactly. Replace q by its rigorous componentwise lower bound in ⟨v,(L−0.2I)v⟩. Integer arithmetic after clearing denominators gives

    0 < λ₁ ≤ ⟨v,Lv⟩/⟨v,v⟩ < 0.2 − 1.56 × 10⁻²⁶.

The proof certifies the direction of the inequality. Separate odd-sector pivot counts at 45 and 65 decimal digits give an estimated offset −1.56423 × 10⁻²⁶. The exact integer trial vector and log-profile center are retained in results.json. This splitting is a finite-cycle result. It need not have the same sign on larger cycles. It is much too small for ordinary floating-point growth measurements. For the sampled half-period-16 orbit the first unstable interval also contains this mode by the upper-edge result of round 69. Its sampled lower edge is about 0.01834.

## Larger resonances

We hold the spatial graph fixed, choose time step 0.2/F and shoot two equal adjacent maxima to reach opposite values across the quarter-period crossing. Each half-period lasts 3.2. No background tick samples zero. For each spatial eigenvalue multiply the tangent matrices with rows (2−dt²[λ+0.8−0.2 log|u|],−1) and (1,0). For half trace notation here q denotes the full trace of the half-period matrix. The exponential rate is acosh(max(1,|q|/2))/3.2. Jacobi diagonalization gave maximum component residual 5.33×10⁻¹⁵. We exclude indices 0 and 1 from the numerical higher-band count because direct evaluation near a band edge can yield spurious growth.

    F    uniform maximum    localized higher maximum    index   two excited axes maximum
    1        0.03305                0.00826                70             0.01025
    2        0.03828                0                      –              0.01119
    4        0.04062                0.00459                71             0.01167
   16        0.04230                0.00605                71             0.01207
   64        0.04271                0.00616                71               –
  256        0.04282                0.00617                71               –

Uniform means replacing g by 1 on the same cycle. The higher-mode reporting threshold is 10⁻⁵. The last column scans sums of two positive modes. A dash there means untested. The strongest coarse pair near λ=2.93389 ceases to grow under refinement. An independent continuous-time calculation with matched period 6.4 gives a growing mode at λ=3.03608084 (index 71) with rate 0.00616932, about one e-fold per 162 time units. These rate estimates are numerical.

For that check set u=A sin θ on the rising quarter and θ=πs²/2. Energy conservation gives dt/dθ = [1.1−0.2 log A+0.2 tan²θ log(sin θ)]^(−1/2). Solve for quarter length 1.6. Compose exact constant-frequency transfer matrices at midpoint samples of s. By time reflection the half trace is 2(ad+bc) for quarter matrix entries a,b,c,d. Using 512, 2048 and 8192 subintervals gives rates 0.006169279, 0.006169322, 0.006169324 for index 71. This limit holds the spatial lattice fixed.

## Nonlinear and written controls

For F=1,4,16 we evolved the full 150-site nonlinear recurrence with opposite perturbations on each starting slice separately. Projection of centered differences onto each normalized eigenvector gives the half-period tangent trace. At perturbation 10⁻⁷ the largest absolute discrepancy over modes 1,2,69,71 was below 3.8×10⁻⁷. At F=1 for index 69, the predicted trace after 60 half-periods was about 5.092. The maximum absolute discrepancies over these 60 measurements fell from 0.117 to 0.000871 to 0.00000876 as the perturbation decreased from 10⁻⁵ to 10⁻⁷. This checks the linear regime and allows for nonlinear departure at finite perturbations.

Finally we propagated the exact tangent reduction on the separate [round 63](../../round63/symmetry/report.md) written trajectory (a,b)=(1,2), constant along w. Initialize h=1 on both starting slices at all 625 cell sites. Monitor the root mean of h² plus squared backward velocity. At 600 post-write ticks the respective norms for indices 1,2,69,71 were 0.977, 0.992, 0.992, 0.901 from unit initial norm. The in-profile mode 0 reached 16.99. This probes one initial tangent direction per mode at a different temporal amplitude. Short-time preservation of the earlier arithmetic signal is consistent with instability of the periodic reference. The experiment gives no verdict about worst-case perturbations of a moving carrier.

## Replay

Run `python3 run.py` with Python 3 and a C++17 compiler. The script reads the round 69 extension results, including its log profile, and writes local results.json. No GPU or third-party packages are required. The high-precision certificate uses rational comparisons after a numerical proposal. Remaining spectra, rates and nonlinear comparisons use floating-point arithmetic. This was an exploratory stability test.
