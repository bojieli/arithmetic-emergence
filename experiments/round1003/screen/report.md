# R1003 · Screening the injected wave

Ordinary series relaxation assigns each label its own corrected strain and ignores the graph cost of separating labels. In a long but finite lattice that can place energy in massive modes during preparation. Here the wave alone uses the positive coupled gradient corrector. The rest body and its initial corrector are unchanged for the planned clock comparison in R1006.

[Protocol](protocol.md). R996 found an even scalar age of −5481.54 microtime at rest for the original R998 three-pulse test. A reduced source model suggested two contributions of similar size, one carried along the pulse and one from oscillations left behind by the launch mismatch. [Prediction frozen before the screened evolution](prediction.md). The design and expected direction were informed by the original R998 free-field result.

## Cell solve

At h=.04 take all 78,509 sites of the T=960 box centered at emitted offset 67500. The clock is at offset 65000. Close this coefficient list into a periodic cell solely for this solve. Its artificial seam is far outside the launch region. With D the forward difference in mesh units and B the actual positive bond stiffness, solve for the unique zero-mean χ minimizing

    ⟨ (1+Dχ)ᵀB(1+Dχ) + h² χᵀMχ ⟩,
    (D* B D+h²M)χ = −D* B 1.

M is the same right-hop graph Hessian used in R996. The sole kernel consists of spatially and internally constant fields. [screen.py](screen.py) uses conjugate gradients preconditioned by replacing B with .65 and M with .35 times projection off the common label vector. The preconditioner constants affect solver speed only. The measured RMS residual (`screen.log`) is 9.92×10⁻¹². Mean flux is constant to about 6×10⁻¹², giving the long-cell neutral speed .718650126. We keep the supplied c=.712768190 in the incident timing and velocity profiles, isolating the preparation change.

Use X(t=0)≈U+hχ U_z for the neutral displacement and similarly for its initial velocity, with centered differences of U. The original launch uses Dχ₀=H/B−1 with H=c² and zero mean for each label. Its physical correction hχ₀ reaches 1.067. The coupled correction is between −.568 and +.541. No correction is applied to the *evolution* after launch. [init.py](init.py) is the standalone matter-plus-wave helper generated from R998. It reads or generates a cache named for h,T. That cache is specific to the walk and origin. Do not reuse it with unrelated walks of identical length. R1006 uses the exact χ array. The helper audit (`audit.txt`) matches the 1D solver to 2.2×10⁻²¹ on input fields after removing matter.

## Initial energies

[energy.py](energy.py) uses the full nonlinear quartic, unit inertia, cell averages and h-weighted sums per transverse area. The positive pulse gives the following values (`energy.txt`) times 10⁻⁶. The energies for the opposite sign differ by less than .000001 in this table.

| Preparation | Kinetic | Axial | Onsite | Total | Integrated neutral force |
|---|---:|---:|---:|---:|---:|
| Series | .814667 | .814731 | .055874 | 1.685271 | .111747 |
| Screened | .815329 | .820785 | .007337 | 1.643451 | .014674 |

The initial integrated force falls by 86.9% and the RMS nonuniform acceleration falls from 9.26×10⁻⁶ to 3.68×10⁻⁶. The total energy also changes by about 2.5%. This is an intervention at fixed prescribed neutral envelope. It is not energy matched.

## Retarded source estimate

Write the local displacement from vacuum as u. At second order in amplitude the graph contribution to the mean scalar equation is −⟨uᵀM u⟩, because the linear graph force and the pure M(u²) term have zero label sum. Approximate the mean transport by a homogeneous one-dimensional wave operator at speed C. For a nonnegative source S the induced mean field satisfies

    ṁ(t,0) = −1/(2C) ∫_{|z|≤Ct} S(t−|z|/C,z) dz.

The term carried by the wave uses S=h²⟨χᵀMχ⟩ U_z(t,z)². The static launch adds a mismatch δ=χ₀−χ. Model it as oscillating at the launch sites with average squared amplitude one half, contributing S_extra=h²⟨δᵀMδ⟩ U_z(0,z)²/2. This neglects spatial transport of released modes, cross coherence, nonlinear feedback and variation of the neutral transport. The factor one half is a harmonic time average. It is only an approximation.

[estimate.py](estimate.py) evaluates the sources at retarded times and integrates twice for age. At C=c the moving screened term gives −2599.16 microtime in the 880–960 average. The stationary mismatch gives −2873.19, for a sum −5472.35 versus −5481.54 measured for the original series launch. The close match is retrospective. In contrast carrying the static corrector everywhere with the traveling wave would give −18451.48. Changing C to .718650 shifts the two-term prediction by less than 20 microtime. Changing the quadrature spacing .16→.32 shifts it by less than one microtime. Sensitivity (`estimate.txt`).

### Scope of the reduced model

For the original graph and a small departure from vacuum, the average of M u vanishes identically. Contracting the quadratic term gives the positive graph energy of u, so the source sign follows without fitting. The local magnitude requires the perturbation's actual time evolution. Treating the stationary part as immobile and replacing its cross term with zero is stronger than nonnegativity. Neither energy conservation nor the corrector equation alone guarantees these approximations. The integral model assumes an infinite plane pulse, neglects transverse spreading, and approximates transport of the mean with the constant axial c. It uses the wave without clock matter. It does not describe nonlinear scattering by a clock or the instrument's phase readout.

## Direct control setup

Use the same CPU solver and ±.008 injection as [R996](../../round996/neutral/report.md) at T=960, including the original three pulse weights (1,−2,1) and no clock. The launch law, velocity, corrector on both displacement and velocity, and precision match R1006. The supplied initial charge has changed, so this does not compare equal total energies. Evaluate the free label mean at rest and along both prescribed R947 trajectories. Integrate the scalar contribution and, separately, the full point prediction ∫[(1+m)√(1−v²)−1] dt. Report the mean of that age over 880–960. The half-difference and half-sum refer to opposite signs of the entire pulse.

### Measured result

The two prospective checks (`predict.sha256`) pass. The screened free scalar age at rest has even part **−2537.50** microtime, versus −2599.16 from the retarded model. The ordinary late mean scalar is −6.762 ppm, versus −6.899 predicted. Relative errors are 2.43% and 2.02%. The fitted integrated-age slope is −6.769 ppm. These tests support an important role for graph excitations in the original pulse. They do not uniquely identify stationary mismatch and traveling contributions.

| Mean age over 880–960 in microtime | Plus | Minus | Odd | Even |
|---|---:|---:|---:|---:|
| Screened, at rest | −1392.68 | −3682.33 | +1144.82 | −2537.50 |
| Screened, scalar on matched paths | +20062.00 | +17764.61 | +1148.70 | +18913.30 |
| Screened, total on matched paths | +9125.37 | +6827.98 | +1148.70 | +7976.67 |
| Series, total on matched paths | +5049.84 | +5008.06 | +20.89 | +5028.95 |
| Predicted total change | +4075.54 | +1819.91 | +1127.81 | +2947.73 |

Screened results (`score.txt`) and forecast hash (`forecast.sha256`) were frozen before viewing the R1006 clock measurements. The matched even prediction lies 27.1% below the homogeneous +10943.14. Re-solving the point ODE with the free screened signal gives +7991 to +8010 even, +1144 to +1147 odd across three choices of spatial interpolation stride. The first integrated impulse at 350 is .007885 versus .007883 previously. The odd integrated impulse at 960 is below 6×10⁻⁸ in magnitude. Thus a near-return in velocity does not imply a correct age. For the prescribed point trajectories the late fitted odd slope in the age record is about −1 ppm even though the age itself has a large positive odd term.

The free nonuniform component is sharply reduced after the waves pass. On 800–960 the RMS nonuniform label displacement in ppm drops from 7.42 to .114 for positive launch and 7.19 to .120 for negative. On 390–510 the corresponding RMS remains about 23. The component following the wave persists. Paired checks (`paired.txt`). The charged Fourier k2 amplitude alone on 880–960 falls to .056 and .062 ppm RMS. The old values were 3.64 and 3.43 ppm to two decimal places.

### Why the odd signal grew

Screening changes more than the relative internal coordinates. The original series χ₀ has zero label mean at every site because each bond is a permutation of the same stiffness list. The screened primitive has a label mean that varies with position, spanning −.158 to +.165 in physical units. Applying it to the pulse adds a small spatially varying neutral displacement and velocity. The unexpectedly large odd age motivated a separate **retrospective** diagnostic.

Propagate the label means of these two launch differences as free scalar Cauchy data by d'Alembert's formula. No body measurement or fitted coefficient enters. At the measured cell speed .718650126 the predicted increase in odd age at rest is +1128.23 microtime, versus +1127.98 measured. Using the asymptotic c gives +1146.10. At the former speed the full 0–960 center difference trace has .254 ppm RMS error compared with signal RMS 2.244 ppm. The close agreement of the integrated value is stronger than the pointwise agreement. [Calculation](odd.py), results (`odd.txt`). This directly identifies an important scalar preparation effect. The supplied χ is the minimizer for a uniform macroscopic gradient. Subtracting its label mean pointwise would be a different constrained preparation.

## Reproduction

Run `sh replay.sh` with the local R408 Python environment or `FULL=1 sh replay.sh` to repeat both CPU time evolutions using R996's compiled solver. The stored χ array (`chi.npy`) is used by R1006. The helper checks shape only, so a changed box, graph, origin or word requires a new cache. Both histories together and χ occupy about 100 MB. No GPU results enter the free predictions.
