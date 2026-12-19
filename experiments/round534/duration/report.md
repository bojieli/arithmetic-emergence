# R534 — Recovering elapsed time from local field changes

Two observers in different cells of the original unpinned R515 nonlinear lattice can estimate elapsed intervals from three ordered snapshots with no momentum or timestamps. They receive their 625 cell components and enough simultaneous neighbor data to evaluate the known accelerations. Each observer has a separate readout, but the snapshots themselves are synchronized. Their neighborhoods can overlap. The method recovers time in the units of the assumed force.

For preceding and following gaps a,b, let r=b/a, u and v be the two successive vector increments. Eliminating the central velocity gives

    v = r u + B Fbar,    B=b(a+b)/2,    a=√(2B/[r(1+r)]).

Fbar is the acceleration averaged with a triangular kernel on [−a,b] peaking at zero. Start with the central force and solve least squares for r,B. Interpolate the force quadratically through the three observations on [−1,0,r]. The kernel moments are (r−1)/3 and (1−r+r²)/6. Repeat for four total solves. A single scalar entry cannot separate both coefficients this way. Rank loss, negative ratios or negative B invalidate an estimate.

For each start, 40 triples with independently drawn gaps .05–.15 at integration step .00625 give the following relative errors in ppm. The sample windows overlap. The two observers estimate both intervals separately.

| Start | Median | 95th percentile | Worst | Largest disagreement between observers |
|---|---:|---:|---:|---:|
| Mixed | 1.52 | 10.29 | 14.98 | 6.75 |
| Coherent wave | .91 | 4.27 | 5.70 | .31 |

The central force alone has about .1% and .05% median error. At dt=.0125 the refined median errors are 5.67 and 2.83 ppm. Doubling the observation gaps at dt=.00625 raises the worst errors to 157 and 52 ppm. Field noise of standard deviation .00001 at the original gaps raises each observer's median to 374–475 and 790–868 ppm. No 625-entry trial was invalid in that panel.

Reversing the three observations reverses the fitted gaps to numerical accuracy on clean short records. Multiplying the acceleration by four halves the recovered time, as follows from the equation. Neither the arrow nor the unit of time can be inferred from this test. The existence of common slices is still assumed. R515 gives an implementation using local ordering and a supplied fixed step. This reconstruction concerns duration along those histories.

Run recover.py here with the R408 Python environment. See results (`results.txt`) and full table (`records.csv`). Scale 1, 2, 4 denotes gaps of .025–.075, .05–.15, .1–.3 respectively.
