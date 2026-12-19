# R352. Repeated depletion of a localized wave

CPU only. Freeze before running the comparison. Use the first N=1 stationary profile and c=1 radial equations from R126/dynamic with no post-launch fitting. Start with unit matter action, equilibrium scalar and zero scalar velocity. At times 0,100,...,700 reduce the matter density by a factor 1−0.25 exp[−(r/6)²] pointwise, keeping matter phase and scalar position and velocity. Compare five arms.

1. No attacks, no support.
2. All attacks, isolated between attacks.
3. All attacks, positive scalar energy supply 0.001 per cycle at delay 16. Kick the scalar velocity along r exp[−(r/6)²] with the positive coefficient solving for that added kinetic energy, including the cross term. No action transfer.
4. All attacks, unshaped spatially uniform real amplification after delay 16, restoring total action to one subject to a cumulative action reservoir of 0.5. The factor uses total action only, never local template matching.
5. Same with a smaller total action budget of 0.12.

Record action, core action within radius 25, squared overlap with the unit reference, L1 density error relative to the original wave, signed event work and scalar flux. Do not renormalize any diagnostic after depletion. Separate the gross matter gradient-energy increment of gain from its signed energy change including the interaction. The scalar-energy and matter-action resources are distinct. Energetic cost of sensing or amplification hardware is outside this reduced system.

Observe through time 1000. Assess a cycle by requiring every sample in its final 20 units (including the pre-attack endpoint) to meet all of core and overlap ≥0.9 and L1 density error ≤0.1. Report the three measures separately and use the same rule for the unsupported final 200. Compare one perturbation and a second cadence of 80 for arms 2 and 4. Predict that action loss eventually precludes restoration without a source of matter, despite any positive scalar work. Test whether mere action replacement restores shape. Avoid inferring autonomous repair from external control.

Use spatial spacing .25, time step .125, radius 900, outgoing scalar, fixed matter endpoint and sample every 4. Repeat the primary five arms at spacing .5 and time step .25. Repeat arms 2 and 4 with half the default time step alone and at larger radius 1500. Track the maximum sampled energy residual including signed event work and exported waves, and action residual. Check loss of faithfulness if the finite support budget runs out. No claim of fully three-dimensional or microscopic stability.
