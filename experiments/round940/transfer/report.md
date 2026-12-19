# Shape correction transfers to tracked clocks

The [R940 test](protocol.md) passes across the two distances, two windows and three source/receiver contrasts. All rates are in ppm. Windows share histories and some receivers share a baseline. The R941 online clock was frozen before its author consulted these outcomes. The R920 partial M-source comparison was already known to the project.

| Readout | Raw RMS | Less return | Less return and shape |
|---|---:|---:|---:|
|R939 tracked|40.451|32.393|6.642|
|R941 tracked|40.456|32.337|6.689|
|R939 fixed|47.470|39.530|462.769|
|R941 fixed|50.788|42.191|438.982|

R939 scores (`matrix.log`) and R941 scores (`../../round941/intrinsic/matrix.log`). With R941 tracked, M−W residual RMS goes from 30.598 to 7.025 and P−W from 35.560 to 5.959. The primary pooled criterion requires a reduction by half and a result below 10 ppm. Individual residuals can exceed 10 ppm.

R941 accumulates increments from each clock's own readings. Calibration, a spatial tracker and a separate return prediction are supplied. The evaluator compares to an isolated clock and uses external windows. This metric subtracts a modeled return directly from differential readings. R928 instead examines a one-way propagation forecast minus the measured rate. Agreement of these distinct diagnostics would require additional assumptions. [R950](../../round950/age/report.md) demonstrates why recovering the late rate also fails to guarantee the right accumulated age.
