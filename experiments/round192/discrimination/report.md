# The same weak phase speed can accompany opposite fitted delays

Change one function in the weak scalar coupling, retaining the same linear slope at zero. In a prescribed uniform field the neutral phase speed and both weak rest-clock derivatives agree. In the R188 charged slab a pulse of width 3 has a negative fitted shift for the original response and a positive one for the alternative. A third response almost cancels the fitted timing change while preserving 91% of the original waveform difference norm. One fitted time does not determine the propagation law.

## The controlled change

Compare b(S)=S/√(1+S²), tanh S and S/√(1+κS²). All three functions are bounded and have b′(0)=1. Their cubic coefficients differ. The derivative of the uniform neutral phase speed at zero bias follows from the same spatial symbol L−2γ b D P² with P=1−L/C. The two filters act on the input and output neutral fields. The neutral sixth-power potential contributes a Hessian that vanishes at zero bias. At ε=1/16 and physical wave numbers .1 to .4 the four-tick calculation gives phase speeds between 1.099125 and 1.099152. The weak derivatives are approximately −3.808×10⁻⁶ for every law. The numerical disagreement at fixed wave number was below 2×10⁻²⁵ in relative terms. Equality of the derivatives follows analytically from the common slope.

A nonuniform charged source introduces another term. V denotes the direct change in the neutral propagation operator, Z the effect of matter excited by the pulse, and J the contribution from b″ acting on an existing charged density. To leading order the receiver correction is γ²(V+Z+κJ). Here κ=1 for the original law and 2/3 for tanh. The coefficient multiplying J depends on b‴(0). It enters at the same coupling order as V and Z. See R188 for the derivation.

## Nonlinear test at fixed spacing

All numbers below are fitted time shifts in units of 10⁻⁶. They compare the signal odd in sender amplitude with the free pulse, after projecting out its amplitude. At width 3 the original law gave −.035143 and tanh gave +.299971, close to the forecasts −.035101 and +.299992. Setting κ=.9650833434 cancels the width-3 timing coefficient by construction. The measured residual shift was −.000040, yet the trace difference norm remained 90.9% of the original.

Hold κ fixed and change the width. For width 2 the original, tanh and cancellation laws gave −.067210, +.111024 and −.048539. For width 4 they gave +.165335, +.675425 and +.218767. The cancellation does not transfer. Across all nine nonlinear trials the maximum relative error of the predicted trace change was .0210%. The maximum delay error was .00267% of the sum of absolute component delays. The width-3 original baseline repeats R188 with slightly different floating-point evaluation of b′.

## Phase and distortion

We also tested a common shift and gain at angular frequencies .1,.2,.3,.4 using the same tapered 30-unit window. If the signal difference is aU−τU′, the complex Fourier samples obey this relation at every frequency with the same real a and τ. Fitting these two real coefficients at each frequency recovers a synthetic common delay to 2.3×10⁻¹⁶ relative accuracy.

For the width-3 original pulse the four inferred shifts were +.749, +.466, +.121 and −.156. For tanh they were +1.759, +1.293, +.703 and +.191. The cancellation law gave +.854, +.553, +.182 and −.120. The measured change therefore depends on temporal frequency. The residual norm after fitting a single gain and delay in the shorter timing window was 7.12% of the original law's trace change, 63.64% for tanh and 10.36% for the cancellation law. These frequency estimates characterize a finite waveform after interaction with matter. They cannot be identified with a velocity of a plane wave in a uniform medium.

Run `sh replay.sh` here to verify all files and score the stored calculations. To repeat nonlinear acquisition in a separate copy use `sh run.sh` with Clang and C++17. The solver is generated from R188 by build.py and bundled, so the neighboring round is only needed to regenerate the C++ source.
