# R304. Can one detector recognize a finite patch without a calibrated gain?

Test the free linear response of R302 for every f with the same charge shifts and microscopic coefficients. The two equal initial slices at z=0 are nonzero only at multiples of five in X,Y. Multiply by a compact envelope in each axis including W,

    F_R(s)=cos(πs/(2R))^12   for |s|≤R,   zero outside.

Use side L=2R at R=40 and 20. Include R=80 as an additional transfer check. Repeat selected trials at L=4R with the outside set to zero, since a periodic copy can alter the receiver. The carrier grating within a patch is retained. The detector is still a single label at the spatial origin.

Take time samples from 4,8,…,32. The measured vector y is unknown up to one nonzero, time-independent, signed multiplicative gain. Use

    D(y,v)=min_{s=±1} ||y/||y|| − s v/||v|| ||₂.

Use the exact-grating forecasts alone from R302 to select two, three and four times maximizing the minimum D over all negative representatives. Use half that minimum as acceptance radius. Keep those decisions frozen on finite patches and report failure. Select separately using the smooth linear prediction at R=40, keeping the same sample count, candidate times and tie rule (earliest lexicographic tuple). Report within- and cross-radius performance. Require a positive margin above .001 on the three-sample R=40 design at R=40,d≥16 and report the four-sample alternative. Distinguish tests of target rule recognition from distinguishing all negative representatives from one another.

Use d=4,16,64. Test ±2 tick independent timing errors per coordinate with no correction and report exact timing. Use all combinations or a certified bound. Test whether the free smooth approximation transfers to finite spacing by comparing raw readings and distances to the decision boundary. Predict at least one failure of unmodified grating tests at R=20. Validate against a small direct finite-grid evolution and the spatially uniform limit. The observed nonzero launch strength, nonlinear dynamics, arbitrary readout drift, phase uncertainty in preparation and unrestricted f remain outside this linear experiment.
