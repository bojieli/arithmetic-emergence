# How much does the source fail to conserve?

The R340 sixth-order capped model measures the norm of the divergence of the summed radiation source divided by the norm of the derivative symbol times the sum of the norms of the five separate contributions. The numerator is the failure of a local balance equation. The score is dimensionless. It does not measure energy lost per tick.

At n=32 the 24 unequal-energy cases had median 4.3712 × 10⁻¹³ and maximum 1.5359 × 10⁻¹¹. Pooling these with 32 opposite-pair cases and 12 directions of one cyclic collision gives a median 2.9603 × 10⁻¹³ and maximum 1.9413 × 10⁻¹⁰. These are deterministic examples and the 12 directions share the same incident pair.

## A free-source counterexample

Take a neutral mode at spatial phase (π,π,π) on an even periodic lattice. Pair the two free temporal signs with phases θ and −θ. This interference term is present in a real standing oscillation. The R340 vertex uses a centered spatial derivative whose symbol vanishes at π. Write a for the temporal derivative symbol at θ. The temporal symbol of the transfer is evaluated at 2θ. Both are nonzero since θ≈3.12764. The two incoming derivative vectors are (a,0,0,0) and (−a,0,0,0). Substitution into the symmetric massless scalar stress gives a diagonal matrix with all four entries −a²/2 times the common product of three nonzero leg filters. The transfer derivative has only a time component. Therefore

    ‖d · T‖ / (‖d‖ ‖T‖_F) = 1/2.

The result is an exact ratio for this free-source test. The interference causes the spatially integrated source density to oscillate on a periodic grid. It does not disprove conservation of other quadratic invariants of the free update. It also does not give the worst value of the separate five-term collision statistic. Refinement while following the shortest wavelength changes the physical wave. At a fixed smooth physical momentum one can still obtain sixth-order convergence.

Run python3 -B check.py from this directory with the sibling R340 dependencies. The script aggregates the recorded collision rows and computes the standing-wave examples from the free symbol. In check.txt family 0 denotes cyclic, 1 opposite, 2 unequal and −1 pooled. Free rows give n, spatial phase fraction of π, temporal phase, transfer derivative norm, stress norm and normalized residual.
