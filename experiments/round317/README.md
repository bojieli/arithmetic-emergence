# Research checkpoint 317

Read article/article.html or article/article.pdf. The separate universe-article-317.zip contains the X text and 12 image placements. This edition condenses the earlier long article. The prior research releases preserve the detailed experiments for sections 1–6 and 8–11. The new results and their limitations are described in the following directories.

- round307/clock/portable contains a sparse replay of the four billion-site clock runs. It re-evaluates placement and calibration from saved aperture data. It cannot simulate arbitrary new trajectories.
- round307/long contains 24 long-duration GPU records, matching earlier reference records, and a scoring program for phase accumulation. The original acquisition script has a historical path and deadline. Use the CPU scoring replay.
- round316/stencil contains local changes to wave propagation and the independent stress correction. The original implementation error is archived separately for comparison.
- round315/window derives finite conical receiver responses, numerical controls, fixed and growing observation windows and a reference made from incoming waves.
- round317/orient contains predictions from free phase speeds before measuring oblique detector responses, plus the second instrument that detected a stress ambiguity. Inspect center.md for the exploratory follow-up. The old outputs in audit are deliberately excluded from scores.

Run sh round317/replay.sh from the extracted root. Python 3, shasum and local LAPACK are used. The first two studies rescore archived trajectories. The remaining three regenerate numerical coefficients and detector tests. Full GPU evolution is not repeated. A few hashes are sensitive to floating-point and library details. The article build in round317/article uses Python, pandoc, Chrome on macOS and rsvg-convert. Optional context links to earlier reports may require previous archives. Earlier studies used different model variants and should not be interpreted as one end-to-end run.

## Revised research question

Does a single local action determine propagation, matter stress and the clocks used to measure them? Free dispersion constrained a difference signal. It did not determine the center response. A divergence-free change to stress can alter that response without touching free motion. Requiring agreement on both instruments now gives an independent constraint.

## Next tests

1. Introduce a dynamical detector with its own clock. Replace the prescribed tensor wave by a field radiated by an independently prepared source and test whether both readings survive when physical positions and delays respond.
2. Compare the revised stress against sustained, oblique, finite-bandwidth inputs with a fixed integrated energy. Vary timing errors independently from input coherence. A cancellation that needs an unbounded plane wave is conditional.
3. Derive the stress term by varying the same discrete action used for the matter update. Test whether the correction is local before reduction to the lowest frequency band, and repeat the cubic conservation test at missing and near-zero transfers.
4. Test clock calibration transfer across launch profiles on identical meshes. Measure binding and motion from the same wave after a physical impulse. The measured boost is a necessary preparation control.
5. Retain independent falsifiers for dimensionality and energy. The pulse criterion requires a specific source, and the long phase experiment measures angles modulo one turn.

No experiments on the physical universe are reported here.
