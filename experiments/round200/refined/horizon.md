# Correction before GPU acquisition

A software test of the scorer using R182 records exposed an off-by-window error. At ε=1 and W=22 the distance is 42 and the upper endpoint of the nominal ±5 window is 46.83. The slope stencil also needs one later value. Increase the observation horizon from 46 to 48, preserving all original observation windows and thresholds. The R182 validation data cover 60.
