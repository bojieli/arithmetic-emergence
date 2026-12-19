# Which speed contributes to the timing error?

This follow-up is motivated by a specific coefficient in the R306 lattice law. It was formulated after observing the initial d6 L36 and d8 L26 results. All CPU comparisons freeze the original laboratory Fourier weights, time focus, canonical normalization and observer, except for a separately labeled detector test. No feedback is applied here.

Let e=1/d, h=e/5, k=κe², J=1+κ−k and C=1+κ. The long-wave term in the neutral axial symbol is

    [4 J sin²(5hp/2)+4 k sin²(hp/2)]/e² = (J+k/25)p² + O(e²p⁴).

For the canonical four-phase recurrence the zero-frequency homogenization adds the factor z in design.py. The reference detector uses c²=zC. The finite neutral squared speed is z(J+k/25), a relative defect 24κ/(25Cd²). The bare axial gradient term of the charged band has the same coefficient. A gapped carrier also involves the frequency derivative of the four-phase dispersion, magnetic dispersion transversely and finite-momentum terms. The zero-frequency speed cannot determine its timing by itself.

Compare these cases on every R306 grid.

* A. Original free lattice with all five magnetic bands.
* B. Free lattice with J=C−k/25 and no other coefficient change. Use the same forward-branch preparation prescription, recomputing the eigenphase and initial momentum consistent with this dispersion.
* C. Continuum torus at c with the original momentum labels.
* D. Continuum torus at squared speed z(J+k/25), keeping the same mass and original labels. Retain the original c in the receiver. This separates an isotropic acoustic-speed-only surrogate from a change of the actual magnetic law.
* E. Reread the original A field with squared speed z(J+k/25) in both the derivative estimator and the timing rule. This changes the inferred path. It is a detector intervention.

Decompose R_A−R_C=(R_A−R_B)+(R_B−R_C) for the terminal delay ratio R. Quote both signed terms, compare R_A−R_B to R_D−R_C, and report the fraction of cases with |A−B|>|B−C|. Separately compare |A−B| to |C−1|, which includes finite-volume residuals, and to |A−1|. Ratios of signed terms near a cancellation need care. Also report successes over all durations because an endpoint can be deceptively close to one. Retain translations and failures. Expect a nonzero role for J, with greater absolute speed defects at lower d. This is a conditional counterfactual of the free canonical recurrence. Changing J also changes the top symbol 12(J+k), and would require separate retuning or an independent law to implement in an original alternating-background model.
