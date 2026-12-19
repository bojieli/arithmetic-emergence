# Can we read an integer without knowing the circumference?

Two phase measurements separated by a known change of circumference can identify a winding label even when the absolute circumference is unknown. The procedure requires a calibrated length increment and coupling. A one-site error in the increment reduced recovery from 1,191 to 844 of 1,200 trials.

## Measurements

The data embedded in `run.py` come from the round 23 decoder's simulated returns, with 16 sites per length unit, coupling 1/2 and the original launch protocol. A reference pulse of label zero traverses the ring in each direction. Estimate the circumference as the mean of the two return times times the speed. Using nominal speed 0.5 overestimates lengths 25, 27 and 28 by 0.00862 to 0.00971. Calibrating speed once on a separate ring of known length 36 gives 0.49983280 and reduces these errors to 0.000259 through 0.000346. This is one complete circuit per pulse. The trigger uses the simulated intensity center. No external light pulse or local radar instrument was modeled.

For label $r$ from 0 through 11 the phase difference between opposite returns at length $L$ is predicted modulo $2π$ by

$$
p(L)=-q_rL,\qquad q_r=32\arctan[8\sin(2πr/3072)].
$$

The largest wrapped mismatch across the four lengths in the field records is 0.00979 radians. Subtraction gives $p(L+1)-p(L)=-q_r$ independently of $L$. The smallest circular separation among these twelve predictions is 0.50846 radians. Consequently a total differential error below 0.25423 radians suffices for nearest-label recovery. In the continuum limit $q_r=2πr/12$, so this reads the residue modulo twelve. Unrestricted integer identification does not follow.

## Noise and joint estimation

Add independent Gaussian errors to the calibrated ranges with absolute standard deviation $s$ and to each single phase with standard deviation 0.05 radians. Use 100 draws per label, reusing draws across comparable designs. These are simulated measurement errors on fixed field records. For trial ranges $R_i$ and phase differences $p_i$, jointly minimize

$$
\sum_i (R_i-L_i)^2/s^2 + \sum_i \operatorname{wrap}(p_i+q_rL_i)^2/(2\cdot0.05^2)
$$

over the label and integer site counts. Each independent length or adjustable base lies between 20 and 32 in steps of 1/16. Adjustable lengths are base, base + 2 and base + 3. At fixed label an independent length can be optimized separately. For shared base $B$ and shifts $d_i$, the timing cost differs from $3(B-\operatorname{mean}(R_i-d_i))^2/s^2$ by a constant. Search outward from the timing minimum until timing cost alone excludes improvement. The same lower bound applies to individual rings.

At $s=0.30$, about 1.1% of circumference, known lengths give 1,200 of 1,200 labels. Substituting raw ranges gives 797. Rounding to sites independently gives 806 and fitting lengths and label jointly gives 805. With known shifts, rounding the pooled base gives 1,035 and joint estimation gives 1,200. The joint fit gets the exact site counts as well in only 963 trials. Its length RMS error is 0.0565, compared with 0.282 for independent joint fits. At $s=0.15$ the independent joint and adjustable joint counts are 1,137 and 1,200. At $s=0.05$ both give 1,200, yet adding an unmodeled 1% common speed bias reduces independent recovery to 698 while adjustable recovery stays at 1,200. Only 402 adjustable trials then recover all lengths and the label exactly.

Using the difference between lengths 28 and 27 alone discards all timing data. The differential phase noise has standard deviation 0.1 radians. Assuming the correct unit increment gives 1,191 correct labels. Assuming 17/16 gives 844 and assuming 18/16 gives 449. This control changes the decoder alone. The test shows which calibration supplies the information. It leaves open how a physical device could realize precisely known shifts, and it does not infer the coupling, the mesh or the existence of an internal circle from the same data.

Run `python3 run.py` to regenerate `results.json`. Its four hit counts are for known lengths, raw range substitution, timing-only site estimates and joint fitting in that order. The standalone script replays recorded phases and timings. The field evolution is reproducible separately in round 23.
