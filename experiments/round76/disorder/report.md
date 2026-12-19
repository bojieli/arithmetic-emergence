# Sensitivity to local preparation errors

Uniform amplitude offsets strongly affected the near-critical response. Test spatially varying errors independently on N=800 with the tuned step h=.19671567867310397 and κ=.25. Use deterministic pseudo-random signs in the exact reflection octant, identical on both initial slices, respecting counter neutrality. Relative magnitudes 10⁻⁵,10⁻⁴,10⁻³. Include four seeds per level. Use the same errors for ±1 and zero external additive drive. Time window 281–320, each ray and radius from R73 gradient. Compare paired differences, a single positive trial against the ideal zero background, and the no-drive disturbance relative to the ideal signal. The comparison exposes noise that a paired assay can hide. Score inverse-distance shape and inverse-square gradient by RMS fractional error. Each relative-error multiplier applies to a ±1 sign distribution. Reflection symmetry and shared slices are imposed, so this is not a full ensemble of initial states.

## Measurements and limitations

At the smallest error, gradient RMS error in the positive trial ranged from 73.74% to 92.55%. For the same four preparations the paired response gave 0.2593–0.2594%. The no-drive gradients almost exactly account for the excess. Error rose roughly tenfold for each decade of input noise on a single trial. Doubling a box cannot by itself justify assuming an observer can repeat its initial conditions. Four seeds measure sensitivity within this restricted ensemble only.

Run python3 run.py in this folder. The parent verify.py replays the archived analysis in a temporary directory. The separate launch.sh script and test.cu contain the CUDA acquisition procedure.
