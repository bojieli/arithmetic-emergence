# Direct sampling confirms the center effect but leaves a second-half violation

These are R947 uniform returns at .008. The original tracked vectors reproduce exactly. The time error is RMS from the onset through 960 divided by the peak absolute predicted age shift on the R1058 path. The same .046 coefficient is applied before and after changing the sampling position. No velocity term is added to the new clock.

| Clock | Original center corrected | Past-only center raw | Past-only center corrected | Offline center corrected | Error predicting projection change from wobble |
|---|---:|---:|---:|---:|---:|
| W | 1.101% | 1.937% | .172% | .179% | .113% |
| M | 1.214% | .982% | .283% | .275% | .072% |
| P | 1.212% | 1.327% | .200% | .197% | .073% |

The final column measures the discrepancy between the actual projection change and the R1072 prediction using a velocity times a spatial displacement. The offset sample independently estimates the phase gradient. Its correlation with negative velocity is .992, .996, .995. The past-only estimator takes the endpoint of a 33-frame fit to centroid and phase history, precomputed on the original records. These measurements require access to spatial information and an isolated reference.

The R1067 second-half test remains decisive for M. The mean excess increases from +58.22 to +65.98 microtime. Combining the two second-half endpoints 864 and 903 with weight .7413 on the latter cancels the amplitude coefficient and leaves +64.63 microtime excess for paths with both waves clear. A small whole-curve RMS can therefore coexist with failure of a necessary local inequality.

[Protocol](protocol.md), direct scores (`latest.log`), midpoint (`midpoint.log`), original curves (`../../round1070/path/initial.log`). Only R947 complete at this analysis. The first launch had a race between W pilot records. The fourth worker was restarted without the duplicate pilot. The original worker and run scripts were saved with original- prefixes and the fixes hashed in fix.sha256.
