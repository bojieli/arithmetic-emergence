# Intervention, normalization and checks

For the original update and signed energy measurement see [R290](../../round290/late/methods.md). Denote the vector of nonlinear accelerations inside the tick update by $F=-\nabla U$. The intervention replaces it by

$$
F^{(M)}=F-(1-M)\langle F\rangle\mathbf 1.
$$

The brackets denote an average over the entire ring separately for each real launch. The solver first sums the force before applying the final linear filter T. This gives the same average in exact arithmetic because $T(0)=1$. The directed first- and fifth-neighbor differences still contribute at every tick. For a given field the change affects only its zero Fourier component. The changed trajectory can subsequently modify every mode.

The intervention does not remove the measured uniform kinetic energy. The full detector includes that energy and a separate subtraction tests how much it contributes. The change of force is nonlocal and generally need not derive from a potential. No interpretation as an energy-preserving alternative is intended.

## Fixed predictions

For the [slow displacement estimate](../../round291/drift/methods.md), multiply the inferred mean displacement by M, with no other changes. The predicted phase correction in the geometric sums is nonlinear in M. In particular M=2 doubles the predicted phase shift and need not double the change in the signed response. Six conditions are specified in [the protocol](protocol.md).

Use the unprepared fixed-background primary forecast at the matching amplitude as reference. The values are $1.1790736578\times10^{-20}$ for the phase null and $1.8865178525\times10^{-19}$ for the double-amplitude test. In the scorer, pred and end give predicted and observed responses divided by that reference. The value err is the absolute difference, zero is the signed contribution of homogeneous kinetic energy, and peakzero gives its maximum absolute size over all readouts. These are all normalized by the same reference. By contrast, mean and predmean are absolute kinetic energies per site for the eight launches with all inputs present, averaged without signs.

The original R290 control called for a sensitivity floor of twenty times the maximum phase-cycled free drift or $10^{-10}$ of initial free energy, whichever was greater. That rule resolves the large primary response. Several smaller residuals reported here are below its floor. The .5% prediction tolerance in this intervention study gives a predeclared comparison, without establishing .5% absolute experimental accuracy.
