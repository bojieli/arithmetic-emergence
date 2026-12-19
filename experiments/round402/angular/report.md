# An angular test needs a slow source as well

In the notation of ../../round401/rank, take E=T⁰⁰, P=T¹¹+T²², J=(T⁰¹,T⁰²), D=(T¹¹−T²²,2T¹²). Expanding the reference contraction gives

    K = EE′ + EP′ + PE′ − 4 J·J′ + D·D′.

A least-squares fit using all pairings of eight evenly spaced beams and one rest source recovers these coefficients. On the three 97-source held-out matrices the relative Frobenius errors are below 5×10⁻¹⁶. Omitting D gives 17.26%, 6.59% and 4.11%. Omitting J gives 67.96%, 45.35% and 27.65%. The supplied features span the conserved static stress space by construction. Exact recovery checks the identification procedure only.

Training on beams alone makes E=P. The minimum-norm solution still fits new beams to roundoff but misses the mixed-speed and mixture matrices by 18.37% and 18.82%. Other continuations are possible. The ambiguity follows exactly from the null space of the training matrix. A future microscopic simulation should include rest, measure the residue at multiple transfers and hold out moving mixtures before comparison. The test does not derive the reference coefficients from a lattice.
