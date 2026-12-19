# When do wave speeds predict a detector response?

**Free speeds predicted the differential response of an oblique detector. A second detector at its center rejected the improved propagation rule on its own.** The second measurement can distinguish stresses with identical free propagation and divergence.

## Prediction made before the oblique sweeps

The model's neutral wave equation has cubic symmetry. At fourth order the only reflection-even permutation-invariant polynomials are linear combinations of |p|⁴ and Σpᵢ⁴. For unit direction v write the squared phase speed at wave number s as

    ω²/s² = 1 + [A + B(v) s²]/n² + O(n⁻⁴)
    B(v) = b₀ + b₁ Σvᵢ⁴.

For each rule, we calculated free phase speeds at wave numbers .5 and 1.25 along an axis and a face diagonal, at n=8 and 16. We removed A by differencing, extrapolated B with (4B₁₆−B₈)/3, then used the two directional values to predict B in new directions. These are numerical free-symbol evaluations, not noisy estimates from a laboratory. Adversarial errors of 10⁻⁶ per speed allow errors in B up to .00111 and .00152 for the two new directions. The small residuals of improved models cannot be inferred reliably at that precision.

Use a real scalar cone with p=.7, plus-polarized tensor wave k=.35, half angle .28/n, arm 15n/c and duration 19.2 n². Both transverse arms land on grid sites. The detector is defined in the R315 report. Its two orientations have propagation directions (0,3,4)/5 and (2,2,1)/3. With x uniform on [0,1] the leading detuning coefficient is

    D* = pk(.28)² x − B(v)[(p+k)⁴ − (p+k)(p³+k³)].

The predicted complex ratio uses the continuum transverse numerator and spatial response. Multiply p²(.28)² x cos(2φ)/(√2 D*) by the arm difference and by 1−W(19.2D*/[2(p+k)]), then integrate over x and φ. Normalize by the corresponding integral with B=0. W is the continuous transform in R315. The expression is continuous at D*=0. The measured ratio uses the same continuum limit denominator and the full discrete force including the off-shell vertex. Its reference is the free collinear frequency for the tested direction. The forecast and observation have no fitted interaction coefficient.

## Results

The initial rule predicted complex discrepancy magnitudes .070762 and .051788. At n=128 the measured values were .070761 and .051788. Axis-only adjustment predicted .003217 and .004138. Measurements gave .003216 and .004137. Both remaining rules gave less than .000004. The largest absolute complex prediction error across the eight comparisons was .00001351, against the .002 criterion. The coarser quadrature changed the complex ratios by about .00000334, which is comparable with the smallest residuals. These two-point comparisons support a narrow prediction. They cannot rank the two best rules by that tiny difference.

Small denominators matter. The axis-only scheme had detunings of both signs and an absolute minimum of 2.78 × 10⁻⁹ in the fine panel. The mixed and sixth-order minima were about 6.2 × 10⁻⁹. Individual steady-state coefficients at these angles are sensitive. The finite-time filter cancels the pole, and we kept every node. The source consists of prescribed waves, without a back-reacting detector.

## Why the second instrument changes the interpretation

For a rotationally symmetric scalar cone driven by plus polarization, the continuum center sees an angular average of cos(2φ), exactly zero. The difference of the two arms rejects any term independent of azimuth. We observed an unwanted central amplitude .009130 in the mixed law for the first direction and below 10⁻⁹ for the second. A new frame with axis (11,10,2)/15 tested the same issue. We fixed it before applying the correction. It gave .007214. These are amplitudes per unit drive product, not relative errors against zero.

Changing the spatial stress can leave the conservation equation untouched. Write d for the spatial wave covector and X for the operation of taking its cross product. R316 uses a symmetric matrix C formed from spatial differences of the matter modes, subtracting the isotropic identity. With the same smoothing and overlap factor w as the baseline stress, add

    ΔT = −w X C Xᵀ/4

to the spatial components only. Contracting with d gives zero. The energy density, current and free dispersion are unchanged. The mixed law's center response fell to 4.37 × 10⁻⁸ and 3.45 × 10⁻⁸ in the first and new directions. The additional term passed the specified hundredfold improvement test by a wide margin. It depends on extra assumptions about matter stress, and we do not claim uniqueness or microscopic locality in the original scalar variables.

**Audit.** The initial correction code passed a time component to a spatial routine. It produced the erroneous central amplitude .7032. We found this when the second sensor failed. The old helper and outputs remain under audit and are excluded from scoring. The corrected routine passes only three spatial entries. This error was confined to the added correction.

Run sh replay.sh. predict.py regenerates each saved JSON prediction with STENCIL set to base, axis, mixed or sixth. orient.py returns direction, n, measured complex ratio in two columns, discrepancy magnitude, forecast error, center amplitude, rotated-arm amplitude, minimum absolute denominator and count of positive denominators. center.py tests the separate follow-up sensor and uses a 12-by-20 quadrature. Its last two columns also report the minimum and count.
