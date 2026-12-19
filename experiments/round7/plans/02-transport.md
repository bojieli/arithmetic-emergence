---
title: "Can the same operations carry a signal and compute a product?"
subtitle: "Research plan 2 · 13 December 2026 · Four GPU studies and independent algebraic checks"
lang: en
---

## Why the claim changed

The first hypothesis was that the same algebra might explain both arithmetic and physical motion. A counterexample now separates them. A pulse can carry a binary distinction in a control with the rectangle product removed. On the original graph at speed 0.30 the distinction stays with the pulse along W and separates along X. A wave escaping the finite box and a failed detector are separate explanations to control. See rounds 49 and 50.

The narrower hypothesis is that requiring low energy access to **the same elementary operations** that compute a product restricts how a wave can travel. This predicts a restriction on a class of models. It need not imply a unique microscopic rule or predict three dimensions.

## What is changed

A site has integer coordinates x,y,w and a counter z modulo p. X increments x, Y increments y and adds x to z, W increments w. Write D(S)u = u(S)+u(S⁻¹)−2u at each site, with both moves applied from that site. Test

    u_tt = Σ over S in {X,Y,W} of [κ D(S) + D(S^q)/H²] − u + 0.1 u ln(max(u²,10⁻¹⁰⁰)).

For the common screen take p=q=5, H=1, microscopic spacing h=H/q, κ=0.25 and time step 0.2H. Compare with the original nearest neighbor rule. The long moves are an intervention. W already commutes with X and Y. Its matched stride, the weights, three directions, potential and time update are inputs. The new causal range requires a new boundary check.

## What would discriminate explanations

1. **Arithmetic and energy.** Test when the long moves admit a low kinetic energy sector and whether a unit operation preserves it. Include composite p, nonfaithful harmonics, left actions and closed loops whose intermediate states leave the sector. A weaker criterion may permit shorter moves.
2. **Transport and matter.** GPU 0 follows the pulse and a signed internal excitation separately in axial and diagonal motion. GPU 3 decodes actual modular products with and without a shared reference. Include a flat control, a nearby stride and κ=0. Report phase calibration, integrated contrast and loss from the moving core separately.
3. **Time and distance.** GPU 1 tests moving clocks under refinement. Calibrate speed by signal propagation separately. Compare two independent internal frequencies, directions and speeds against one proper time law. A phase locked to the carrier supplies one reading. Test ranging on unseen pulse shapes.
4. **Gravity.** GPU 2 reverses probe sign and changes clock preparation at fixed source. Require one inferred geometry to predict delayed signals, clock shifts and free trajectories outside source overlap. Compare direct wave mixing and vary source energy independently of amplitude. Distinguish a failed response law from a bound on all interactions.
5. **Space and dimension.** Vary the number of commuting directions and their weights. A result that survives arbitrary dimension cannot explain selection of three. Seek a selection principle only if a dimension dependent observable has an independent justification.

## Decision and replication

Keep physical long length fixed in the algebraic scaling argument. A fixed microscopic spacing comparison changes the physical stride and requires its own speed calibration. Separate a large spatial box, a small step, a long observation and a changed counter period. Require each estimated numerical error below one tenth of a reported effect for quantitative attribution. Preserve uninformative and failed cases.

A successful joint test requires the same configuration, preparation and observer resources. Screen results guide a fresh holdout. Freeze the prediction and exclusions before opening that holdout. If central strides restore transport, test whether simply adding any commuting links works. If the product can be extracted only with an external phase reference, report the cost. If clocks agree only after independent fits or gravity requires a new field, keep those claims open.

The original twelve-hour allocation (`plans/01-baseline.md`) remains the resource ceiling. The second plan records a revision after seeing earlier screens. Individual protocols specify which tests are prospective.
