# Unknown launch velocity can be separated by time reflection

The previous detector could reject the right rule solely because the two starting slices differed. In the finite linear model the four-step clock has an exact reflection symmetry. Access to both sides of its symmetry point allows two separate tests. A timing error of one tick breaks this procedure in the trials below.

## Exact separation

Let q₋₁=P and q₀=F. The update is qₙ₊₁=(aₙI−L)qₙ−qₙ₋₁ with a₋₁₋ₙ=aₙ. Thus q₋₁₋ₙ solves the same equation. In a linear equation the two combinations

    eₙ=(qₙ+q₋₁₋ₙ)/2,   oₙ=(qₙ−q₋₁₋ₙ)/2

are also solutions. The even component has e₋₁=e₀=(F+P)/2. The odd component has o₋₁=−o₀ and o₀=(F−P)/2. The first uses the R328 equal-slice operator. The second has initial polynomials P₀=1 and P₋₁=−1. Translation of the spatial spectral variable again composes by addition. We fitted odd rows over the same restricted spectral interval. Their largest observed error on interlaced points was below 6.84×10⁻⁹ and maximum absolute row sum below 26.63.

Each component must itself factor into a common W profile times a fixed vector of labels to justify the cancellation. The vectors may differ between components. If a component vanishes, its detector abstains. The step from a reflected solution to its sum and difference uses linearity. Nonlinear equations need not permit that superposition.

## Coverage and errors

The panel comprises one representative of the desired constant nonzero shift and 84 alternatives. Both harmonics and the neutral sum are observed on a transversely repeated grating. At d=1,2,4,8 we examined every tick from the launch through physical time 32 and its exact reflected counterpart. The backward trace is calculated from the prepared slices. This represents extra temporal access, which a forward-only detector may lack.

When P=F the even detector decides all 85 correctly and the odd detector abstains on all 85. For P=−F these roles reverse. When the added predecessor term changes only the velocity coefficient, only the label or only the width, the one-sided standing detector rejects the true target. The reflected even and odd tests each cover all 85 with no errors on each mesh in those three conditions.

When the added predecessor term changes both the label and the width, the even component fails factorization. The even target residual .00541 to .00646 exceeds the rejection threshold, while the odd component still identifies the target. Both detectors decide all 85 on every mesh. With a one-tick error in the reflection anchor on a standing launch, both detectors reject the target despite full coverage. No negative rule was falsely accepted in the panel. These deterministic outcomes exclude noise, incomplete observation and uncertain clock phase.

Run sh replay.sh for the archived scores. FULL=1 sh replay.sh uses NumPy and SciPy to recompute the odd operators and tests. In the output, each tuple reports the target decision (1 accepts, −1 rejects, 0 abstains), negative false acceptances, total coverage, total abstentions and target residual.
