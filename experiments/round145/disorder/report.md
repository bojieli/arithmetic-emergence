# Computation versus a fragile clock record

## Initial disturbances

The charge-tracking and finite travel delays come from R143. Each initial displacement of the real periodic simulation cell receives a signed perturbation in physical field units before the first force evaluation. It is applied to the transformed deviation and leaves the input momenta unchanged. A deterministic pseudorandom generator gives the signs. The same seed is used for active and disabled trials, so matching errors are informative. This is a disturbance to the state, distinct from sensor rounding, time jitter or additive noise during propagation.

At a=b=2 and γ=.001 all three trials at amplitude 10⁻¹⁵ passed, including the controls. At 10⁻¹³, all three first confirmed clock readings gave 4, but two had erroneous individual unanimous calls elsewhere. Only one active trial met the full conditions. At 10⁻¹¹ the three first clock labels were 3, 2 and 2. These same labels appeared when γ=0. Removing both inputs shut the reference gates, making that control alone insufficient. The mean-field detector gave the correct label for every active trajectory and stayed silent on every control across the three amplitudes.

## Predicting a recovery

The leading mean response is linear in γ and the clock response is quadratic. Changing the coefficient from .001 to .032 therefore suggests a 1,024-fold change in clock contrast. We used this factor to rescale the contrast threshold before running fresh seeds. The initial disturbance remained 10⁻¹¹. This is a modified interaction coupled with a new decision threshold.

For seed 19937 we tested a=2 with all b. Seeds 65537 and 104729 repeat b=2. Compare the measured relative contrast in each of the three windows at the baseline clean trigger to its value under the original clean law. The 21 ratios ranged from 983.50 to 1,029.45. These measurements follow each trial's own charge trajectory. They do not isolate the coupling alone because the reference histories lack the initial disturbances.

At the original cutoff, none of the seven stronger-coupling launches passed all requirements and every complete disabled-interaction control had a false call. At the rescaled cutoff all seven passed and all ten moving controls were silent. Those ten comprise seven disabled interactions and three empty receivers. The rest calibration is separate. No estimate of general error probability follows from these correlated observations. Further testing must separate interaction and detector effects on a larger held-out set, especially over changes of noise spectrum and duration.

Use sh replay.sh --score for stored observations and sh replay.sh for new trajectories. Labels 0 to 4 are residues and 5 is silence in the logs.
