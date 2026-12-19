# Rotating the underlying counters changes the two clock readings differently

The six full records now pass the [archive checks](scoring.md). Advancing isolated counter labels one step at fixed stiffness changed the odd laboratory timing residual differently at the two sites. Neither joint criterion in the [protocol](protocol.md) passed.

| R36 axial measurement | Overlap ppm | Projected phase ppm |
|---|---:|---:|
| Rotation effect at A | +1.301 | −.209 |
| Rotation effect at B | −.961 | −1.544 |
| Change at B minus change at A | −2.262 | −1.336 |
| Absolute B threshold | 3.598 | 1.148 |
| Absolute difference threshold | 2 | 2 |

The B overlap change fell substantially from the earlier coarse magnitude 7.196. The phase change fell from 2.296 to 1.544, missing the predicted factor of two. The overlap effect changed sign across sites and missed the 2 ppm transfer target. Each of the six aperture and speed choices gives the same four decisions. R28 and R42 vary the overlap and inferred motion while keeping the projected phase at R36. The unrotated B minus A difference was +4.712/+6.843 ppm. After rotation it was +2.449/+5.507 ppm.

The measured rate uses the laboratory speed ratio including rest drift on 480–680. The residual is sensitive to the counter assignment even though the spatial stiffness map is identical. We cannot separate the launch disturbance from its evolution here. One rotation at two sites does not characterize all counter permutations. Scores and sensitivities (`latest.log`) and [reproduction](scoring.md).
