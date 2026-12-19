# R764. Comparing two clocks after removing the initial scalar

**The outgoing front accounts for most of the displacement in the short tests.** A delayed static inverse-square force alone predicts about one fifth of the actual inward displacement at D=200, and about one eighth at D=240. Retaining the time derivative of the emitted field also gives close agreement with the archived weak–weak control. This is a calculation for a finite launch, with no inference of a lasting static field.

[Prospective protocol](protocol.md) · Initialization (`verification.log`) · W–W comparison (`controls.log`) · D200 pilot (`pilot.log`) · D240 pilot (`pilot240.log`)

## Relation between emission and recoil

The reference scalar deviation is negative. Write its positive magnitude as H(t,r)=A(t−r/c)/r. Assuming the weak point response to this field, inward acceleration is −c²∂rH. Differentiation gives

    a_in = c² H/r + c ∂t H.

At fixed initial separation D and T=440, with H initially zero and the receiver released from rest, this predicts

    x_in(T) = (c²/D) ∫₀ᵀ (T−t) H(t) dt + c ∫₀ᵀ H(t) dt.

The first contribution persists on a plateau. The second is accumulated displacement from the initial passage of the front, which can leave a nonzero velocity even if the source then becomes steady. In particular a sharp front with H=cQ/D after D/c produces the two terms in the frozen predictions. A static field present before release would give a different initial-velocity condition in the integration by parts. Using that model for these launches would miss the main recoil mechanism.

This leading estimate takes a prescribed outgoing spherical shape at a stationary receiver. It ignores finite size, backreaction, self-field changes, motion, material effects and nonlinear propagation. We test the assumed shape separately by integrating the actual mean-field gradient at the empty probe with no decomposition. In [transfer.py](transfer.py), finite differences use samples at ±2, ±4 along the axis, time integrals use cumulative trapezoids, and a fitted slope of minus the integrated scalar predicts the phase shift. The frozen scorer instead evaluates the acceleration convolution by a single trapezoidal integration weighted by time to the endpoint. The small integration-rule difference is a diagnostic check.

## Existing controls

[R759](../../round759/zero/protocol.md) and [R762](../../round762/emission/protocol.md) use W on the left, either with or without a W receiver on the right. With h=.04, the paired right displacement after subtracting isolated drift is .48044 for D200 and .23912 for D240. The corresponding emission records predict .46704 and .22812 including the front, compared to .10493 and .03150 with the static term alone. The displacement excess relative to the emission calculation is 2.9% and 4.8%. The scalar predicts late phase shifts −.00316613 and −.00263648 versus −.00317415 and −.00263622 observed. These control estimates use earlier data. R759 and R762 .08 results informed the physical design before freezing. The .04 controls here were evaluated later.

## New coarse CPU smoke

These runs use the homogeneous reference medium, dt=.25, radial spacing 3. D200 uses axial spacing 4, D240 spacing 2. They check implementation and scales only. Do not estimate a speed from the difference of these two runs, since the grids differ. The first coarse outputs were scored after freezing and the second calculation was added to resolve the gradient control. For D200 the coarse step fails to resolve a 2-unit gradient detector, resulting in 0/0 for its diagnostic ratio. Ignore that diagnostic for this pilot. Every production spacing resolves it.

The [R494 profiles](../../round494/moving) give Q_M/Q_W=1.62827, so W should see the larger signal from M. Neither initial state has a monopole tail after preparation. Across both separations the maximum initial displacement or velocity mean is below 1e−16. The axes of the superposed pair agree bitwise with the sum of the two singles and the W half agrees bitwise with R759. The same support taper and zero velocity of translation are used throughout. The probe records the same field with the receiver removed, never an externally applied field.

| D | Quantity | M receiver, W source | W receiver, M source | W/M |
|---|---|---:|---:|---:|
| 200 | Empty-field late H | .0031693 | .0051694 | 1.6311 |
| 200 | Pair minus isolated H | .0028222 | .0050470 | 1.7883 |
| 200 | Inward displacement | .47445 | .75854 | 1.5988 |
| 200 | Fitted shift magnitude | .0031294 | .0052062 | 1.6637 |
| 240 | Empty-field late H | .0026389 | .0043096 | 1.6331 |
| 240 | Pair minus isolated H | .0024621 | .0042328 | 1.7192 |
| 240 | Inward displacement | .23915 | .38208 | 1.5977 |
| 240 | Fitted shift magnitude | .0026307 | .0043224 | 1.6431 |

At D240, the point step estimate gives .22392 and .36460. The measured empty field gives .22529 and .36691. Direct gradient integration agrees with the latter to 2e−6. Relative to the measured displacement, RMS error over t≥D/c drops from 47% and 50% for the static term alone to 4.2% and 5.4% with the front. The late fitted shifts differ from the empty-field prediction by +8.7 and −12.6 ppm. See time dependence at D200 (`transfer200.log`) and D240 (`transfer240.log`). The paired center's scalar includes changes to the receiver itself. Its ratio is less accurate than the passive measurement, illustrating why two controls are needed.

## Reproduction

Compile `clang++ -x c++ -std=c++17 -O3 -mcpu=native -DCPU move.cu -o move`. Set `export PYTHON=../../round408/clocks/.venv/bin/python3` and run `bash run.sh uniform mw240 2 .25 440 3` for the second pilot. Repeat for m240 and w240. For D200 use spacing 4. Existing tracks are protected against accidental overwrite. Run `$PYTHON verify.py` and `$PYTHON controls.py`. For pilot scores use `$PYTHON -c "from score import *;compare('uniform','2',240,36,3)"`, with analogous arguments for `ledger` from transfer.py omitting aperture 36.

For each production host run once `sh send.sh HOST GPU LAW JOB H ...`, where LAW is tour or uniform, JOB is mw200, mw240, m200, m240, w200 or w240, H=.04. Each pair and both singles are needed. All selected jobs run T2 and T440. The kernel source is unchanged from R759. At h=.04 the tour grid has 190×40809 samples per field and each two-array device run needs about 15.51 GB. Only the two ±48 axial apertures are reduced for storage. The extra columns beyond R759 are internal standard deviation and the signed local gradient. Empty receivers have zero placeholders for position, aperture size, norm and phase. Retrieve with `sh fetch.sh HOST ...` and run score.py and transfer.py. The primary test concerns tour .04, aperture 36. The frozen hashes (`frozen.sha256`) include the kernel, prospective scorer, drivers and protocol.
