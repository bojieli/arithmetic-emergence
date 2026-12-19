# R1250 · Linear susceptibility of the equilibrium clock

A linear perturbation of the [R1249 equilibrium](../../round1249/exact/report.md) predicts the late loss of timing accuracy in the reduced feedback equations. The two clocks begin in stationary rotation. A neutral wave excites ringing with a dominant ordinary period around 720 units. On 32-unit intervals that ringing eventually exceeds 500 ppm. Thus pre-existing breathing of the undisturbed clock is unnecessary for this effect.

The clearest comparison is the response that reverses when the pulse sign changes. Through 3072 the h=.25 first variation matches that part of the measured post-pulse 32-unit rates within **3.67 ppm ordinary, 1.91 ppm central and 2.03 ppm in their difference**. Both signs also accumulate an age shift in the same direction. First order misses that shift.

## Model and readout

In [R1247](../../round1247/release/report.md) write the neutral field as ρ and the oscillatory field as the sum of Re(φⱼqⱼ) using unit mean-square complex graph modes. With B=.95 the reduced equations are

    qⱼ,tt = BΔqⱼ − mⱼ²ρ²qⱼ
    ρ_tt = BΔρ − ρ Σ mⱼ²|qⱼ|²/2.

The equilibrium has ρ=ρ₀=1−U and qⱼ=Aⱼ exp(−iωⱼt). Set ρ=ρ₀+b s, qⱼ=exp(−iωⱼt)[Aⱼ+b(xⱼ+i yⱼ)] through first order. With Lⱼ=BΔ−mⱼ²ρ₀²+ωⱼ² the tangent equations are

    s_tt = BΔs − s Σ mⱼ²Aⱼ²/2 − Σ mⱼ²ρ₀Aⱼxⱼ
    xⱼ,tt = Lⱼxⱼ − 2ωⱼ yⱼ,t − 2mⱼ²ρ₀Aⱼs
    yⱼ,tt = Lⱼyⱼ + 2ωⱼ xⱼ,t.

The rotation terms couple the quadratures. The time derivative of each linear charge ∫r² Aⱼ(2ωⱼxⱼ−yⱼ,t)dr vanishes by self-adjointness and LⱼAⱼ=0. These charges start at zero. They constrain changes of the orbit without fixing local phase.

Use the [R1244 cycle](../../round1244/cycle/protocol.md). Let P(t) rise by a quintic smooth step from 112 to 208 and fall by the same shape from 368 to 464. Let I be its primitive vanishing at early times. At launch s=c I(r/c)/(2r), s_t=c P(r/c)/(2r), c=√B, and all four oscillatory perturbations and velocities vanish. The prescribed empty center age is t+b I(t). The two tangent ages differ from this prediction by

    raw       b [−y/(ωA) − I(t)]
    forward   b [−(y + x_t/(m+ω))/(ωA) − I(t)].

The second follows by differentiating (q+i q_t/m)/2. The reference phase for the equilibrium is linear at rate ω. This differentiates the age observable at b=0, then multiplies by ±.02. Directly evolving the first-order Cartesian perturbation and taking its angle at finite b would be unreliable because the accumulated phase shift can exceed a radian.

## Forecast and short comparison

The [protocol](protocol.md) fixed the pulse, output cadence .5, windows and equilibrium. [Forecast](forecast.md) and frozen scores (`g_forecast.csv`) preceded inspection of R1251 outcomes. At h=.125 the largest forward errors over all intervals of predicted duration at least 32 through time 768 are 452.78, 284.19 and 170.04 ppm respectively. At b=+.02 the residual ages at 768 are −.025606 and +.000440. Reversing b reverses these residuals.

For the measured nonlinear records define E± as the calibrated age less t±.02 I(t), the odd response as (E+−E−)/2 and the even response as (E++E−)/2. Validation (`validation.csv`) uses fixed *laboratory* 32-unit intervals for a common grid across signs. The h=.25 forward comparison through 768 is

| Mode | Predicted final | Odd measured | Even measured | Peak rate mismatch to odd |
|---|---:|---:|---:|---:|
| Ordinary | −.025698 | −.025709 | .009711 | .55 ppm |
| Central | .000375 | .000283 | .008419 | 1.21 ppm |

The central terminal error is dominated by the even term. For the unreduced original graph with the same launch, the two odd rate mismatches reach 190.49 and 187.41 ppm. Its undriven profile is not stationary in the full equations. The quantitative prediction belongs to the reduction.

## Late test and ringing

The long forecast (`lateforecast.csv`) was recorded separately before reading the R1253 comparison (`../../round1253/late/scores.csv`). The following peaks are signed and refer to the largest absolute forward 32-unit discrepancy between 480 and 3072. The pair is central minus ordinary. Times are interval starts.

| h=.25 | Predicted ppm | Start | Odd measured ppm | Start | First crossing predicted / observed |
|---|---:|---:|---:|---:|---:|
| Ordinary | +551.14 | 1508 | +550.40 | 1508.5 | 1161.5 / 1162.5 |
| Central | −284.44 | 480 | −283.81 | 480 | none |
| Pair | −574.32 | 1496 | −574.28 | 1496 | 1169.5 / 1169.5 |

The predicted ordinary age residual goes from −.05971 at 1363.5 to +.05561 at 1695. The nonlinear half-difference (`latecheck.csv`) is −.05940 at 1364 and +.05577 at 1696. At 3072 the tangent predicts +.04028 and +.01917. The measured odd terms are +.04054 and +.01937, with even terms +.05880 and +.04763. Linear response therefore cannot predict the absolute age of either sign to the .05 tolerance at this horizon solely from its odd part.

The tangent continuation (`late.csv`) through 4096 gives ordinary interval averages −83.8, +214.7, −304.5 and +336.3 ppm on successive windows 480–768, 768–1088, 1088–1408 and 1408–1728. A line fit over 480–4096 gives +4.7 ppm ordinary and +2.0 ppm central. The endpoint secant gives −8.6 and +2.4 ppm. The finite record supports ringing without resolving an asymptotic frequency shift. Windowed Fourier maxima near periods 720 and 669 are approximate record diagnostics. They do not establish two separate normal modes. The measured even components have larger fitted slopes through 3072, +21.61 and +17.44 ppm from time 480. Their persistence and amplitude scaling require a separate test.

## Numerical issues and repair

The [solver](gyro.cpp) stores r times each perturbation, uses the centered second difference with regular origin, and puts the outer radius beyond cT+100. It composes three symmetric drift-kick-drift steps with fourth-order Yoshida coefficients. During drift the complex velocity rotates exactly at 2ω and its integral advances displacement. During kicks only the position-dependent forces act.

Two discarded numerical variants are retained. With the continuum potential on the discrete grid, the sampled orbit fails the discrete equilibrium relation. A canonical split (`t_forecast.csv`) then gives an artificial normalized linear charge change .00350 at h=.5 and ±.02. Replacing m²ρ₀² by ω²+B Δₕ(rA)/(rA) wherever rA>10⁻¹² keeps the orbit in the discrete kernel, but time splitting alone (`s_forecast.csv`) still produces .000288 charge drift. The rotation-integral drift used in the forecast leaves the charge unchanged in each substep apart from the truncated tail and roundoff. The measured fractional charge error through 4096 at h=.25 is below 2×10⁻¹³. Halving dt alone at h=.5 changes the 768 ordinary peak by less than .001 ppm. From h=.25 to .125 the ordinary peak changes by .31 ppm.

A small charge error can hide a scattering artifact. The h=.5 frozen correction divides by a tiny central profile at r=273 near the tabulation edge, creating a local squared-potential error of .442. The original h=.5 forecast for the late pair was −567.02 ppm starting 1515.5 versus measured −575.22 starting 1495.5. The maximum pointwise central rate mismatch reached 68.92 ppm. An [exploratory repair](cutoff.py) restores the continuum potential wherever rA≤10⁻⁸. The h=.5 discrepancy then drops to 4.14 ppm central, 5.62 ordinary and 3.58 pair. The repaired pair peak is −574.42 starting 1496. At h=.25 the original potential deviation was already below 2.7×10⁻⁶. The repair (`cutcheck.csv`) changes the worst central mismatch by less than .001 ppm. All original forecast tables remain available.

## A testable suppression experiment

By linear superposition take two otherwise identical cycles each at amplitude .01, delayed by 360 units between starts. Total pulse area stays fixed. The predicted late response (`cancel.csv`) for h=.25 over 1200–3072 is

| Delay | Ordinary RMS age | Peak ordinary ppm | Central ppm | Pair ppm |
|---:|---:|---:|---:|---:|
| 0 | .03629 | 551.14 | 277.03 | 574.32 |
| 360 | .00287 | 74.70 | 97.27 | 167.35 |
| 720 | .03650 | 493.06 | 196.49 | 405.97 |

The peaks use 32-unit laboratory durations. The delay is motivated by the observed ringing and tests the odd component. No conclusion about cancellation of the even component follows. The tail control (`cutcancel.csv`) changes the 360-delay peaks by less than .004 ppm.

Run `sh replay.sh` here to rescore the archived trajectories with the repository Python environment and R1251/R1253 files. Use `sh replay.sh full` to also build and rerun all local tangents. Initial hashes (`freeze.sha256`), short (`forecast.sha256`), late (`late.sha256`) and suppression hashes (`cancel.sha256`) record the separate stages.
