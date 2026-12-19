# Numerical error estimate before the half-step records

Transfer only the change in phase of a vacuum Gaussian between the coarse step and target stencil to the measured R1109 interacting phase, separately for rest and motion. The CPU solver combines the measured axial and radial discretizations with the full free frequency branches. It uses no fine-step interacting data.

Prediction for R1116 at .2. Lab +9.29 ppm, entire interval +.61 ppm, worst interval ≥1000 units −12.17 ppm near t=6230–7252. Predict lab and whole within ±2 ppm, worst magnitude within 5 ppm, and report the maximizing sign and location without requiring an exact match. The earlier broader limits remain unchanged. A switch from positive to negative worst error is expected but is sensitive to the detailed nonlinear residual.

The same model with both time and space made continuous gives lab +7.75 ppm, whole interval −.94 ppm and worst −13.93 ppm. These are approximate model estimates, not simulated continuum limits. Pure spatial error at h=1 contributes −.01143 ppm to a free axial packet's time-continuous lab residual at v=.2, and −.15684 ppm at .3. Temporal discretization at dt=.1 contributes about +6.116 ppm and +14.925 ppm respectively. Confirm with a larger transverse box and additional quadrature nodes.

Neither the shared Cartesian carrier nor the free Gaussian represents the nonlinear gravitationally bound solution. A time-step test can falsify transferring the free phase-error model. It cannot validate the spatial approximation by itself.
