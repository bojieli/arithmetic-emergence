# R1218 · Two clocks including a central mode of H₅

The [R1211](../../round1211/together/report.md) timing test survives replacing its heavier ordinary harmonic with a light mode on which the central commutator acts nontrivially. On the finer grid the linear drive yields two calibrated ages of **77.95437 and 77.95390**, compared with **77.96236** along the measured path during 80 laboratory units after release. Localization is weaker. The energy fraction within radius 24 falls to .576 by the end of that interval, compared with about .746 in R1211. Both oscillations remain readable as this packet spreads.

## Which arithmetic is present?

Use (x,y,z)(a,b,d) = (x+a,y+b,z+d+xb) modulo five with generators X=(1,0,0), Y=(0,1,0). Left Y invariance gives functions of (x,z). Right X sends (x,z) to (x+1,z), right Y to (x,z+x). Taking X then Y adds one more to z than Y then X. Let D consist of positive X and Y differences divided by √8, including zero differences at x=0 for Y. Write M=DᵀD. Lifting to all 125 labels by copying over y commutes with both oriented differences, their adjoints, and all pointwise products. Thus the nonlinear field and both kinds of bond oscillators stay in this subspace when initialized there. [graph.py](graph.py) verifies the 125-site matrix action and lifted quadratic forms with per-label averages.

Let θ=2π/5. The ordinary mode is φ=exp(iθx). The second is ψ=v(x)exp(iθz). Substitution of v(x)exp(iqθz) in M gives

    H_q v(x) = [(4 − 2 cos(qθx)) v(x) − v(x+1) − v(x−1)] / 8.

Use the positive lowest eigenvector for q=1, normalized to mean v²=1. Its entries from x=0 are (1.823701, .881256, .245853, .245853, .881256). Its eigenvalue .129194 is below the q=2 minimum .172746. Negative q gives the conjugates. The linear frequencies m₁ and m꜀ are .415627 and .359436. The commutator multiplies ψ by a fifth root of unity while φ is unchanged.

## Launch and detector

At physical coordinate s take F=.009208151015845567 exp(−s²/288) times the amplitude scale. Initialize deviation u from the unit vacuum and velocity by

    u = F Re(φ + σψ)
    u̇ = F Im(m₁ φ + σ m꜀ ψ).

Set σ=+1 except in the sign control. For physical forward gradient g, use the [compensated solver](central.cpp) with B=.95, Ω=.8/h, bond displacement Z initially −D(g²)/2 and zero bond velocity. Potential energy includes B g²/2, |Z+D(g²)/2|²/2 and a|D[(1+u)²]|²/8 summed over orientations where applicable. Kinetic terms are u̇²/2 and |Ż|²/(2Ω²). Preserve the 768-period domain and fourth-order split update of R1211. The multiplier a is 1 for rest, 1−G for linear and (1−G/2)² for squared drive, with G=s exp(−s²/(2·96²)) sin²(πt/128)/128 during 0–128, tapered to zero over |s|=240–288 and otherwise off in time.

At one energy centroid with bond energy shared equally between endpoints, interpolate u on eight physical sites and form ⟨φ* u⟩ and ⟨ψ* u⟩ by averaging over 25 labels. The modes, their conjugates and the constant are orthonormal. At launch the projections are F/2 and σF/2 with phase derivatives −m₁ and −m꜀. All other components evolve freely. Their fraction of nonconstant label variance is 1−2(|⟨φ* u⟩|²+|⟨ψ* u⟩|²)/Var(u). This stays below .000483 at the detector in every record. The omitted constant component itself reaches magnitude .027. Small residual label variance does not imply small energy in unobserved fields.

Unwrap the negative argument of each projection relative to launch. Invert the matching mixed rest phase from t=0 by monotone cubic interpolation to measure age. Fine grid rest phase rates averaged over t=128–208 are .408029 and .352810, appreciably different from the linear frequencies. Accumulate path age as the sum of √(Δt²−Δs²/B) at .25 cadence. Compare age changes on every pair of endpoints in 128–208 separated by at least 32 path units. Divide each signed discrepancy and the direct difference between the two age changes by elapsed path age.

## Fixed tests and sensitivity

All ten comparisons (`scores.csv`) passed the [frozen criteria](protocol.md) on each of 17,955 overlapping intervals. Each error column shows its maximum absolute value in ppm. The speed is the fitted path slope divided by √B, used only for the speed gate.

| Control | Drive | Speed | Ordinary | Central | Pair | Minimum E24 fraction |
|---|---|---:|---:|---:|---:|---:|
| h=.25, dt=h/4 | Linear | .2242 | 209.80 | 226.77 | 101.33 | .5766 |
| Same | Squared | .2227 | 68.64 | 77.71 | 53.02 | .5918 |
| h=.125, dt=h/4 | Linear | .2243 | 208.61 | 225.93 | 100.97 | .5764 |
| Same | Squared | .2227 | 67.45 | 76.85 | 52.65 | .5916 |
| h=.25, dt=h/8 | Linear | .2242 | 209.79 | 226.77 | 101.33 | .5766 |
| Same | Squared | .2227 | 68.64 | 77.70 | 53.01 | .5918 |
| Coarse, σ=−1 | Linear | .2242 | 209.80 | 226.77 | 101.33 | .5766 |
| Same | Squared | .2227 | 68.64 | 77.70 | 53.01 | .5918 |
| Coarse, 1/16 amplitude | Linear | .2257 | 279.95 | 292.44 | 85.28 | .5753 |
| Same | Squared | .2241 | 102.92 | 110.52 | 47.37 | .5905 |

All speeds exceed .14 and paths are timelike. Relative amplitudes stay above .494 against the .05 gate, and phase increments are between .083 and .109 rad per sample. The error limit is 500 ppm and the retention gate is .5. Using lab time instead gives at least 25,676 ppm individual discrepancy. Energy minus supplied work drifts by less than 3.2×10⁻⁸ of initial energy. An [embedding check](verify.py) replaces ψ by exp(2iθx) so the Y edges contribute zero. Replaying the coarse linear case reproduces the archived R1211 data across all 14 common columns within 1.3×10⁻¹³.

A post-test retention check (`retention.log`) finds the fine linear and squared drives cross below 80% at t=115 and 118.5, before release. At t=216 the fractions are .562 and .577. This pilot provides no persistence or binding guarantee, no comparison of arbitrary internal preparations and no inference of the underlying group from elapsed time alone. The common gradient coefficient and drive coupling were supplied explicitly.

Run `sh replay.sh` here with the repository Python environment or set PY to a NumPy/SciPy interpreter. Move data/ aside first to regenerate all 15 records with two local CPU processes. Raw checks (`verify.csv`), run log (`replay.log`) and [hashes](freeze.sha256) accompany the scripts.
