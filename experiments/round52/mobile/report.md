# Adding five-site hops restores transverse tag transport

The previous graph could move a carrier along X while leaving almost all of its internal label near the launch site. Here we add a direct, residue-preserving five-site hop along every axis. With the modified rule about 85% of the difference between opposite input signs traveled near the carrier along W, X and the diagonal. A stationary relative-frequency reader decoded every tested sign in all three directions, including a second speed and smaller input.

**The prespecified automatic choice of reader failed on the arithmetic graph.** It selected a fixed phase offset. The two frequencies differ by about 4%, so their relative phase drifts substantially after calibration. That measurable difference also fell short of the separate 5% criterion for a distinct clock. The moving bit can be read by the second reader, but the complete locked test failed.

## The model change

There are five internal residues at every point of a periodic spatial grid. A positive Y step adds the integer x coordinate to the residue and a negative step reverses that change. X and W do not change residue. Because five Y steps add 5x, a multiple of five, all five-site hops preserve the residue. At physical spacing 0.2, these hops have length one. All short bonds have coefficient 0.25 and all long bonds have coefficient one. A real field evolves by centered time differences with step 0.2 under

    u'' = 0.25 Σ(short neighbors − u) + Σ(long neighbors − u) − u + 0.1 u log(max(u²,10⁻¹⁰⁰)).

The long bonds explicitly provide propagation in every direction. Their neutral long-wave speed combined with the short bonds is √1.01. The comparison removing long bonds keeps the same input and reduces that speed to 0.1. Thus the original 0.35 launch is supercritical in that control. This tests deleting bonds at fixed preparation. The two models are not speed matched.

The internal tag uses a real standing spatial profile G = (1, 0.483224, 0.134810, 0.134810, 0.483224), repeated every five x sites. This is the positive lowest mode of the first-residue-harmonic transverse operator at zero Y wave number. Its eigenvalue is 1.033552. A spatially smooth Gaussian multiplies the tag, as well as an oscillating carrier. The two starting time slices and fitted readout rules are detailed in preregistration.md. The subsequent field is unforced. A ring of five x sites at the tracked energy center, with interpolation along W, supplies the tag projection. The carrier phase is measured at the same center.

## What was measured

Pairs of launches differ by the sign of the internal amplitude ±0.004. Subtract the two fields and their centered velocities and then remove the residue mean of both differences. Sum their squares inside a physical radius-five ball around the midpoint of the energy centers and divide by their whole-box sum. This diagnostic uses both launches. A decoder operates separately on one launch, using its carrier phase and a tag signal extracted from three successive frames.

The data below use times 61–119. Each normalized rate is the slope of the corresponding unwrapped phase divided by its resting slope over the same interval. The reference rate averages √(1−speed²/1.01) along the measured trajectory. The table uses the positive sign for rates. The signed margin is the smallest correct projection across both signs using the relative-frequency reader.

| Direction | Speed | Median paired share | Benchmark | Carrier | Tag | Minimum margin |
|---|---:|---:|---:|---:|---:|---:|
| W | .33153 | .84889 | .944010 | .942978 | .943357 | .973 |
| X | .33153 | .85237 | .944010 | .942979 | .944333 | .962 |
| Diagonal | .33809 | .85458 | .941707 | .940991 | .941363 | .951 |

On the primary grid an independent stationary +0.01 calibration estimated the relation between filtered tag angle and carrier angle as approximately 1.04049 C + 0.12809. A second calibration assumed equal slopes and a constant phase difference. The automatic selector chose the latter because the average unit phasor of the phase difference had magnitude 0.855 over the short stationary interval, above the threshold 0.5. This illustrates the limitation of measuring a slowly growing phase drift with a short coherence test. Both candidate readers were specified before observing these data.

At launch 0.45 with ±0.002 signs the relative-frequency reader again recovered both signs in all three directions, with minimum margin 0.922. Enlarging the box and extending the measurement to times 121–179 also preserved sign recovery with margin at least 0.882. The stationary record supplied all fits. The repeated samples are observations of the same input bit per trajectory.

## Controls and numerical sensitivity

Removing the long bonds left measured speeds below 0.0036 in all three directions. The paired contrast stayed near the center because the carrier hardly traveled. In two connected flat controls, one retaining the same spatial texture and one using a spatially constant texture, all three directions passed the mobile-bit test with the fixed-offset reader. These comparisons show that a readable label alone does not demonstrate a special role for multiplication.

Increasing the physical periods from (60,24,60) to (80,32,80) changed the matched-window median share by at most 0.00073, speed by 0.000007, carrier rate by 0.000004 and tag rate by 0.000049. Halving the time step at the original spatial resolution changed the same quantities by as much as 0.00567, 0.00191, 0.000231 and 0.00196. The time-step sensitivity is comparable with some of the apparent deviations from relativistic rates. Agreement here does not establish Lorentz symmetry or clock universality. Direct tests of spreading, larger periods and smaller spatial steps are recorded in ../../round53/localized.

## Reproduction

The prospective settings and hash are in preregistration.md and preregistration.sha256. All pass/fail results and both detector margins are listed in outcomes.md. Detailed fits are in results.json. The file checks.json reports matched numerical changes and the cell eigenvector residual. Input rows use the same fields as ../../round50/failure/report.md with physical position units. Graph indices 0–3 are arithmetic, short-only, flat with matched launch and flat with ordinary launch. Direction indices 0–2 are W, X and diagonal.

    shasum -a 256 -c preregistration.sha256
    python3 run.py
    python3 verify.py

For fresh GPU histories first run python3 launch.py with each argument primary, heldout, half and large in turn. The launcher uses CUDA 13.1 and double precision on authorized cloudml GPU 0.
