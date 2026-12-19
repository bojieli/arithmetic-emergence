# Does the word distance predict what a point detector sees?

**Answer.** The earliest nonzero impulse response recovers the unit word distance exactly for the specified positive, one-tick couplings. Realistic changes to the readout already break this equivalence in a noiseless model. A detector with a finite threshold can return times that violate the triangle inequality. Even ideal first arrivals cannot establish a unique microscopic transition law.

## Operational definitions

Let H be the free nilpotent group of class two on X and Y, with central Z = XYX⁻¹Y⁻¹. The baseline prediction d(g,h) is the shortest word for g⁻¹h using X,Y and their inverses at cost one. Work on the infinite group, with common clock, known emission time, unit impulse amplitude and calibrated receiver, and no source backreaction. Left invariance reduces arbitrary pairs to experiments from the identity e. The exponent of Z alone does not measure distance. For example, reaching Z takes four letters while reaching Z⁷ takes twelve.

The forward signal computation never queries a shortest-path table for its dynamics. Prepare u₋₁ = 0 and u₀ = δₑ. Write R_s u(g) = u(gs). Use the reversible real recurrence

    u(t+1) = 2u(t) − u(t−1) + Σ_s a_s [R_s + R_s⁻¹ − 2I] u(t),   s = X,Y,Z.

Baseline coefficients are (1/4,1/4,0). Controls weaken Y to 1/16 or add a Z coupling 1/256 with X,Y unchanged. In every case the positive spatial operator has norm at most 4Σa_s < 4. This follows termwise by unitarity. The preparation includes a velocity component. It is fixed across models. All predicted waveforms are synthetic.

For η > 0, Tη(g) is the first integer tick with |u(t,g)| ≥ η. At η = 0 use the first **strictly nonzero** response. No crossing by t = 18 is right-censored, not labelled an infinite distance. Ratios η are relative to the emitted unit amplitude. The baseline target set is the entire closed ball of radius 12, including e.

## Exact wavefront proof

For a given support of positive couplings, let d be the associated one-tick word distance. The recurrence cannot spread support farther than one edge per tick. For d(e,g) = t > 0 the onsite terms vanish at g in the update from t−1. Each remaining nonzero contribution comes from a neighbor at distance t−1. Induction gives

    u(t,g) = Σ_{shortest paths e→g} ∏_{edges along the path} a_edge > 0.

Hence T₀(g) = d(e,g), with an amplitude sensitive to both the coupling weights and the number of shortest paths. With phase-changing couplings destructive interference can defeat the strict inequality. This proof also explains what is assumed. Unit propagation time per allowed step and positive leading coefficients are dynamical inputs. No intrinsic physical clock follows from the algebra.

In the baseline model each site at distance r has leading amplitude at least 4⁻ʳ. On Xʳ the geodesic is unique, so this bound is sharp. Thus 2⁻²⁴ is exactly the highest threshold that preserves every arrival in the radius-12 ball. For the weakened Y control, the analogous bound is 16⁻ʳ, attained at Yʳ. No fixed nonzero threshold preserves arbitrarily distant ideal wavefronts on this group with this source.

## Exact numerical results

The finite sample comprises **8,871** sites. Columns compare observed arrival with the **original** baseline distance and sum to the sample size. Every row uses the same observation window.

| Dynamics | Threshold | Earlier | Equal | Later | Censored |
|---|---:|---:|---:|---:|---:|
| Baseline | 0 | 0 | 8,871 | 0 | 0 |
| Baseline | 2⁻²⁴ | 0 | 8,871 | 0 | 0 |
| Baseline | 2⁻¹⁶ | 0 | 2,567 | 6,304 | 0 |
| Baseline | 2⁻¹² | 0 | 731 | 8,132 | 8 |
| Baseline | 2⁻⁸ | 0 | 135 | 5,880 | 2,856 |
| Weaken Y | 0 | 0 | 8,871 | 0 | 0 |
| Weaken Y | 2⁻²⁴ | 0 | 2,551 | 6,036 | 284 |
| Add weak Z | 0 | 1,074 | 7,797 | 0 | 0 |
| Add weak Z | 2⁻⁸ | 2 | 167 | 5,862 | 2,840 |

At η = 2⁻⁸ the baseline detector reports Tη(X⁴) = 4 and Tη(X⁸) = 17. By left invariance the transit time from X⁴ to X⁸ for a freshly emitted unit pulse is also 4. Hence 17 > 4+4. Active relays that reamplify and relaunch pulses change the instrument. They would operationally define a different cost.

Adding an arbitrarily small positive one-tick central channel makes T₀(Z) = 1 instead of 4. At fixed positive threshold the new leading pulse can disappear. For example the weak Z model gives T₀(Z²) = 2 but Tη(Z²) = 6 at η = 2⁻⁸. The original baseline ideal arrival there is also 6. A single agreement can hide a shortcut.

## Inverse test with independent probes

Treat the baseline impulse response's measured T₀ as data. Consider 63 deterministic delay networks. X and Y delays independently take 1, 2, 3 ticks in either direction. The additional channel is absent, moves by Z or Z⁻¹ in 1 to 5 ticks, or moves by Z⁷ or Z⁻⁷ in 6 ticks. Each node immediately forwards a pulse, with no cancellations. First arrivals minimize total delay because each path realizes its sum of edge delays and no pulse can arrive without some path. This separate model family is compared only on timing. A reduced wave amplitude coefficient is not interpreted as a longer edge delay.

Use only X, X⁻¹, X², X⁻² and the four corresponding Y probes for calibration. All seven central-channel choices with X,Y delays equal to one survive. Freeze those choices, then compare on the remaining 8,862 non-source sites. These are deterministic, spatially related holdouts. No claim of statistical independence or prospective registration is made.

| Optional channel | Errors on holdout | Predicted T(Z) | Predicted T(Z⁷) |
|---|---:|---:|---:|
| None | 0 | 4 | 12 |
| Z at 1 | 1,074 | 1 | 7 |
| Z at 2 | 6 | 2 | 12 |
| Z at 3 | 2 | 3 | 12 |
| Z at 4 | 0 | 4 | 12 |
| Z at 5 | 0 | 4 | 12 |
| Z⁷ at 6 | 44 | 4 | 6 |

**Identifiability boundary.** A Z channel costing ≥4 can always be replaced by the commutator path with no larger cost. Thus the three perfect fits agree on *every pair*, even with unlimited exact first-arrival data. Their same-cost path multiplicities or late echoes may differ. Conversely, the Z⁷ channel fits every site within radius 5 because a path using it already costs 6. Local agreement cannot certify a global distance. For any finite radius r one can select a central element farther than r+1 and introduce a shortcut at cost r+1. Even models inducing distinct global distances then agree on all source-to-site tests up to r.

## Reproduction and interpretation

Run `python3 distance.py` (Python 3.9+, standard library) to regenerate `distance.json`. The wave program represents 256ᵗ u(t) as arbitrary-precision integers. It uses normal form XˣYʸZʷ, where right multiplication by X changes w to w−y. The independent Dijkstra oracle uses upper triangular matrix coordinates (x,y,z), where z = w+xy and a Y step changes z to z+x. The wave is propagated on the full finite support through tick 18 without spatial boundary conditions. Only storage of arrivals outside the target set after tick 12 is suppressed. Assertions compare the complete ideal time dictionaries through tick 12 for all three dynamics, including the 9,173-site support with the central channel, and check axial amplitudes, the triangle violation and the inverse-test counts.

These experiments establish a conditional method for measuring a word metric and two obstructions to its unique physical identification. They neither measure real space nor infer the choice of generators from group multiplication alone.
