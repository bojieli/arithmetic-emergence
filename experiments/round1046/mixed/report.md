# A sign reversal from internal motion and a residual site effect

R36, 480–680, rates in ppm after adjusting for the measured laboratory velocity ratio. Scores (`latest.log`), [protocol](protocol.md).

| M setting | Odd speed | Odd overlap | Odd projection | Even overlap | Even projection |
|---|---:|---:|---:|---:|---:|
| Coarse A | .007993 | +6.496 | −.377 | +3.434 | −1.866 |
| Coarse B | .007814 | −19.215 | +8.986 | +2.655 | +3.372 |
| Fine B | .007877 | +17.102 | +2.137 | −2.312 | +3.120 |

Both directional stability checks fail. The coarse B volume detector gives −19.182 and +9.019. The [R1015 free scalar](../../round1015/free/report.md) fixed-site odd rate changes from −1.223 to +.469 ppm on refinement. That change has the opposite sign to the projected residual shift. The measured speed increases by .0000632, very close to the free impulse increase .0000625. The single comparison does not distinguish arithmetic spacing and time step.

The coarse B difference of −28.201 between overlap and projection reverses to +14.965 at fine B. Removing the same backwards rotating band (`rotation.log`) as R1045 reduces those gaps to −.194 and +.149 ppm, with projection held fixed. This accounts for most of the readout dependence, while the projection itself changes by −6.849 ppm. The filter uses both earlier and later samples.
