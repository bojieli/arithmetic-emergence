# R579 · Inferring a distance from three possible source configurations

## Question and preparation

Can the separation be selected without giving the observer a geometry label? The same two known source profiles are placed symmetrically at ±D, and the receiver is at the origin. D is one of 260, 280 and 290. The complex exterior multipliers L,R are unknown. The observer knows the common counter translation j0, orientation, simulation time origin, sampling clock, scalar intervention family, and spherical measurement convention. Data are real unnormalized Legendre dipole and quadrupole of one labeled counter at fixed r20 and r40 over t400…1080. This measurement requires many spatial points at a known radius. Neither raw phases, trajectories, scalar timings nor a labeled control are provided to the estimator.

Each D has its own set of 16 projected CPU templates covering all nine even and six odd quadratic response terms of the R572 method. For each candidate, fit full-record first differences by nonlinear least squares over the four real amplitude coordinates. Compare Euclidean waveform residuals across the candidates and choose the smallest. Predict the R88 matching timing and signed exterior contribution using its five-term even response. Treat the five new cases independently, without using the fact that all three distances must be represented in the draw. The runner-up to best residual ratio measures a relative margin under the three hypotheses, without a likelihood interpretation.

## Linear test of distance dependence

An independent secondary rule was frozen after the primary algorithm and before blind retrieval. After first differencing, the projected waveform lies in an affine space b_D+A_D x. Its 14 columns contain the nonconstant even and odd quadratic terms. Relax the monomial identities, allowing all 14 entries of x to vary separately. For a pair of distances j,k, project b_k−b_j orthogonally to the span of the combined nuisance matrices [A_j,A_k]. Call this vector q. For any amplitude choice at either candidate, the scalar score

    q·(waveform−(b_j+b_k)/2) / ‖q‖

is exactly −‖q‖/2 or +‖q‖/2 in the surrogate, respectively. Both nuisance contributions vanish by orthogonality. Thus distance is not purely an amplitude degeneracy in these templates. A distance wins if it beats each rival separately. A cyclic result yields no decision. As a bound, input perturbations of norm below ‖q‖/2 cannot reverse the model's pairwise decision. This includes any waveform mismatch and measurement error after first differencing.

| D pair | Separation in RMS first differences | Half-gap |
|---|---:|---:|
| 260,280 | 2.103×10⁻⁶ | 1.051×10⁻⁶ |
| 260,290 | 3.045×10⁻⁶ | 1.522×10⁻⁶ |
| 280,290 | 1.015×10⁻⁶ | .508×10⁻⁶ |

The first sixteen samples have a much smaller minimum gap, .0651×10⁻⁶ RMS. A mismatch bound below .508×10⁻⁶ for the full waveform would suffice to certify these discrete model choices. The bound depends on the surrogate and the candidate set. No independent universal bound on the simulation error is known.

The previous revealed D260 and D290 axial runs were used for development. All 15 matched the expected candidate, with runner-up residuals at least 6.67 times the best residual and maximum amplitude error .0114. This says nothing by itself about a completely novel separation. Removing the true model or changing the candidate set is an important negative control.

## Reproduction

Use ../../round408/clocks/.venv/bin/python. The 16 CPU files in this directory are generated at D280, and the corresponding D260 and D290 files are from R572/dev and R572/projection. The emitter histories and shell overlap arrays are temporary. To regenerate D280 in a separate directory with the same relative paths run bash generate.sh then bash receiver.sh. Run develop.py for the retrospective table, estimate.py for the primary blind estimator, and separation.py and linear.py for the independent linear discrimination test. The scripts write to standard output. Check method.sha256, linear.sha256 and forecast.sha256 before replay. The joint command sequence is in freeze.sh. score.py uses the revealed source commitments and data from ../compact. The timing matches the R88 readout in that directory. The scoring agent independently checked the uncompressed blind array and its invariant metadata.

## Blind release

Both the nonlinear estimator and the independent nuisance-canceling linear score selected D=[280,290,290,260,260], matching all hidden assignments. Each case had a single waveform from the same labeled counter. The input file included only the raw arrays, serialized without per-case paths, timestamps or compression. The scoring agent verified its contents against the original raw data. The matched zero controls used only in scoring were +.382822, +.248895 and +.210880 ppm in increasing distance order.

| Case | D | Measured ppm | Forecast ppm | Runner-up / best | Linear decision margin in 10⁻⁶ RMS |
|---|---:|---:|---:|---:|---:|
| 0 | 280 | .068795 | .067512 | 8.26 | .587 |
| 1 | 290 | −.092587 | −.091429 | 7.03 | .430 |
| 2 | 290 | .000454 | .001016 | 6.67 | .430 |
| 3 | 260 | .040887 | .050973 | 21.76 | 1.101 |
| 4 | 260 | −.270944 | −.271049 | 19.54 | 1.088 |

The largest oriented amplitude error was .010138. Worst absolute timing error was .010086 ppm, with worst error in the exterior-zero estimate .007109 ppm. All five met the thresholds. Either radius on its own also met all gates. The first 16 samples still recovered all five distances by both classifiers, but every case missed the combined amplitude and timing thresholds on this short record. Distance choice and full parameter recovery are different tasks.

Omitting the true distance in every case left absolute timing errors .0553… .0862 ppm. Even the wrong candidates sometimes had a favorable residual ratio, as high as 3.82. The most favorable fit is not an assurance that the physical source was represented. This is a discrete selection result conditional on the stated model family. See R583/continuous for a separate unsnapped ranging test.
