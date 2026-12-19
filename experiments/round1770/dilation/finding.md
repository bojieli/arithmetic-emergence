# Slower pulses leave less differential motion in the first clock size

Four coarse directions at scale 1.25 (4401, 4406, 4407, 4408) passed the physical and readability checks. These are the first available runs. Both pulse signs are included. This comparison uses each rhythm's undisturbed phase history and no fitted response.

| Late measurement | Width 576 | Width 2304 |
|---|---:|---:|
| Largest core differential rate, ppm | 353.855 | 42.296 |
| Largest sensor differential rate, ppm | 239.517 | 25.311 |
| Largest core sign-odd differential rate, ppm | 338.558 | 39.800 |
| Largest sensor sign-odd differential rate, ppm | 229.261 | 23.743 |

Late rates (`../../round1773/residual/snapshot.txt`) are maxima over intervals of exactly 600 units between 15000 and 19176. Sign-odd means half the difference between the responses to opposite launches. An earlier test combined two separate sizes, whereas this table compares the two rhythms within one size.

## Does the field itself behave like a rescaled clock?

At radius ten, the amplitude calculation (`snapshot.txt`) compares each reconstructed signal to the measurement over the pulse window. The error is normalized by the measured change from the unforced amplitude. The ranges below are over eight signed histories, taking the worse of two rhythms in each.

| Pulse width | Shift time alone | Also rescale radius and amplitude |
|---|---:|---:|
| 576 | 68.9–69.5% | 78.4–80.3% |
| 2304 | 21.2–23.0% | 14.7–15.2% |

The slower pulse produces better agreement with the rescaling prediction. The fast pulse shows why it cannot be an exact rule. The [radial equation](../../round1771/covariance/protocol.md) identifies the interaction factor required for a general change of radial characteristics. The proposed intervention changes this factor externally, so it tests the source of the discrepancy.

Section 7 asks what would make clocks agree. The findings support testing a slow limit. They leave the effects of pulse spectrum, spatial grid and the choice of clock material unresolved. The second size, additional widths and modified-equation control are independent checks.
