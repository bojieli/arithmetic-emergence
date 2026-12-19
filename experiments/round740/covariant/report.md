# R740 · A boosted nonlinear clock keeps the predicted phase at matched ages

**The large R732 ratio discrepancy disappears for the correctly transformed core in the homogeneous equation.** At amplitude .03 and speed .5337, the two finer-grid ratios are .66282887 and .66282908 against .66282902 expected. Removing only the initial scalar field and its velocity, observing an intensity peak, or comparing unequal ages can each produce a much larger discrepancy.

This is a deliberately imposed boost of a known solution. The result checks the numerical preparation and interpretation of a clock in a Lorentz-invariant continuum model. It does not establish how the medium obtained its common speed.

## Preparation

Use the homogeneous y-independent 25-real-field sector of [R732](../../round732/amplitude/report.md), mass label k=1 or 2 and the same resting launch as [R738](../../round738/residual/report.md). Let u be the displacement from vacuum. Initially

    u' = .03 Re(U) exp(−x'²/(2σ²))
    ∂t' u' = −.55 × .03 Im(U) exp(−x'²/(2σ²)),   σ=5.5/m .

U is the same complex unit-RMS internal mode. The local nonlinear force contains no spacetime derivatives and the homogeneous principal operator is ∂tt−c²∂xx on every field. Consequently the continuum equations admit

    x' = γ(x−vt),   t' = γ(t−vx/c²),
    c=.712768189823743,   v=.5337,   ρ=1/γ=.6628290166127894.

The [solver](make.cpp) evolves the entire resting history out to the necessary tilted slice. At lab t=0 set u(x)=u'(γx,−γvx/c²) and set the physical velocity to γ(∂t' u'−v∂x' u') on that same slice. Space reflection gives the negative half of x'. Reversal z→−z mod 5 is a symmetry of this reduced transverse graph and realizes time reversal for these initial data, supplying negative t'. The interpolation uses tensor products of six-point Lagrange polynomials and their derivatives. The q=0 spatial sample uses the known initial rest velocity directly. The neutral mode is part of the history. Simply contracting a Gaussian and placing a winding on it omits this history.

The rest history uses a reflected half-domain of length 448. The largest requested rest position is about 241.4 and the tilted time about 253.6. A signal at speed c from the outer boundary cannot reach the requested slice in the continuum. The evolution domain is [−160,160), periodic. No taper was used. At its left edge the largest absolute displacement or velocity is below 5.4×10⁻¹¹ in both supplied preparations. The lattice and time stepping do not have exact continuum Lorentz covariance.

## Phase test

The unfiltered projection is Z=2 mean(conj(U) u) in the 25 or expanded 125 labels. The primary readout is along x=vt, which maps to x'=0 and t'=ρt. The phase of this evolving resting packet need not be linear. Write Δφ for the unwrapped increment across the stated interval. Test the ratio of moving to resting angular rates,

    R = ρ Δφ_moving(t₁,t₂) / Δφ_rest(ρt₁,ρt₂).

Spacing of archived frames is 1.024. The reference interpolates the resting complex waveform stored every .032. The moving waveform uses six-point spatial interpolation at each requested lab instant. Both fields evolve independently of one another after initialization.

| Mesh h, dt | Frames | R, species 1 | R, species 2 | Largest absolute error |
|---|---|---:|---:|---:|
| .08, .008 | 16–64 | .662829640 | .662829647 | 6.31×10⁻⁷ |
| .08, .004 | 16–64 | .662828935 | .662829097 | 8.20×10⁻⁸ |
| .04, .004 | 16–64 | .662828866 | .662829084 | 1.51×10⁻⁷ |
| .04, .004 | 0–80 | .662829225 | .662829363 | 3.47×10⁻⁷ |

The result passes the [prespecified](protocol.md) .0005 tolerance. Individual errors need not improve monotonically. The maximum fine-grid phase difference over 81 frames is .000028 radians and the neutral displacement discrepancy is below 4.6×10⁻⁷. Relying solely on .32-spaced taps can introduce a larger interpolation error. See all ratios (`rates.csv`) and tap checks (`score.txt`).

An independent inverse clock check (`inverse.txt`) maps the measured moving phase through the monotone rest phase record to assign an age, without using ρ in the inversion. The fine-grid inferred ages differ from ρt by less than .000080 over dense samples through t=81.92. The corresponding age slopes on frames 16–64 are .66282879 and .66282910. This check still uses the prescribed trajectory and resting-clock record.

## Controls

At h=.08 and dt=.008 on frames 16–64 the controls isolate several changes.

| Preparation and observation | Species 1 | Species 2 |
|---|---:|---:|
| Correct boost, raw core, matched ages | .662830 | .662830 |
| Correct boost, raw core, identical lab intervals | .645230 | .671833 |
| Remove neutral component of tilted displacement and velocity | .660118 | .661702 |
| R732 Gaussian winding measured on x=vt at matched ages | .683628 | .670715 |
| Correct boost, raw centroid at matched ages | .667249 | .664205 |
| Correct boost, filtered local peak at matched ages | .665206 | .663878 |

The naive winding control uses κ=1.6m and the original .55 rotation without applying a boost. Its path is prescribed here to isolate the preparation change. The raw local peak fit fails to remain within its search window on both boosted traces. With the original delayed bandpass filter, the local intensity peaks travel at .532128 and .533093. The instantaneous intensity centroid and peak do not define the rest core's exact worldline. A fixed lab filter itself need not transform covariantly. See detector controls (`follow.csv`) and failures (`follow.txt`).

## Reproduction and transfer

Run `sh replay.sh` here with clang++, NumPy and SciPy. PYTHON overrides the interpreter. Supplied hashes (`manifest.sha256`) include the four R741 inputs. For k=1,2 the files k_rest.bin and k_boost.bin are float64, shape (2,4000,125) in C order, containing displacement then physical velocity on x=−160+.08j. The internal order is (x,y,z) mod 5 with z fastest. They repeat all five y values exactly. The files ref_1.txt and ref_2.txt contain dense age and unfiltered waveform references with headers. Use every 32nd row for the 1.024-frame grid. This transfer uses a homogeneous tilt as test data in a heterogeneous system and is not an exact boost symmetry of that system.
