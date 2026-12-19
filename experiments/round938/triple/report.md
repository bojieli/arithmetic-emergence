# Opposed three-pulse rate test

All six signed records completed. The fixed-site R936 estimator passes its [primary criterion](protocol.md). The post-pulse differential rate RMS falls from 19.49 to 3.27 ppm after taking half the gap between opposite polarities. Windows cover 740–900 and 900–1072. All centroid checks passed. Fixed and tracked scores agree at the quoted precision.

| Estimator | Individual RMS, ppm | Signed contrasts, ppm | Half-difference of contrasts, ppm |
|---|---:|---:|---:|
| R936 (`latest.log`) |15.41 → 2.62|19.58 → 3.32|19.49 → 3.27|
| R939 (`scale.log`) |15.41 → 3.76|19.58 → 5.40|19.49 → 5.27|
| R941 intrinsic (`../../round941/intrinsic/triple.log`) |15.58 → 3.85|19.81 → 5.57|19.72 → 5.45|

R941 uses a different phase projection and an online accumulator. Its P−W first-window half-difference worsens from −2.89 to +8.70 ppm. Its later P−W value improves from +29.23 to −.98 ppm. The pooled pass does not imply uniform improvement. The [age test](../../round967/age/report.md) checks the information lost in taking these slopes and sign differences.

Run sh round938/triple/replay.sh. The original protocol checksum covers paragraph one exactly. A secondary R939 test was appended later. Replay verifies the first paragraph and the other original hashes, plus the R939, R941 and R967 manifests. The appended paragraph and scale.py wrapper are outside the primary hash.
