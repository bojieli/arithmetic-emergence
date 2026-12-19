# Can the detector find the launch label in finite nonlinear histories?

Yes for the sampled matched launches at d≥16. Scanning all five possible alignments with the original fixed threshold admits a false positive in a nonlinear control. Normalizing each candidate by its own early amplitude removes those errors on the same data. That correction was selected after seeing the failure.

## Design

The arithmetic hypothesis is f(x)=ax+b with nonzero a modulo five. A unit x,y loop then changes a five-state label by a fixed nonzero amount. There are 20 such functions among 3,125 possibilities. The detector compares three readings at each time, on one candidate center and on the averages over the label pairs one and two steps away. It uses 257 samples per channel and the frozen R320 integral relation and threshold. Two constant gain coefficients are estimated at times 4,8,12,16. The largest consistency error at 20,24,28,32 must be at most .00171767. The fit abstains for rank-deficient side channels.

The records include a repeated grating on x,y multiples of five, uniform along W, and a separate finite box with the grating multiplied by a radius-40 product cos¹² envelope. The grating has linear and nonlinear launches at amplitudes ±.01. The patch uses only the linearized evolution. Each starts on label zero with two equal slices. We divide out the known four-step vacuum factor. The sampling interval 1/8 corresponds to 5d/8 microscopic ticks. At d≥32 the sampled ticks are all in the same vacuum phase. All grids retain the same physical sample schedule.

## Matched reference

At d=8 the target residuals .00255 to .00281 exceed threshold. At d=16 they fall to .00119–.00145, then decrease further through d=128. All nonconstant negatives fail the consistency test as expected at d=16,32,64,128, for every tested launch. The five constant rules have rank-deficient side channels at the correct center. Those are indeterminate under the stated fit. If gain is known nonzero and the full-rank prediction is required, they contradict the target. Omitting temporal correction gives a false rejection on the positive nonlinear launch at d=16, residual .001786. Scaling the two side channels by .17 and 3.1 does not change any full-rank decision.

The archived grating traces agree exactly with 2,295 shared readings in R302. A patch reconstruction pilot selected the Y carrier frequency instead of the counter frequency. The issue was caught before scoring. The corrected reconstruction reproduces the R304 original-label readings within 5×10⁻¹⁵, also verifying that the label sum is independent of the rule and that the four side values vanish for f=00000. See axis.md.

## Mismatch and false positives

For the target, moving the candidate center by one or two labels increases the residual to roughly .04–.06. If the individual labels and launch marker are visible, the largest initial reading identifies the correct center in these preparations. With the marker unused for alignment, accepting any successful rotation admits the five constant rules on both nonlinear signed launches. A wrong-center detector can see a weak signal even when the launch label barely mixes with it. A small absolute residual is then a poor test of the relation. This failure persists through d=128.

Dividing the residual by the candidate's own maximum absolute center reading over 0<t≤16 and using the same threshold removes all wrong-center acceptances in the recorded trials. All d≥16 target records pass. The weakest fitted candidate has peak .000139 in launch units, so this normalization can amplify noise. It is a retrospective test. The time origin remains known, and the test retains t=0 for quadrature.

We have not established universality for arbitrary envelopes, arbitrary assignments of the five channels, unknown clock phase, or finite-volume nonlinear patches. The measurements require three calibrated-in-time channels and the assumed structure of the grating.

Run sh replay.sh to verify and score the archived arrays. FULL=1 sh replay.sh additionally regenerates the C++ grating and Fourier patch with clang++, NumPy and SciPy. The decoder itself uses the archived integral matrices.
