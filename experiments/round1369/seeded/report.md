# The learned direction has the larger phase effect on both finer grids

Sections 3, 6 and 7. All 24 batches finished. On each grid the largest opposite-phase change in peak fractional drift is larger in the direction learned from the coarse control. The table gives signed differences at 15000, positive real minus negative real and positive imaginary minus negative imaginary.

| h | dt | External probe | Learned real | Learned imaginary | Orthogonal real | Orthogonal imaginary |
|---|---|---|---|---|---|---|
| 1 | .125 | 0 | −.013694 | .000824 | −.007718 | .001263 |
| 1 | .0625 | 0 | −.013658 | .000835 | −.007698 | .001260 |
| .5 | .0625 | 0 | −.012869 | .000839 | −.006707 | .001172 |
| 1 | .125 | .006 | −.012723 | −.000917 | −.004831 | .003822 |
| 1 | .0625 | .006 | −.012688 | −.000912 | −.004800 | .003815 |
| .5 | .0625 | .006 | −.012085 | −.000737 | −.003911 | .003208 |

At low noise all 24 preparations retained at least .5028 for both external probe levels. Observer timing passed in 13 unforced and 16 probed cases. First-site timing passed in 10 and 13. None passed the combined test. The smallest peak drift was .002756 without the external probe and .003091 with it, both above .001. See summary.csv for every gate, duration, probe and noise level.

An initially small component can influence charge drift even at fixed leading launch energy. The contrast does not show a unique growing direction and the same preparation is repeated across meshes. R1450 uses the axial signed histories to predict R1451 at intermediate phases. The key test is whether the odd part of the trajectory follows the first angular harmonic.
