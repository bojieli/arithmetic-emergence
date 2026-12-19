# R1058 · Do the same coefficients govern motion and clock gain?

**A unit-coupling point action fails for the raw uniform clocks even if we allow every causal path.** The finite receiver response predicted in R946 and R951 accounts for most of the discrepancy. In the arithmetic medium a change of the incoming field predicts changes in age to about 1%, while absolute ages and inferred forces still disagree. The data support a leading variational approximation with substantial receiver effects. They do not establish universal point clocks.

This is a retrospective comparison of archived trajectories and external fields. The primary test is in protocol.md. Additional tests include the exact inequality, an alternate calibrated detector, and differential arithmetic transfer. W, M, P stand for weak, mixed, pure, with W stored as l. All times below are simulation times. One μtime equals 10⁻⁶ time units, distinct from a rate in ppm.

## A bound independent of the tracker

R880 bounded a one-way pulse. R947 uses a simultaneous two-way plane launch. In speed-one coordinates x=(z−z₀)/c with c=.712768189823743, write

    b(t,x)=ε[F(t−x)−F(t+x)]/2
    F(t)=S((t−240)/120)−2S((t−450)/120)+S((t−660)/120)
    S(s)=y³(10−15y+6y²), y=clip(.5+s,0,1).

F vanishes outside [180,720] and |F|≤1. Consider the exact point-clock law A=∫(1+qb)√(1−|v|²)dt. From the launch center x(0)=0 take any causal path, with arbitrary transverse motion and arbitrary endpoint. Put u=t+x and w=t−x. Both are nondecreasing. Use 1+qb≤exp(qb), √(1−|v|²)≤√(u′w′) and Cauchy–Schwarz to get

    A ≤ √[(∫₀^u(T) exp(−qεF)du)(∫₀^w(T) exp(qεF)dw)]
      ≤ T + ∫₁₈₀⁷²⁰ [cosh(qεF)−1]dt.

The last step uses the arithmetic mean when both endpoints are ≥720. Otherwise |x(T)|>T−720. Concavity then gives A≤(1+|qε|)√[T²−(T−720)²]<T for 880≤T≤960, |q|≤1.5, ε≤.008. No temporal fit, return-to-origin condition or equation of motion enters this bound.

The script bound.py integrates the exact even moments through degree six using rational arithmetic. The second moment is 26340/77. The positive tail is bounded by 1.001×540(qε)⁸/8!. For q=1 the maximum possible gains are 10946.545953 μtime at ε=.008 and 2736.626655 at .004. The R860/R863 isolated-reference inverse of the tracked adjacent Hermitian phase exceeds the bound in every one of 1458 late records (81 correlated times × three apertures × three receivers × two positive amplitudes). The minimum excesses are 128.08 and 32.43 μtime respectively.

| R36 at .008 | Mean observed gain | Excess | Minimum positive q to allow mean | Motion p from R945 |
|---|---:|---:|---:|---:|
| W | 11307.98 | 361.43 | 1.016375 | 1.000090 |
| M | 11123.42 | 176.88 | 1.008047 | 1.002138 |
| P | 11125.85 | 179.30 | 1.008157 | 1.002080 |

The inequality assumes the analytic exterior. A separate plane-only leapfrog replay (wave.cpp, h=.04, dt=.02, double precision) gives peak .0080000152 and maximum grid error 2.740×10⁻⁸ within 88 physical units through T=960. For bilinear interpolation inside 87, even the crude sup error integrated over 960 costs ≤26.31 μtime plus 2.74 from interpolation using |S″|≤10/√3 in each scaled coordinate. Leaving that tube costs at least .1735 time by concavity applied to total axial travel. Errors halve at .004. This is a numerical control for the free plane, without interval certification, radial walls or self-field.

Changing detector does matter. R36 launch projection alone still exceeds the bound by 361.23, 162.13 and 184.47 μtime. Applying the frozen R1027 local calibration trained elsewhere gives mean excesses −406.69, −55.55, −180.27. Thus a causal point interpretation of the uncorrected readings fails independently of tracker choice. The inequality alone cannot exclude other operational clocks.

## Independent coefficient comparison

For both R945 (single step at 300 with width 150) and R947 let x=εX, V=X′, g=F′, Y=(A−t)/ε². The weak action with independent constants is

    Y=q B + k K,   B=−∫gX dt,   K=−½∫V²dt.
    k X″=q g,     p=q/k,       2Y=q B−k X(T)V(T).

The last identity follows by parts on a stationary path starting at the origin. The exact conformal law gives k=1 at this order. The unit solution is X₀=∫F and Y₀=½∫F²−X₀F. The sign reversal of the age between the two waveforms separates q and k.

Estimate p by regression through the origin of measured X on X₀ during R945 coasting, t=480–680. Separately solve the two clock equations from averages of (Y,B,K) on that window and R947 t=880–960 (condition numbers 2.83–3.10). R943 position demodulation uses 65 samples and double-phase harmonics. Velocity uses a 45-sample quartic Savitzky–Golay derivative. Clock coefficients depend on measured paths, so this is an overidentifying consistency test with shared measurement errors. For transfer, use p from R945 and k=1 in the endpoint identity on R947. No R947 clock gain enters this prediction.

| R36 .008 | q | k | q/k−p | Predicted minus observed R947 μtime |
|---|---:|---:|---:|---:|
| Raw W | 1.025090 | .992602 | .032640 | −1195.19 |
| Raw M | 1.007724 | .992563 | .013137 | −346.94 |
| Raw P | 1.006807 | .990777 | .014100 | −341.15 |
| Adjusted W | .999693 | 1.000170 | −.000310 | +7.39 |
| Adjusted M | .999738 | 1.000165 | −.000260 | +.25 |
| Adjusted P | .999615 | 1.000197 | −.000386 | +2.92 |

All raw cases pass |k−1|<.01 but fail both the motion-ratio and cross-age 1% gates. R1027 on raw motion changes q/k−p to −.01240, −.00285, −.00966. W still misses.

Adjusted means subtracting the predicted finite-minus-point difference in *both* X and Y using the R946 and R951 perturbative receivers, with angular degrees 1,3 and the quadratic phase response, radial h=.5 and dt=.0625. Correcting motion alone leaves W gap .01814 and correcting age alone leaves .01223. Across R28,36,42, ε=.004,.008, derivative widths 21,45,65 and finite-solver dt=.0625,.04, adjusted maxima are .000703 for |gap|, .000287 for |k−1| and .000977 for relative cross-age error. On R970 extended coasting t=900–1072 the fitted q,k predict age with errors −9.38,+134.76,+172.73 raw and −.71,+.76,+1.37 adjusted μtime. This reuses the R945 drive. The adjustment explicitly restores the unit point solution when the perturbative model matches the measurements. Its success quantifies bias under that model and cannot independently prove the point law.

## Harder test on the arithmetic medium

Use the R996, R1003 and R1011 incident scalar means at measured positions (cubic interpolation), separately for both launch signs. Keep actual amplitudes. B is integrated free field, K integrates √[(1−v²)/(1−v_rest²)]−1, agreeing with the reference-subtracted quadratic term to leading order. Use R1045 adjacent Hermitian age H and launch projection age J calibrated to the matched R998 rest, denoted H and P in output. Take half sum and half difference as even and odd. The R998 even residuals age−B−K for W,M,P are +698,+1460,+961 μtime for H and +903,+1340,+2051 for J. The M odd residual changes from −6387 to +2211 across readouts.

To estimate force response without assuming ballistic closure, integrate x″=−p bₓ against compact cos⁴ windows of half width 92 centered at 238,446,655. Derivatives move to the test function. Use the odd response and the scalar gradient from local degree-four interpolation on offsets 0,±2,±4 physical units. W gives p=.761–.764, M .877–.910, P .880–.913. The uniform R947 receivers already give .752–.756, .866–.897 and .869–.901. Dividing arithmetic results by the finite uniform calculation gives 1.014–1.021. This scaling is a heuristic prone to pulse-width and receiver-response differences (see edges.txt for support variation and arithmetic.txt for gradient-grid and velocity sensitivity).

Solve instead for q,k from the R998 and R1006 even ages using their difference and one absolute row, condition numbers 14–15. W gives (1.00737,.93684), P (1.00391,.91567), implying p=1.07528 and 1.09637 for H. J implies 1.10263 and 1.23357. A simple bias transfer that subtracts the R947 H residual unchanged from R998 H still leaves +121 and +717 μtime respectively. Absolute timing and weak motion therefore do not close with these readouts and this approximation.

A differential action test cancels much of the bias. At first order between two launches, the variation of the path cancels in the bulk by stationarity. Holding the old trajectory fixed gives

    δA = q ∫ δb(t,x_old) dt − k v_old(T) δx(T).

Average each side over the same late times. The initial displacement difference is zero. For k=1 the largest endpoint correction in this table is .133 μtime. The following q estimates come from the change in age alone after that endpoint correction.

| Change | Sector | Unit prediction μtime | H change | J change | q from H | q from J |
|---|---|---:|---:|---:|---:|---:|
| W 998→1006 | odd | 1127.88 | 1119.46 | 1120.42 | .99254 | .99339 |
| W 998→1006 | even | 2947.35 | 2969.39 | 2962.39 | 1.00748 | 1.00510 |
| P 998→1006 | odd | 1128.19 | 1116.64 | 1125.10 | .98976 | .99726 |
| P 998→1006 | even | 2947.57 | 2959.05 | 2960.30 | 1.00389 | 1.00432 |
| P 1006→1018 | odd | −1127.98 | −1123.32 | −1123.46 | .99587 | .99599 |

The last even change is tiny (−3.65 predicted, −3.59 and −3.55 observed). Couplings with |∫δb|≤100 μtime are suppressed. This intervention barely changes the paths. Even a clock responding directly to the added scalar with the same delayed motion could pass this test. Agreement mainly supports differential scalar susceptibility. It puts little constraint on inertia. The pending M R1056−R998 forecast ignoring endpoint was frozen in predict.txt before local trajectories arrived, +1127.976 odd and +2947.517 even. It closely parallels the existing R1056 protocol.

## Limits and replay

The arithmetic free wave omits self-response, scattering, graph-mode contamination and detector deformation. A stronger test would vary the impulse at fixed free-field age and use independent force and age estimators for the extended receiver. Neither a common causal metric nor equivalence of arbitrary clocks follows here.

Run bash replay.sh here. Outputs score.txt, bound.txt, extra.txt and detector.txt cover uniform runs. Arithmetic checks use arithmetic.txt, edges.txt, delta.txt and transfer.txt. Additional locally available runs are included on replay. The compact code reads archived trajectories and the independent response files directly. No new production runs were launched.
