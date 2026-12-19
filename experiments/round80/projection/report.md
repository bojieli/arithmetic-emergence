# Intervention on the uniform component

A constant shift of all amplitudes cancels from any centered gradient. However, in the next update the nonlinear onsite force acts on the shifted field, so the gradient can subsequently change. We tested this mechanism by subtracting the weighted spatial mean after every update in the [long detuning study](../longdetune/report.md). The recorded gradients use data immediately before each subtraction. Both states of the time-stepping rule are therefore corrected for the next update. This global operation changes the model.

The largest recorded residual mean was below 6 × 10⁻¹⁴. During the final 8,192 post-ramp ticks the worst cycle RMS errors changed as follows.

* At N = 400 the −.1% launch error fell from 4.935% to 2.015% and the +.1% error from 17.142% to 2.018%.
* At N = 600 the corresponding changes were 20.457% to 1.368% and 5.434% to 1.379%.
* At exact tuning the errors stayed at 1.376% and .652%, changing by less than .000002 percentage point in both cases.

The measured reductions of 59% to 93% exceed the 30% criterion. The N = 400 corrected runs still marginally exceed the 2% target in the short-study protocol when all later cycles are examined. Uniform-mode feedback explains much of the late distortion. It cannot account for every deviation from the inverse-square gradient.

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 compare.py` in this folder, preserving the raw sibling longdetune files for the comparison. CUDA repetition uses `sh launch.sh 400` and `sh launch.sh 600` on cloudml GPU 2. The binary layout is the same as in longdetune. Each log additionally includes the removed mean in its last column. The tangent diagnostics carried over by run.py describe the original undriven trajectory before the intervention.

This mechanism has a size limit. Removing the mean leaves every nonzero spatial mode available. The R82 infrared calculation finds very large finite-time gain even for the first nonzero mode at N = 6,000 under the same .1% offsets. The two modest boxes tested here cannot establish robustness to larger domains.
