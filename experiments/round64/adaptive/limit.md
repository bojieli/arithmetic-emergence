# Why a complete reset needs an additional operation

## A reversible update

The microscopic state here consists of two consecutive field slices u and p. The ordinary update uses the current force F(u) to produce

    S(u,p) = (2u − p + Δt² F(u), u).

Given a new pair (v,u), compute p = 2u − v + Δt² F(u). This is the unique preceding state. This argument works for any deterministic force of u alone, including the nonlinearity in this model. A fixed number of such steps is one-to-one in exact arithmetic. Adding an input pattern specified independently of the field is also invertible if the pattern is known.

## A many-to-one intervention

Consider two identical slices equal to 1 + ε cos(2πz/5) at every cell, with z the five-valued counter. At ε=0 every mean site energy is 0.555 under the sampled centered-velocity convention. For each nominal radius used here this lies strictly inside the region of full reset. By continuity on the finite grid, the same remains true for sufficiently small ε of either sign.

The average of the five cosines is zero. The energy-based projection therefore sends all these pairs of slices to exactly the same pair of uniform unit fields. It loses the initial amplitude. It cannot agree on all states with any fixed sequence of unmodified updates on the same state space. The conclusion still applies to a predetermined sequence containing known additive input patterns.

A small numerical example in reversibility.py uses a periodic 10 × 10 × 10 base, five counters, the R52 force and four amplitudes from 0 to 0.05. The four reset outputs agreed exactly in the chosen floating-point calculation. Advancing the unchanged rule 24 steps and reversing those steps recovered each input to within 1.9 × 10⁻¹⁵ in maximum absolute error. The algebra establishes the claim. This small experiment illustrates it independently of the packet trajectories.

## Scope

A detector that examines part of the field can see an answer disappear while information remains in other modes, outside the detector, or in the second stored time slice. Reversible dynamics can also move old information into additional degrees of freedom. The impossibility concerns exact replacement of the entire two-slice state by this many-to-one projection for all initial fields. It does not preclude effective overwriting of a particular observable or reversible computation with auxiliary storage. It gives no thermodynamic work bound.
