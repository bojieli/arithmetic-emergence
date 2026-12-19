# What disappears when the prepared envelopes separate?

For the forced continuum wave in this test, the leading gapped-mode response depends on local overlap. The massless retarded response can stay finite after that overlap vanishes. The result is conditional on prescribed translating envelopes and an initially empty mediator. It does not imply that a propagating massive field has compact range.

With B=L√(αν), the signed gradient integrated along the receiver obeys

    B²U_B = J − J_Q/B² + O(B^(−2−η)),   0<η<1,

when the receiver at both observation endpoints is disjoint from the source at its initial location. Here J is the time integral of the derivative of the density overlap and J_Q inserts the multiplier c²|k|²−(k·v)². Both vanish if the leading trajectories stay disjoint. With overlapping endpoints the homogeneous transient generally survives one order earlier. The exact Fourier solution, endpoint primitive and summability argument appear in proof.md. The earlier initial.md overestimated regularity at the inner join of the taper. The stronger remainder of protocol.md is unproved. The corrected bound was written before computing the spectra.

Across 400 combinations, the cutoff 64 to 96 check differed by at most 2.63×10⁻⁷ and the independent radial overlap calculation by 1.91×10⁻⁹ in units of the close J. On moving overlapping pairs, the RMS fractional error of J alone fell from .003428 at L=8 to .00001337 at L=128. The first correction reduced this by 451 times at L=8 and nominally 11,902 times at 128. The stationary control retained a larger .000683 RMS error at L=128. Its predicted endpoint oscillation reduced that by 9.77 times. At offsets 54 and 60, the maximum |B²U_B/J_close| at L=128 was 1.17×10⁻⁹.

Some residuals approach numerical precision of the spectral calculation. A second run at cutoffs 128 and 160 and double the radial quadrature, in resolution/, gave the same uncorrected moving and stationary errors within 10⁻⁸. The corrected moving gain at L=128 changed to 146,495 and the far maximum to 2.54×10⁻¹¹. The numerical statements supported here are strong suppression and passage of the prespecified tolerances. Neither the fine residual magnitudes nor a decay exponent extracted from the smallest signals are resolved.

The checks isolate the continuum kernel. The separate GPU tests include spreading, lattice derivatives, temporal discretization, and mixed interaction channels. Run sh replay.sh in each directory for standard-library scoring of archived spectra. Regenerate the spectra with python3 -B predict.py and a C++17 compiler in a disposable copy, since hash checks preserve the original floating-point output.
