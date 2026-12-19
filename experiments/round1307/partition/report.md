# Trading energy between the two carriers

Sections 6, 7 and 11. All 96 batches finished. All twelve equal-profile comparisons matched R1301 exactly in the checked quantities. Endpoint energy discrepancies stayed below 1.13 × 10⁻⁷. The prediction at scale 1.125 failed. For the undisturbed launches the following are worst values over the three meshes.

| Amplitude integral ratio | Maximum pair error in ppm | Minimum fraction inside 24 |
|---|---:|---:|
| .5 | 936 | .4923 |
| .75 | 1151 | .4943 |
| 1 | 1424 | .5003 |
| 2 | 2611 | .5174 |

Neither smaller ratio in the full scan (`snapshot.txt`) retained half across grids. Both larger ratios worsened pair error. No trial passed the combined 500 ppm timing, physical and pooled inference criteria across the required windows. A single-window flag in the CSV only describes that window. This was a one-seed screen.

Reducing the product of the two carrier amplitudes can weaken their mixing. It also changes the radial profiles even at fixed leading tail strength. At scale 1.5 the ratio 4 gave a peak differential error of only 320 ppm while one branch reached 621 ppm. For the article's clock question both rates matter. [R1342](../../round1342/binding/protocol.md) instead increases both amplitudes together at fixed width to test initial contraction directly.
