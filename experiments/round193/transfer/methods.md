# Transferring a stationary calibration

The local CUDA solver is identical to [R165](../../round165/quadrature/methods.md). The source's temporal coefficients, energy normalization and period choices follow the same construction. The phase numbers in schedule.json denote multiples of $\pi/2$. Each source carries harmonic 2, the probe harmonic 1. The two angular fields exchange energy through an ordinary mean. No external driver is present.

## What differs from R165?

Choose source wave numbers $2\pi m/160$ with $m=7,14,18$. In each case initialize either a single positive temporal sign or balanced opposite signs at relative phases $\pi/2$ or $\pi$. With the last setting the current angular source displacement is zero, and its previous slice contains the energy. Repeat the same preparation at source widths 10 and $10^{20}$ along W. On this finite domain the broad envelope rounds to one. The Fourier-grid phase then makes the isolated intensity and spatial difference strengths uniform along W up to roundoff.

Because a translation along W multiplies the isolated angular source by one common complex factor, the angular force transforms by that same factor. The scalar source is unchanged. Both properties hold on both time slices and therefore propagate through the isolated update. This source still varies transversely along X. It is possible to measure a transverse impulse while testing longitudinal reflection symmetry. Matching total energy leaves the uniform source with smaller local amplitude.

The [R133 speed solver](../../round133/packet/free/methods.md) calibrates the probe's axial phase gradient using its finite wave packet. It solves for target velocities on the bare lattice using a spatial transform and exact four-tick transfer. The probe is held fixed at W zero initially. Each moving run uses the calibrated initial phase gradient, cell eigenvector, temporal factor and previous envelope displacement. Initial ordinary fields are zero, so there is no preparation in a pre-existing scalar gradient. We independently estimate probe speed from the slope of the first circular moment of its isolated angular action. We measure changes in the probe by subtracting the isolated trajectory from its counterpart in a joint run.

## Predictions

Use one centered stationary reference at source wave number zero for each interaction and readout. Its initial and final records are checked against R165. The [normalizations](../../round165/quadrature/methods.md) remain unchanged. They include a prediction from the independently propagated intensity of the isolated source and the actual isolated probe, multiplied by either free energy, initial spatial strength, a cycle average of spatial strength, or signed-action magnitude. Both source windows are fixed using the isolated free carrier period. The microscopic forecast instead uses the ordinary wave from the isolated source with the discrete probe force. It uses no calibration. Both forms use isolated histories, so an accurate prediction alone does not imply a scalar formula depending only on velocity.

For each source condition with identical q, width and temporal preparation, let $Y_+,Y_-,Y_0$ denote measurements for positive, negative and zero probe speed respectively. The relative change for a given direction is $Y_{\pm}/Y_0$. The signed contrast is $2(Y_+-Y_-)/(Y_++Y_-)$. These ratios use stationary measurements as explicit diagnostics. They do not set response scales in the moving predictions.

For the W-uniform source consider a single low-band probe carrier. Its impulse and phase per unit action contain the ratio of spatial interaction strength to angular frequency. In the smooth single-mode approximation the one/four strength approaches a velocity-independent mass term, and the full strength is proportional to squared frequency. Using $\Omega(0)/\Omega(v)\simeq\sqrt{1-\beta^2}$ gives the one/four baseline $\sqrt{1-\beta^2}$ and its reciprocal for the full interaction. This ignores finite angular bandwidth, temporal modulation and velocity-dependent transverse spreading under a nonuniform gradient. It is a comparison of responses to a field and cannot establish proper time for a universal clock.

## Replay

For the complete folder alone use python3 portable.py. It verifies the manifests, runs the unchanged scorer in a temporary directory and compares its output with results.json. For the full supplementary checks use Python 3, a C++17 compiler and rsvg-convert.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c scoring.sha256
shasum -a 256 -c data.sha256
python3 prepare.py --verify
python3 run.py
python3 review.py
python3 figure.py
~~~

The outputs are results.json, transfer.svg and transfer.png. Raw rows follow the [R165 layout](../../round165/quadrature/replay.md). Files ref0.txt and ref1.txt are the frozen R165 resting records. Geometry i maps to raw(2i).txt for one/four and raw(2i+1).txt for full coupling. The local protocol and scorer manifests were prepared before R193 acquisition. There is no external time stamp.

A separate full acquisition needs the same authorized cloudml host alias and GPU1, with CUDA and a matching compiler. In a fresh copy with no raw files, use python3 acquire.py. The original acquisition used --bounded to stop new runs near the allocation deadline, which should be omitted in future repeats. The GPU code is bundled in this directory. Existing files are skipped.
