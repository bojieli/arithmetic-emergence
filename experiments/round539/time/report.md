# R539 — Independent timestep check

With the mixed .5 phase kick, halving dt from .05 to .025 at h=1.5 leaves the paired-amplitude discrepancy. At peak tracking the initial +5.1245% becomes +5.1231% and the later +4.2228% becomes +4.2225%. Centroid estimates are within .007 percentage point of peak. The two signed carrier discrepancies move by approximately −5.5 ppm of rest. All duration and stability tests pass. This rules against temporal discretization as the main cause of the large paired discrepancy. [R536](../../round536/size/report.md) changes the disturbance itself.

Run score.py with the R408 Python environment. Results (`results.txt`) use True for the R526 reference and False for the new time step.
