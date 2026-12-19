# Measuring a translation from the counter average

R209 resolved two Fourier components at the seam. Here the detector reads a single scalar, the mean of the five displacements at one site. Let i=a+b and j=2b modulo five encode the translation. In the original preparation the mean at the origin gives nine distinct records through tick 16. At x=1 we find fifteen. At zero coupling all mean traces coincide within 10⁻¹³.

## What the first update measures

With zero initial mean and momentum, each directed bond contributes to the scalar source

    γ k weight / 2 × Σ_m A_m² [1 − cos(Δφ_m)].

The average of the square of a difference of two equal-amplitude cosines gives this factor because the two harmonics are orthogonal. Apply the mean filter I−L/C and multiply by .02/r for the displacement. predict.py evaluates these expressions independently of the full evolution. The largest difference from either site and launch was below 7.83×10⁻¹⁸. No training records entered this formula.

Without a phase offset the first mean contains the two cosines of 2πi/5 and 2πj/5. Each cosine has three possible values. Adding π/2 to both input phases at w=9 changes the bond powers across the negative seam. Now even **one** launch distinguishes 25 shifts. The original prediction required a pair of launches for the test and underestimated what a single phase change could do. At equal amplitudes the two phase labels can be exchanged and the full first update gives only 15 distinct means. With amplitudes .10 and .07 the smallest gap in the shifted mean is 1.205×10⁻¹⁰. Using both measurements increases the minimum maximum-norm separation to 1.242×10⁻⁹.

## Calibration limits

Using the analytic first-step response with fixed decoder settings, increasing or decreasing both source amplitudes by 1% leaves just 14 correct single readings. Both measurements together retain all 25. At 3% error the counts are 5 and 23. A separate phase error of ±.1 radian gives 7 or 16 correct single readings and 25 paired ones. These are deterministic perturbations.

An exploratory gain correction uses the angle of the vector formed by the two means. At this tick a common amplitude factor multiplies both readings by its square and cancels exactly. The 25 angles differ by at least .00355 radians. At ±.01 radian phase error this decoder gives 24 correct versus 25 for the two calibrated readings. Unknown relative gains remain a limitation.

The receiver still knows the seam, equation, launch shapes and sampling time. Its ability to discriminate a finite family is conditional on these inputs. Run sh replay.sh with Python 3 and C++17. The initial cleanup command failed to remove a temporary directory containing the extra equal-amplitude source. The replay now cleans up both generated files.
