# Fine arithmetic spacing at site B

All nine records are complete. The primary 1% spread test fails for the axial and volume detectors at R36. The width of the speed response across profiles is 2.56% of .008 using axial tracking and 1.41% using the volume. The volume speeds all pass the separate 2% threshold. W passes every individual R36 test. Axial (`latest.log`), volume (`volume.log`), [protocol](protocol.md).

| Clock | Axial odd speed | Volume odd speed | Odd overlap ppm | Even overlap error ppm | Lab projected odd residual ppm | Lab projected even residual ppm |
|---|---:|---:|---:|---:|---:|---:|
| W | .008041 | .007990 | .326 | +.302 | +.283 | +.405 |
| M | .007877 | .007921 | 17.048 | −2.312 | +2.137 | +3.120 |
| P | .007836 | .007878 | 6.980 | −1.999 | +7.584 | +5.625 |

The overlap error uses speeds relative to matched rest. The two projected residuals use the ratio of laboratory square-root rates including rest motion. Lab scores (`all_lab.log`). The R1023 forecast (`../../round1023/self/latest.txt`) for projected odd gives +.334, +1.728 and +4.694. It misses the 2 ppm criterion for P. The R1030 stationary correction (`../../round1030/moving/latest.txt`) introduces large W and M errors on these trajectories. The M discrepancy between the two phase conventions warrants particular attention. [P comparison](pilotP.md). Comparison against site A requires R1014.
