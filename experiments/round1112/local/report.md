# R1112 · Local amplitude explains two parts of a moving clock's phase error

**A scalar plus a Gaussian estimate of spatial curvature improves the worst long-interval error for all four speed-.3 preparations.** The trained version improves the original launch most, but worsens both width controls, failing the transfer criterion. A different, fast residual of about 550 ppm RMS originates almost entirely in the **resting** reference. The local amplitude predicts its phase signature. The free Gaussian control permits an independent analytical check.

## Comparison at equal ages

Use [R1103](../../round1103/moving/methods.md) and [R1107](../../round1107/strain/report.md) compact samples at transverse radius ten and z=vt. The measured quantities are the mean r of X, complex fundamental q of X−1, amplitude a=|q| and positive clockwise phase φ. In wave units, m²=(1−cos(2π/5))/4. For nominal proper age s=t√(1−v²) compare

    D(s) = [φ_moving(t) − φ_rest(s)] / m,
    E(s) = D(s) − ∫ [f_moving(t) − f_rest(s)] ds.

Use cubic splines in rest time for phase, amplitude and mean, and trapezoids across integer moving samples at 2000–8000. Score increments of E divided by increments of s. The constant mass normalizes rates. R1106 inverts the full varying rest phase, so its ppm columns differ. R1110 changes the target ages on both paths. Here s and the set of evaluation endpoints stay fixed. The estimator already uses the nominal speed to match ages. This is a model diagnostic, unsuitable as an independent clock or a way around R1106's one-dimensional calibration constraint.

The [protocol](protocol.md) and [score](score.py) preceded the matched-age analysis. R1106/07/10 aggregate outcomes were known. Only the four symmetric .2 histories enter regression. The four .3 records were held out of fitting. The other checks below are retrospective. The wall positions differ at the two speeds.

## Slow response from spatial curvature

The five-field force is X Δ₅(X²)/16 with positive graph Laplacian. At small a the fundamental obeys q_tt−∇²q+m²r²q ≈ 0, and a quasistatic mean obeys ∇²r ≈ 2m²a² near r≈1. In the nominal rest frame, a slowly modulated Gaussian a=a₀ exp(−R²/(2L²)) has −∇²a/a=3/L² at its center. Integrating the Poisson source with vacuum one gives 1−r(0)≈m²a₀²L². Expanding frequency divided by m to leading order yields

    f = r + 1.5 a²/(1−r).

Use the same formula at radius ten. It neglects retardation, spatial phase gradients, departure from a single spherical Gaussian and higher harmonics. It requires positive scalar deficit. Applying it near launch with zero deficit is undefined. The two terms can oppose one another. At .3 isotropic width the mean alone predicts about +141 ppm against +1 ppm measured. The combined estimate gives −8 ppm. On the original launch the mean alone gives −1857 ppm against −1097 ppm measured, and the combined estimate gives −1427 ppm.

The learned candidate fits the coefficients of r and a²/(1−r) by ordinary least squares on differences averaged over 60 nonoverlapping 100-step blocks per training pair. Coefficients are 1.013953 and 2.119966 with no constant. The matrix condition number after column normalization is 6.07. No speed-.3 tuning or individual gains enter. Rows report worst absolute ppm across every eligible pair at least 1000 proper units apart. An extrema search tests whether E−λs ever increases between eligible endpoints, and repeats on −E.

| Speed and launch | R1106 inverse | Raw D | Mean | Gaussian | Trained |
|---|---:|---:|---:|---:|---:|
| .2 original | 1644 | 1590 | 2612 | 652 | 328 |
| .2 amplitude | 626 | 611 | 607 | 208 | 217 |
| .2 isotropic | 508 | 497 | 161 | 169 | 206 |
| .2 axial | 508 | 497 | 160 | 171 | 205 |
| .3 original | 3180 | 3079 | 5420 | 1481 | 688 |
| .3 amplitude | 398 | 383 | 1413 | 260 | 327 |
| .3 isotropic | 186 | 183 | 405 | 60 | 227 |
| .3 axial | 200 | 197 | 401 | 61 | 226 |

Full scores (`scores.txt`). The fixed formula more than halves the largest .3 error, with no individual worst-window increases. Its .3 original result still exceeds 500 ppm. Whole-interval errors change from −1097,+108,+1,−5 to +329,−32,+9,+9 ppm respectively. The two width controls already had smaller whole errors before correction. The learned alternative using r and a gives worst errors 650,274,203,203 and similarly harms both width controls. With r and a² the errors are 1196,354,82,78. Long-interval improvement has no guarantee of predicting instantaneous phase. On .3 original, 100-step RMS changes only from 2197 to 2072 ppm under the fixed formula. On amplitude-adjusted it increases from 479 to 487.

### Sensitivity to the closure

Secondary controls (`extend.log`) include refining the .2 time step or spacing. At the original .2 asymmetric geometry the Gaussian worst errors are 761 ppm baseline, 757 halving dt and 761 at finer space. The analogous amplitude adjustment gives 170 and 167 for baseline and half dt. For an exact Gaussian observed at radius ten write u=100/L². The off-center ratio satisfies

    100m²a²/(1−r) = u exp(−u) / [√π erf(√u)/(2√u)].

Use the small-u branch and replace 1.5a²/(1−r) by (3−u)u/(200m²). A separate harmonic approximation lets q₂ follow q² instantaneously. Writing h=m₂²/m²=2.618, the driven second harmonic is approximately [(1+h/2)/(4−h)]q² near r=1. In the fundamental squared frequency divided by m² this adds [h/2+(2+h)(1+h/2)/(4−h)]a² ≈ 9.025a². Combining both changes under the square root gives .3 errors 728,370,223,217. Its errors on the original launch improve, but on both width controls exceed raw. The truncations omit other terms of comparable order. They cannot select a universal correction.

## Fast oscillation from backward rotation

After seeing a common fast peak near .815 in proper angular frequency across preparations, test a small admixture

    q = a₀ exp(−iθ) [1+β exp(2iθ)].

To first order the fast part of log amplitude is Re[β exp(2iθ)]. The fast part of the rate of −arg q divided by m is approximately −2(θ′/m) times that quantity. Integrating over one proper step Δs adds the factor sinc(θ′Δs), with sinc(x)=sin(x)/x, at the midpoint. This determines sign and gain without fitting. The initial high-pass diagnostic (`beat.log`) retained substantial unrelated components. The band test (`band.log`) uses a fourth-order zero-phase Butterworth bandpass from 1.5m to 2.5m in proper frequency, interpolates filtered log amplitude to interval midpoints, and takes θ′=m. Discard 80 samples at each end. This diagnostic uses future frames.

| .3 launch | Raw adjacent RMS | Gaussian | Gaussian plus fast term | Fast term alone |
|---|---:|---:|---:|---:|
| Original | 2323 | 2204 | 2133 | 2257 |
| Amplitude | 746 | 755 | 512 | 506 |
| Isotropic | 572 | 570 | 129 | 162 |
| Axial | 573 | 569 | 125 | 166 |

Band-limited phase-rate RMS at .3 is 549 ppm. The amplitude prediction misses by 10.74 ppm. Separate stream tests (`carrier.log`) show the source. Rest contributes 552 ppm and every moving test contributes below .004 ppm. The rest RMS is unchanged to .01 ppm by finer spacing at the same walls, but rises from 552 to 659 at half dt. Inserting measured instantaneous frequency for θ′ reduces the isolated rest prediction error to 1.73 ppm, a consistency check using the observed phase. Fast errors largely cancel over long intervals.

### Independent free-wave test

A width-70 resting Gaussian with initial momentum −imq has finite wave number content. Each mode evolves with Ω²=m²+k². The centered time difference assigns frequency H=2 asin(dt Ω/2)/dt. The negative-frequency fraction is [1−m dt/sin(dt H)]/2, approximately k²/(4m²)−m²dt²/16. Thus even free evolution contains backward rotation. With W=70, H₀=H(0), B=1/[m√(1−(dt m/2)²)] and Z±=W²±iBt, Gaussian Fourier integration gives

    L± = (W²/Z±)^(3/2) exp[∓iH₀t − 100/(2Z±)],
    J± = (3/Z±−100/Z±²)/(4m²) − m²dt²/16,
    q ∝ (1−J+)L+ + J−L−.

Analytical replay (`free.log`) over samples 2100–7899 gives 474.32 ppm RMS versus measured 474.00, residual .57 ppm. Ignoring time discretization gives 518.63 with residual 270.26. A moving Gaussian centers its spectrum at nonzero axial wave number. The two signs then propagate in opposite directions, explaining why a detector following the main branch can lose the other one. The free moving control indeed has negligible late signal in this band. This calculation verifies a mechanism in the free case. The size of the interacting backward component still depends on dynamical evolution.

Run `sh replay.sh` in this folder for all tables using the R408 environment and archived local records. The full simulation, calibration, wall placement and symmetry assumptions are those in R1103 and R1107. No new GPU simulations enter.
