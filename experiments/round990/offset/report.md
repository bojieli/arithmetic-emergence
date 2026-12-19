# Moving P to another arithmetic location reverses its directional rate

All three original R36 tests fail at the second location. The speed response falls by 3.15% relative to the prescribed .008 and 2.66% on the volume detector. The even error changes by +8.97 ppm, while the directional component changes by +28.08 ppm. Both exceed the specified 2 ppm location threshold. [Protocol](protocol.md), axial (`latest.log`), volume (`volume.log`).

| Clock P at emitted index | Rest speed | Odd speed | Rate + | Rate − | Even rate minus prediction | Odd rate |
|---|---:|---:|---:|---:|---:|---:|
| 32500 | −.00001184 | .008005 | −53.944 | −34.536 | −12.201 | −9.704 |
| 65000 | −.00092595 | .007748 | −14.868 | −51.625 | −3.227 | +18.379 |

Rates in ppm, primary R36. Volume rest speed −.00091118 corroborates a large motion of the rest centroid. Using absolute laboratory speeds in the relativistic ratio predicts +7.032 ppm of the new directional term. The remaining directional error (`../../round1000/time/offset.log`) is +11.346 ppm for overlap and +9.776 ppm for projected phase. Both tracked readings (`../../round1009/history/offset.log`) remain positive through both half-windows. Fixed-site estimates disagree when the body leaves the detector.

The free plane-only control predicts −1.224 ppm odd compared with −1.434 at the original position. Its change is .211 ppm. The large observed reversal requires an effect involving the object or the detector. The shift also changes the box mean used to prepare the body. R1004 tests this part separately. R985 holds the center bond index fixed while changing spacings. One coarse-grid site now fails even mechanical agreement. No general mechanism of persistent drift has yet been identified.
