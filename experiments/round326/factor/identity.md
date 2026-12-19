# Exact identity behind the rank test

This algebraic note was added after the forecast. It changes no acceptance threshold.

For a single propagation mode, write the leading carrier emission and reception factors as eᵢ and rⱼ. Require nonzero factors, as in the moving preparations here. Divide each response by eᵢrⱼ. This leaves its cross ratio unchanged. The remaining operator is bilinear in the normalized source and the normalized detector, including integration across space and time. Use I for both reference profiles. Write S as I plus a difference at each vertex. Bilinearity then gives the normalized matrix

    [ F      F+Y       ]
    [ F+X    F+X+Y+Z   ] .

F is the I,I response. X and Y each contain one difference. Z contains both. Provided the off-diagonal responses are nonzero,

    D₀ = (F Z − X Y)/[(F+X)(F+Y)] .

This identity is exact for the massless channel with any carrier factors and bilinear retarded kernel. If both normalized differences have size O(L⁻²), the bilinear form is bounded uniformly in the chosen norms, and |F| is bounded below, it implies D₀=O(L⁻⁴). Observing small X and Y alone cannot establish the required bound on Z. Fast oscillations in the launch and receiver can give cancellations after integration without making the original functions small. Consequently the identity supplies a sufficient condition and a reason to measure the exponent, not a proof of the exponent.

The same argument need not suppress a second mode. Its source and detector coupling ratios differ at leading order, so its two differences can both be of order one, multiplied by an overall propagation amplitude O(L⁻²). This explains the distinction between the measured cross ratio of a single mode and that of their sum.
