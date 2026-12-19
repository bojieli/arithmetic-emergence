# Separated multiplication in the presence of the source

The driven shell preserved **581 of 600 correct products** at radius 20. All remaining trials abstained and all 264 omission controls stayed silent. Unlike the undriven R97 comparison, the source breaks transverse translation symmetry. We held the successful R97 secondary threshold 10⁻⁸ fixed as the primary threshold here.

We evolved the R89 shell to tick 26,976 plus each of eight phases. Side lengths 400, 500 and 600 used gains 1, 1.001 and .999 respectively. Two slices of the counter-independent background initialized a 280 × 320 × 270 patch with all five counter values. A signal can travel at most 130 sites in 26 updates. Every measurement lies farther from the patch boundary, so the imposed patch boundary cannot affect any observation. The local counter shift is preserved because the x offset is divisible by five. All monitored force-window checks passed.

B of amplitude .05 was written at w = −5 and A of amplitude .50 two ticks later at w = +5. Both plates covered |x−x₀| ≤ 135 and |y| ≤ 155. The unwritten 500-site receiver at w = 0 used 30-bit per-site readings and two successive matching decisions. At x₀ = 100, the three conditions gave 194, 195 and 192 correct out of 200 each. At the source center x₀ = 0 the extra N400 check gave 195 correct, five abstentions and 88 quiet controls.

At radius 20, 461 correct declarations had a complete eight-frame history. All 461 had local gradient error below 2%. The other 120 declarations occurred too early to evaluate that test. At the final frame all 600 gradients passed, contrary to our prediction of disruption by the alternating plate. This single local check cannot establish a radial law. R102 adds prehistory and tests hidden onset.

Run `python3 run.py` with the local binaries and logs. Each case has 26 frames of 502 little-endian doubles, with the two tensor averages following the 500 receiver readings. For fresh acquisition run `sh launch.sh N` for each side length.
