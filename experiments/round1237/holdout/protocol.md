# R1237 frozen held-out pulse transfer

Use the exact R1234 launch, stationary references, short detector and gates. No search or feedback on shape, tracker, amplitude, or launch. Shapes here are new to the R1234 run and its optimization. The single sine-squared profile is already known in the project. Each profile has fixed support length 64 in y=√.95 t−x−96, peak scalar r=.8 or 1.25, and is zero in contrast outside. Both h=.25 and .125 with dt=h/4.

1. Sine squared sin²(π y/64).
2. Two back-to-back rescaled R1234 quintic hats of equal peak and lengths 32 and 32.
3. As 2, with lengths 40 and 24.
4. As 2, with lengths 24 and 40.

A quintic hat rises by S(u)=10u³−15u⁴+6u⁵ over its first half and falls symmetrically over its second. These three doublets preserve both integrals of contrast and its square, so exact null offsets match the R1234 single quintic prediction. For the sine pulse substitute 3/8 for 181/462 in the quadratic term. The offset is 32(b+kb²)/√.95 and displacement √.95 times offset for b=r−1. The incoming velocity derivative and incident reference correspond to the actual profile. No detector uses a supplied pulse or trajectory.

Apply R1234 gates unchanged to each sign and mesh, over all sampled intervals of analytic duration ≥32 between 0 and 256. For success require analytic and rest-normalized measured errors ≤500 ppm for each and pair, positive phase turns <π, amplitude fraction >.05, steering margin >0, errors <.05 in ages and <.25 in position at 240, both instantaneous and launch nonneutral energy fractions >.80 at radius 24 including matched rest. Keep 200–256 diagnostic, 50% threshold, slower phase detector, lag and fixed as secondary. Prediction before new evolutions is sine timing likely passes, doublet pressure greatest at the shortest lobe for timing. Localization transfer uncertain because moving the negative pulse away from the focus changes overlap.
