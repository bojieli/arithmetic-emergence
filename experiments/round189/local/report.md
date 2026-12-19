# Can one transverse position recover two modular products?

**Yes, with enough time samples and a calibrated axial phase.** In the unchanged R186 preparation, the neutral axial harmonic at x=y=0 gave both products for all 625 input quadruples using a 250-sample linear filter through t=49.925. The 500 distinct single-omission cases and 25 noninteracting controls stayed silent. Applying the same weights to fresh reversed-twist trajectories gave both negated products in every case and kept all controls silent.

This success came in a follow-up. At the original horizon t=19.925 the primary one-position filter produced 34 correct ordered pairs, 28 wrong and 563 blanks. Both the original experiment and the follow-up used the same .09 decision radius. The spatially averaged R186 detector still succeeds at t=19.925 from one sample. Reducing spatial access costs time and calibration.

## What was measured

Each sender controls only one of a,b,c,d modulo five. The inputs a and c locate point writes at y=0 and the inputs b and 3d locate row writes. The two pairs use counter harmonics 1 and 2. Both point writes are uniform in w while the row writes have one w cycle. The second pair has a fixed relative phase .181 radians. All displacement and momentum gains are copied from R186/snapshot without refitting. A fresh pseudorandom common phase is used within each pair.

At one transverse position, one sample is the first axial Fourier coefficient of the counter mean. It involves all five axial residues and all five counter states, 25 real values per sample. The detector never receives the input labels. One real temporal filter is common to both pairs and all inputs. After dividing by $\gamma h^2$, the target is
$$
e^{2\pi i(ab)/5}+e^{.181i}e^{2\pi i(cd)/5}.
$$
Choose the closest of the 25 possibilities if it is within .09. The magnitude alone can separate the five values of $ab-cd\bmod5$. Shifting the measurement phase by one fifth-turn advanced both labels by one on every reversed-twist trial and left their difference unchanged. Thus an absolute pair still requires the correct phase convention.

The dynamics supply all filter coefficients through a first-order calculation. [The derivation](theory.md) gives the local forcing, the finite-step recurrence, reflection and shear identities, and singular value analysis. The filter uses all possible **analytic** pair responses as constraints. No nonlinear trajectory enters the fit. A rank bound of 26 is attained for the one-position problem. Consequently rank alone does not explain the early failures.

## What controls the outcome

At 100 samples the exact leading-order single-site solution has weight absolute sum $2.48\times10^9$. Its fresh nonlinear test gave ten correct answers and 18 wrong, with the remainder silent. The original penalty reduced amplification by discarding difficult directions but introduced substantial analytic bias. At 200 samples the weight absolute sum fell to 1,457. This gave 599 correct, no wrong answers and 26 blanks. All its omissions were silent. The maximum normalized error was .119966. Halving the launch amplitude from .1 to .05 reduced that error to .029676, close to the expected factor of four, and all decisions passed.

The extension tested 250, 300 and 400 samples at .1. Both 250 and 300 recovered all ordered pairs and all radial differences. The analytically selected smallest-norm extension, 400 samples, missed 27 ordered pairs. The normalized error grew from .059405 at 250 to .114668 at 400. The weight norm alone does not capture accumulated nonlinear effects. The shorter successful window was chosen after this comparison and checked on the reversed-twist set. Twist reversal is a symmetry-related transfer, not an independent realization of the microscopic law. For the positive-twist 250-sample set, additive complex coefficient errors strictly below $2.28\times10^{-8}$ per sample suffice to preserve the ordered classifications, using the measured margins.

Three adjacent x positions already gave all 625 ordered answers and all controls silent at 200 samples. A complete central x row recovered all 625 even at 25 samples through t=4.925, though with much greater amplification than at 100 samples. A 3 by 3 block at 100 samples gave only 160 correct. Which symmetry the aperture averages over matters. The row removes the shifted transverse dependence, leaving six gain constraints. Enlarging an aperture without averaging an entire translation orbit need not help equally.

## Evidence and limits

Four serial batches each comprised 625 active quadruples, the 125 remaining triples for each of four omitted inputs, and 25 zero-coupling cases with a=2,c=3. The primary and extended nominal batches, weaker batch and reversed batch had separate phases and shuffles. They are deterministic tests on a repeated five-residue medium. The maximum physical deviation stayed below .047. The analytic full-aperture calculation reproduced the R186 snapshot target to $1.4\times10^{-16}$. Five direct replay comparisons with its original C++ measurement differed by less than $1.3\times10^{-19}$.

A single transverse position still accesses a whole five-state axial cycle, an internal counter and a scheduled time series. The measurement is external and requires coherent phase, known launch scales and detailed knowledge of the equation. These tests establish local transverse observability for this preparation. They do not construct a physical observer or remove the periodicity of the medium.

Run `sh replay.sh` to derive the filters again and rescore the stored signals. Run `sh replay.sh --fresh` to regenerate all nonlinear trajectories serially as well. The code uses Python’s standard library, C++17 and LAPACK through Accelerate on the test machine. Byte hashes for the singular vectors, coefficients and trajectories are environment-specific. The registered sequence is protocol.md, extend.md, transfer.md. See summary.txt, longsummary.txt and transfer.log for the complete outcome counts.

