# R880 replayed comparison

All intervals include both endpoints. Signs follow the original launch direction of R850, so "+" starts with a negative field excursion. Ages and displacements below are in micro-units. Rates are ppm for age, and micro-units per lab time for motion. Omitted cases lack at least one pair of local reference or receiver files.

## R36 means at 540–720

| Input | Receiver | Odd x | Even x | Odd age | Even age | Odd age slope | Even age slope |
|---|---|---:|---:|---:|---:|---:|---:|
| single | point | 270752.125 | -382.155 | -379860.000 | 536.156 | -0.000 | 0.000 |
| single | W | 272881.309 | -400.439 | -381040.366 | 564.647 | 5.172 | 0.040 |
| single | M | 269803.898 | -428.608 | -377092.686 | 658.651 | 21.867 | 0.546 |
| single | M-W | -3077.411 | -28.169 | 3947.680 | 94.004 | 16.695 | 0.506 |
| quarter | point | 67688.031 | -23.885 | -94965.000 | 33.510 | -0.000 | 0.000 |
| quarter | W | 68220.334 | -25.027 | -95260.171 | 35.259 | 1.293 | 0.003 |
| quarter | M | 67450.970 | -26.788 | -94273.630 | 41.118 | 5.466 | 0.034 |
| quarter | M-W | -769.363 | -1.760 | 986.541 | 5.859 | 4.173 | 0.031 |
| opposed | point | 0.000 | 0.000 | -379860.000 | 0.000 | -0.000 | 0.000 |
| opposed | W | -0.000 | -0.000 | -381040.175 | 29.503 | 5.172 | -0.029 |
| opposed | M | -0.000 | -0.000 | -377092.481 | 106.279 | 21.868 | 0.547 |
| opposed | M-W | 0.000 | -0.000 | 3947.694 | 76.776 | 16.695 | 0.576 |
| return | point | 0.000 | -764.310 | 0.000 | 1072.312 | 0.000 | -0.000 |
| return | W | -909.423 | -795.731 | 942.268 | 1142.626 | 7.559 | 0.081 |
| return | M | -2620.113 | -910.430 | 2210.760 | 1453.921 | -44.405 | 1.656 |
| return | M-W | -1710.690 | -114.698 | 1268.492 | 311.294 | -51.964 | 1.575 |

## Terminal values at 720

| Input | Receiver | Original x | Reverse x | Original age | Reverse age | Peak original abs(x) | Peak reverse abs(x) |
|---|---|---:|---:|---:|---:|---:|---:|
| single | point | 270369.970 | -271134.279 | -379323.844 | 380396.156 | 270369.970 | 271134.279 |
| single | W | 271420.623 | -272235.674 | -379975.872 | 381065.543 | 273204.283 | 274001.346 |
| single | M | 268906.660 | -269769.689 | -375092.157 | 376472.250 | 275938.848 | 276745.286 |
| quarter | point | 67664.146 | -67711.916 | -94931.490 | 94998.510 | 67664.146 | 67711.916 |
| quarter | W | 67931.334 | -67982.287 | -95099.530 | 95164.134 | 68376.114 | 68425.922 |
| quarter | M | 67307.795 | -67361.705 | -93906.717 | 93991.152 | 69061.284 | 69111.701 |
| opposed | point | 0.000 | 0.000 | -379860.000 | 379860.000 | 0.000 | 0.000 |
| opposed | W | -0.000 | 0.000 | -380517.950 | 380523.054 | 0.000 | 0.000 |
| opposed | M | 0.000 | 0.000 | -375643.905 | 375919.696 | 0.000 | 0.000 |
| return | point | -764.310 | -764.310 | 1072.312 | 1072.312 | 270369.970 | 271134.279 |
| return | W | -2858.080 | 1264.492 | 2534.839 | -233.862 | 268691.121 | 269495.373 |
| return | M | 1198.740 | -3142.595 | -663.151 | 3899.901 | 275559.154 | 276344.980 |

## Excess above upper bound at 540–720

Minima cover all three apertures and lab times. Means below use R36. Fixed-site checks and each aperture are separately recorded in bound.csv.

| Input | Receiver | Sign | Minimum | Mean | Fewest positive samples of 181 across apertures |
|---|---|---|---:|---:|---:|
| single | W | plus | -1554.907 | -1151.875 | 0 |
| single | W | minus | 642.300 | 1208.857 | 181 |
| single | W | even | -6.777 | 28.491 | 151 |
| single | M | plus | 317.775 | 2889.809 | 181 |
| single | M | minus | -3990.432 | -2644.819 | 0 |
| single | M | even | -13.544 | 122.495 | 174 |
| quarter | W | plus | -392.027 | -293.422 | 0 |
| quarter | W | minus | 156.810 | 296.921 | 181 |
| quarter | W | even | -2.778 | 1.750 | 113 |
| quarter | M | plus | 76.187 | 698.978 | 181 |
| quarter | M | minus | -1024.729 | -683.761 | 0 |
| quarter | M | even | -6.639 | 7.609 | 136 |
| opposed | W | plus | -1548.792 | -1150.672 | 0 |
| opposed | W | minus | 636.116 | 1209.677 | 181 |
| opposed | W | even | -9.999 | 29.503 | 157 |
| opposed | M | plus | 302.839 | 2873.798 | 181 |
| opposed | M | minus | -4006.576 | -2661.240 | 0 |
| opposed | M | even | -29.145 | 106.279 | 165 |
| return | W | plus | -55.128 | 1012.582 | 178 |
| return | W | minus | -1306.175 | -871.954 | 9 |
| return | W | even | 63.335 | 70.314 | 181 |
| return | M | plus | -1735.465 | 2592.369 | 147 |
| return | M | minus | -4971.771 | -1829.151 | 51 |
| return | M | even | 239.761 | 381.609 | 181 |
