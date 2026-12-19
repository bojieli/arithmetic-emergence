# What does a longer record buy the observer?

The [early symmetry](../../round104/slope/report.md) is exact. The [overlap experiment](../overlap/protocol.md) found that interaction with the reference columns eventually distinguishes the paired histories. We asked a stricter question. With no knowledge of either operand or the discrete phase slope, can one distinguish **all different products** in that experiment?

Use a library of 84 measured profiles, with four nonzero b values and 21 preparations per b. For a = 0 all five slopes coincide. For each other a they give five distinct offsets. Each signal is a transverse sum of the counter average over time, with L = 84. The remaining launch phases and origin are fixed and known. This comparison excludes b = 0 and arbitrary continuous phase errors.

For each pair of different products, take the largest absolute sample difference anywhere in the observed record. The minimum of these 2,720 distances is D. With each sample uncertain by at most ε, exact product identification for every library entry is possible precisely when D > 2ε. If it fails, the midpoint of a closest pair is consistent with both labels. Otherwise an observer can return the common product among all templates that fit within ε. This is an exhaustive test of a finite library with exact templates, independent of a noise distribution.

At ε = 10⁻¹² all 84 templates became distinguishable by tick 20 with all 84 axial readings per frame, tick 21 with eight evenly spaced samples rounded down, and tick 24 with only axial position zero. Even that last value requires an external transverse sum. At tick 19 the full aperture resolved 74 of 84 templates. At tick 20 its minimum separation was 3.52 × 10⁻¹¹.

At ε = 10⁻⁹ the full aperture separated only 64 of 84 by tick 24. At ε = 10⁻⁶ none were guaranteed. These counts describe worst-case ambiguity for each template, not observed classification errors. The hardest pair at tick 24 had (a,b,phase offset in fifth-turns) equal to (2,2,4) and (3,2,1). Both are shifted. Comparisons against coherent references alone miss this pair.

The separations are computed in floating point. We use the direct summed profiles and ignore differences below 10⁻¹³ as evidence of distinguishability. The exact criterion applies to the recorded templates. Error bounds on simulated dynamics and uncertainty in the library would require separate allowances.

Run python3 margins.py beside the overlap folder. In results.json each row contains tick, D, one closest pair of template identifiers and the numbers of distinguishable templates at the three tolerances in ascending order. Identifiers concatenate a, b and the phase offset in fifth-turns.
