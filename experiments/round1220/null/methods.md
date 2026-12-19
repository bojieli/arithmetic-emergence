# R1220 | Verification details

The physical-space solver uses length 1280 and the R1219 quintic transition at cu=96…160 plus the compensating transition displaced by 384. On a right-moving background ρ the microscopic bond strain g₀=Gρ is shared by all labels. For a graph eigenmode choose the phase of the internal edge coordinate so that the incidence D acts as m and Dᵀ as m. This is possible since D is circulant with singular value m. The linear tangent equations are

    y = z + m g₀ Gq,
    q̈ = −G* (B Gq + m g₀ y) − m²ρ² q,
    ż = Ωp,    ṗ = −Ωy.

Prepare z=−m g₀ Gq and p=0. Evolve ρ with the discrete wave equation. In the prescribed background control use analytic ρ and omit all edge terms. This control isolates spatial dispersion of the charged waves. The [solver](evolve.cpp) uses the forward physical gradient G, its exact adjoint, Ω=.8/h and a fourth-order composition of three leapfrog maps with fractions α,1−2α,α for α=1/(2−∛2). Evaluate the analytic coefficient at the actual stage times. Initialize q=exp(−x²/(2W²)), q̇=−imq, except for the matched overlap test. Record the complex trace with eight spatial interpolation sites. At h=1/8 halving the time step changes central field values by at most 2.60×10⁻⁶. At h=1/16 retaining the discrete neutral background and edge response changes the prescribed-background result by at most 5.74×10⁻⁶.

[The map](mapping.py) integrates the polynomial on each front segment exactly up to floating arithmetic. Newton iteration uses ∂X/∂x=(1+ρ²)/2 to locate the common detector without reference to any measured clock. Independent integration of ρ² checks the map. The interval count includes a 10⁻¹⁰ tolerance for duration exactly 32. At r=.8 a plateau interval with 164 sample steps lasts exactly 32 transformed units. Strict floating comparisons can incorrectly omit some such intervals. The plateau window therefore includes all 7,875 pairs. This also changes some counts in the full window relative to R1219.

For wave number p use ω=√(m²+Bp²), f=(1+m/ω)/2 and integrate
    exp(ipX)[f exp(−iωT)+(1−f)exp(iωT)]
against a Gaussian with standard deviation 1/W. The matched launch uses q̇=(1+ρ²)Qₜ/2+c(1−ρ²)Qₓ/2, with both derivatives evaluated on the transformed t=0 slice. W=36 uses matched data for −320<x<−96 and ordinary Gaussian elsewhere, where the field or difference is negligible. Hermite quadrature with 384 nodes evaluates all detector signals. An independent Fourier sum on period 2560 truncated at 10/W gives central signal differences below 2.1×10⁻¹⁴. For spatial profiles use the Fourier sum and verify by doubling its period. A direct 256-node Hermite diagnostic lost precision in the remote tails for W=12. The [revised tail check](tail.md) uses the Fourier sum there. No W=12 launch used the inaccurate tail quadrature.

[Clock scoring](score.py) uses monotone cubic interpolation of stationary time against negative unwrapped phase, with ordinary cubic interpolation as a sensitivity check. When the transformed age exceeds the simulated rest duration, generate the longer rest reference from the spatial Fourier spectrum and the exact two-dimensional transfer matrix of the same discrete leapfrog composition. Its agreement with the reference integrated to 256 is checked at h=1/8. The independent comparison uses that same longer reference for every r. [Verification script](verify.py) · Diagnostic log (`verify.log`)

Run bash replay.sh for checks and recomputation from the compact histories, including the R1219 inputs. In a fresh copy without the data directory run SOLVE=1 bash replay.sh to regenerate all physical-space evolutions. The run requires NumPy, SciPy, clang++ and up to four CPU workers.
