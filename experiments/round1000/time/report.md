# P's directional shift survives time refinement at site A

[Protocol](protocol.md) and results (`latest.log`). R36, 480–680, original word at 32500 and fixed h=.04 dr=2. Halving dt from .02 to .01 changes the odd overlap rate from −9.704 to −9.698 ppm and projected phase from −8.202 to −8.198. Both pass the change criterion and remain above 2 ppm in magnitude. With laboratory motion removed the respective residuals are −10.004 and −8.504 ppm. The volume alternative gives −9.668 and −8.168. Even residuals are −12.223 and +.752 with axial tracking. The even response still depends on the chosen detector.

The second-order extrapolation gives projected odd residual −8.503 ppm. Two samples cannot determine the convergence order. This check excludes a large sensitivity to the tested time step at A. Spatial spacing and site B remain independent questions. All original checksums passed. Run evaluate.py here with the R408 clocks environment.
