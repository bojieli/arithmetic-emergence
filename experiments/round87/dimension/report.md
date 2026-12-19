# Which dimension can a local observer identify?

**A point disturbance revealed two, three or four extended directions in every primary simulation. The conclusion changed when we hid the spatial profile of the source and detector.** A two-dimensional wave could then reproduce the entire measured three-dimensional return record. A four-dimensional wave could preserve the three-dimensional calculations and clock readings indefinitely under a special preparation. None of these experiments explains why a universe would select three directions.

## One position, one disturbance

Use the [tuned alternating field](../../round72/topband/report.md) on d spatial cycles and five counter values. All spatial periods in the primary tests are 6,000 sites. Each axis has nearest links of weight 0.25 and fifth links of weight one, both multiplied by a positive axis weight. The axis weights sum to three. Thus the alternating field has the same eight-tick orbit and the same total incident link weight in all cases. The Y step adds qx to the counter modulo five. The first experiment excites all counter copies equally. This makes the update independent of q.

We perturb both initial slices at one position and observe only the differential response there. The sensor combines two adjacent samples every four ticks. It knows that cadence and the time of launch. The decoder has no list of neighbors, mode labels, box dimensions or fitted candidates. A weighted sum of the returns emphasizes wavelengths that are long compared with a link. Doubling the length of the observation window reduces this sum approximately by a factor of 2 raised to the number of extended quadratic directions.

Over 1,129 ticks beginning at zero, estimates were 2.0022, 3.0036 and 4.0050–4.0052 across three equal-weight cases and 12 unequal-weight cases. All 15 passed the [specified tolerance](protocol.md) of 0.12. Shrinking the last period of a four-dimensional system to ten gave 3.0039. The observer measures directions accessible on a scale.

The small signals matter. With independent Gaussian errors of standard deviation 10⁻⁸ in normalized block readings, only 60 of 5,000 simulated four-dimensional classifications remained correct. A [second launch protocol](active.md) made the field perform the averaging. We drove the same point twice with two different pulse schedules and read one terminal displacement per run. All 12 new noiseless cases passed. At readout noise 10⁻⁹, four new four-dimensional graphs gave 4,000 correct out of 4,000 trials for unit peak force. Normalizing each entire force history to unit Euclidean norm reduced that to 2,858. These are linearized responses with ideal control over the force. The noise trials share the same graph records.

## Can two dimensions look like three?

The source and receiver can have the same spatial extent. A two-site profile with relative amplitudes 1.005926 and −1 made a two-dimensional system read 3.00003. The same profile gave 2.924–3.018 across all five original two-dimensional systems. A shorter time window exposed this particular imitation. A first difference in one extended direction with a second compact direction gave 3.0037 even though only one axis was long.

There is a stronger obstruction. For **any fixed finite observation horizon**, a signed, finite matched source and receiver can reproduce a target point-return record in a different number of dimensions. This holds in the tuned linearization when the normalized spatial spectra have positive densities on the same interval. The profile may depend on the target and grow with the horizon. The [proof and numerical construction](methods.md) use matching of spectral moments.

We fitted 1,129 spatial moments. Degree 1,128 missed the specified moment tolerance. A [follow-up](wide.md) with degree 1,300 reproduced the target three-dimensional record on a two-dimensional graph to within 5.24 × 10⁻¹⁵ at every recorded tick. The maximum discrepancy from tick 1,129 through tick 2,304 was 2.29 × 10⁻¹⁴. The coupling can extend 6,500 microscopic sites. The fit has access to the target. It demonstrates an ambiguity when the apparatus is unknown.

On an infinite lattice, allowing any square-summable source and receiver gives an exact imitation at **all times** in the linearized channel. A localization constraint changes this conclusion. The [appendix](methods.md) proves that imitating a point in one more dimension for all times is impossible if the sum of the absolute profile amplitudes weighted by one plus the square root of distance is finite.

## What does a marked direction add?

We gave the observer one additional operation H. Subtract a weighted average of first and fifth neighbors along one axis. Observe the response to a shifted profile and its overlap with both the original and shifted sensor. With a common low-frequency average, one can form the ratio

    R = ⟨H²⟩ ⟨1−cos θ⟩² / (⟨H⟩² ⟨(1−cos θ)²⟩).

Here θ is the mode phase over four ticks. The temporal factors are finite differences of the recorded samples. For a sufficiently long-wavelength radial spectral profile in d quadratic directions the ratio tends to 3d/(d+2). It measures an angular moment. The expected values for two, three and four dimensions are 1.5, 1.8 and 2.0.

The [directional test](direction.md) recovered all 27 ordinary cases and the two-dimensional fitted profile, which gave 1.5016. This requires substantial precision. The weakest ordinary differentiated signals were of order 10⁻¹⁴. A separate positive Fourier sum confirmed every ordinary classification. A dipole breaks the radial assumption and caused failures.

## Can access to arithmetic remove the ambiguity?

A counter-specific point launch distinguishes q = 0 from q = 1 or 2. At tick four the eight shortest oriented unit squares in the XY plane fail to return to the starting counter. The normalized local change is −8(h²/4)⁴, about −7.00748 × 10⁻⁸. The direct tangent calculation agreed within 3.3 × 10⁻¹⁷. At counter zero, q = 1 and 2 remain indistinguishable by relabeling the five values.

Even full access to the XY plane need not identify the other directions. We kept X, Y and the counter unchanged. In four dimensions two unmarked axes each carry weight 0.75. In three a single unmarked axis carries weight 1.5. A [matched profile on that axis](hidden.md) reproduces the two-axis moments. Our point and counter-sensitive records agreed within 2.34 × 10⁻¹⁵ through tick 1,128, including a nonzero return to a counter advanced by one. The proof allows arbitrary marked-plane probes sharing the same hidden coupling in the linearization.

## An exact nonlinear example

Split the last coordinate w of an ordinary three-dimensional grid into two, with strengths 0.375 and 0.625. Prepare the four-dimensional field at w,s by copying the lower-dimensional field at w+s modulo their common period. Either extra step advances the sum, so their weighted differences add to the original one. The alternating parity, counter update and every onsite term survive exactly. This gives a different extension from the [localized logarithmic construction](../../round69/extension/report.md). It works for arbitrary onsite laws and requires a whole line of copies.

At period ten, the full nonlinear fields agreed within 7.04 × 10⁻¹³ across 64 ticks. Exciting only one copy instead changed the counter mean at the origin by 5.79 × 10⁻⁵ at tick two. Thus the assumption that the observer can excite a genuine point is testable when independent spatial controls are available.

Run python3 run.py for the archived analysis or sh replay.sh --fresh to rebuild all observations with Python 3 and a C++17 compiler. The [technical appendix](methods.md) gives the assumptions, proofs, controls and limitations.
