# Resolve spatial signals before combining phases

The erasure study showed that nearly opposing contributions could erase the phase in a single pooled reading. This detector uses the same field at the same time and changes only the spatial summation. First sum the complex response along each X strip of the moving disk. Call those sums D(w). The previous decoder used the argument of the square of the sum. The new one uses the argument of the sum of squares. In each case round the resulting angle in fifths of a turn and invert the doubling modulo five. Opposite signals add after squaring. Other phase differences can still cause cancellation. A secondary decoder treats the two halves of the disk as two strips.

At nominal 0.35 the original disk gave 217 of 225 answers over nine times. Both spatial alternatives gave 225. The strip decoder also gave 225 on the blank. Only 200 of the 225 moving cases passed the separate full-volume spatial test. Readout improvement cannot establish storage by itself.

At a new speed parameter 0.27 all three decoders gave 225 of 225 on both the carrier and the blank. The intensity inequalities were met with the carrier at all nine times. At time 36 the spatial centers were only 9.45 units apart for radius-five detectors. Excluding that overlapping sample leaves **200 of 200** passing both the phase and spatial criteria, across eight times from 39 through 60. This is a new speed and a short window. No longer persistence, direction independence, or physical overwriting follows.

At the new speed the original detector already succeeded. It does not independently demonstrate a benefit from changing the readout. The first speed and time of cancellation motivated the design. Each answer uses five externally phase-stepped input settings, a calibrated transverse plane, an individual-input control and a separately supplied trajectory.

Use python3 run.py to recompute the results. The program checks archived agreement on the original volume totals and complex sums before analyzing the new signal. Launch scripts require CUDA and separate machine access.
