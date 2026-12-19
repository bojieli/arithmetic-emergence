# Can radiation launch a bound clock from rest?

A compact pulse of a real scalar field set a localized complex field in motion. The latter kept oscillating and retained 98.36% of its initial charge near its center. In the primary run its mean coasting speed reached 0.248 times the wave speed. **The clock missed the delay test.** Over 160 units of lab time the tracked path predicted 4.296 units lost and the clock showed 3.827. The resulting error in elapsed age looks small at 0.30%, yet it amounts to 10.9% of the effect being tested.

A second, higher-frequency pulse led to closer agreement on long flights. Timing depends on when the clock is read. This limits what the launch can establish.

## What is assumed

This is a positive control in a separate continuum theory with a Lorentz-symmetric bulk wave operator, an attractive quartic and a stabilizing sextic interaction. It adds binding and a radiation field to the complex clock idea. It does not derive Lorentz symmetry, reproduce the arithmetic lattice, or model electromagnetic light. The previously studied nonrelativistic bound matter equation has also been changed. Spatial dimension, time and wave speed c=1 are inputs. The simulation imposes axial symmetry in three dimensions, excluding non-axisymmetric instabilities.

For complex ψ, real χ and u=|ψ|², integrate

    □ψ + (1 − 2u + .9u² + gχ²)ψ = 0
    □χ + guχ = 0

with □ = ∂ₜ² − ∇². The local interaction g=4 acts on both fields. The target starts as a stationary rotating solution, ψ=f and ∂ₜψ=−.60if. Radial shooting solves fʺ+2fʹ/r=.64f−2f³+.9f⁵ with fʹ(0)=0, joining to an exponential tail. Its rest energy divided by charge is about .694, below the unit linear mass. This precludes complete dispersal into free massive waves at the same energy and charge, assuming a closed system with one sign of net charge. The launch injects additional energy. Survival under this disturbance is a numerical observation.

Set B(s)=cos⁴(πs/2) for |s|<1 and zero otherwise. Initially χ=A B((z+L)/w) B(r/20) cos(k(z+L)), with cylindrical radius r and ∂ₜχ=−∂zχ. The beam is finite in transverse extent and diffracts. Only the exponentially small target tail initially overlaps it. The primary has (A,w,L,k)=(.9,10,22,.8). No transformation of the clock, imposed initial momentum, speed-dependent frequency, or prescribed target trajectory enters the dynamics. The pulse alone carries directed momentum. When g=0 it passes with no measurable target displacement.

## What the observer measures

Every .5 units, iterate a center estimate five times using the signed density −Im(ψ*∂ₜψ) around the previous estimate. Weights are unity inside radius 9, tapered by a half cosine to zero at radius 10. The resulting charge fraction is a signed integral. Negative outgoing density can make this fraction exceed unity. Evaluate the complex phase on axis at the center by cubic interpolation in z and even extrapolation in r. Unwrap the negative phase and invert a separate unilluminated run at the same resolution. No moving calibration. This is an offline measurement with simultaneous spatial data.

For each observed displacement Δz accumulate Δτ=.5√(1−(2Δz)²). The comparison uses relativity solely as the predicted age in this step. Delay ratios divide lab duration minus indicated age by lab duration minus predicted age. We also score the largest absolute age disagreement in an interval divided by that interval’s predicted duration. A pass requires a delay ratio of .95–1.05 and maximum age disagreement below 1%. Intervals after the launch subtract both clock readings at the interval start. This cancels earlier phase offsets.

## Primary run and checks

At spacing 1/8 the initial center speed was zero. The measured center reached z=34.619 at t=160. Mean speed over t=60–160 was .24762, consistent with final core momentum/energy .24715. The charge-weighted radius ranged from 3.89 to 4.47. The clock made 14.91 cycles and its phase advanced at every sample. The peak age disagreement over the whole flight was .773% of predicted duration. The discrepancy changes sign across intervals.

* Through t=60 the prediction was 1.177 units lost and the clock showed .055.
* From t=60 to 160 the prediction was 3.119 and the clock showed 3.771, a ratio of 120.94%. Maximum age disagreement was 1.058%.
* A stationary target broadened by 10% at fixed initial charge showed .156 units of delay despite negligible motion. An excited clock can shift phase independently of displacement.

For ψ=F exp(−iθ), the real part of the field equation gives (∂ₜθ)²−|∇θ|²=1−2F²+.9F⁴+gχ²+□F/F where F is nonzero. The pulse and changes in shape can alter the clock even with a covariant field equation. The data do not assign the discrepancy uniquely to either term.

Grid spacings 1/4, 1/6, 1/8 gave whole-flight ratios .88890, .89039, .89082. Enlarging the coarse domain by 24 units changed .88890 to .88902. Changing path sampling from .5 to 2 reduced the finest predicted delay by .00179. Before t=19 the largest changes in total energy and axial momentum relative to initial energy were .000020 and .000055. Late radiation leaves through a damping layer. Total signed charge retained in the box was 99.32%. A centered leapfrog and radial finite volumes use time steps .1, .0625, .05 respectively on r=0–44 and z=−48 to 98 with 12-unit edge damping. The coarse amplitude pilot used .55, .9 and 1.25. Only .9 met the predetermined coasting speed range. All four pilot outputs including rest were byte-identical to their reruns.

A review found that the original radial shooting integrator updated the derivative one stage too early. We preserved that initialization for reproducibility and reran the finest primary comparison with the simultaneous RK4 update in auditprofile.py. The revised whole-flight ratio .89131 and coast ratio 1.20918 leave the conclusion unchanged. A second, lower-energy resting object with ω=.65 retained over 99.99% of its charge locally. No claim of stability under arbitrary perturbations or boost independence follows.

## Exploratory changes after the failure

With L=w+14, A=.9√(10/w)×.8/k and an expanded box, compare the whole [0,240] and coast [100,240] ratios at spacing 1/6. The amplitude prescription approximately matches the leading carrier energy, with envelope and diffraction corrections.

* w=30, k=.8 gave .797 and 1.005. A near-ideal coasting reading misses the accumulated error during launch.
* w=30, k=1.6 gave .873 and 1.064.
* w=10, k=1.6 gave .945 and 1.036. This drive was selected for longer observation from the coarse trials.

Follow the last case through t=400, enlarging the original box by 32. The mean coasting speed was .22429. At least 99.08% of initial signed charge remained in the core. Predicted and indicated delays were 9.600 and 9.443 over the entire flight, 7.651 and 7.923 during the coast. The whole-flight ratio at endpoints 160, 240, 320, 400 was .851, .945, .956, .984 respectively. Every whole-flight endpoint sampled at .5 from 320 to 400 passed at both spacings 1/4 and 1/6. At 1/6 the largest cumulative age discrepancy at the terminal horizon was .281% of elapsed proper time.

Requiring the same endpoint to pass the coast as well leaves 23/161 readings at 1/4 and 41/161 at 1/6. These are correlated readings on single deterministic paths. A further descriptive check compares least-squares slopes of indicated delay and predicted delay against lab time. For the long flight at 1/6 their ratio is 1.057 across the whole record and 1.066 during the coast. Endpoint agreement can reflect cancellation between early and later rate errors. The test establishes unboosted transport and a partial timing result, with no evidence for a universal clock law under arbitrary launch histories.

## Reproduction

Run `sh replay.sh` here with Python 3 and a C++17 compiler for serial CPU computation. Run `sh replay.sh --score` to verify protocol hashes and rescore existing traces. Results are in results.json, followup.json and diagnostics.json. TSV columns are lab time, tapered center, wrapped phase, central modulus, total charge, tapered charge, weighted radius, global charge center, energy, axial momentum, beam energy including interaction, core energy and core momentum. The last two use a sharp radius 10 around the preceding center. Only the primary protocol predates the pilot. Subsequent choices are recorded in selection.md, gentle.md, extension.md and audit.md.
