# A broader lower-band packet sustains a radial field at fixed initial energy

**An unforced packet passed the finite-window point-source criteria on the ordinary lower branch.** At every tested time from 108.8 to 120 the potential agreed with the point prediction within .246% RMS and the inward gradient within 2.30% RMS. The same packet spread at almost exactly the same rate with the new coupling disabled.

![Measured radial profile relative to the point prediction](profile.svg)

## What changed

R109 generated a field from a lower-band packet, but its source spread too quickly. R110 showed that an upper-band packet spreads more slowly and also has the opposite dispersion curvature. Here we retained the original positive-curvature lower branch. The new variable was the initial width s. For a broad Gaussian packet with axial dispersion curvature β ≈ 2.1724, the estimated RMS radius growth is

R(t)/R(0) ≈ √[1 + (βt/s²)²].

The field travel time to a probe at a fixed multiple of s grows in proportion to s. The time for appreciable spreading grows in proportion to s². These two scales allow a finite interval after the field has arrived but before the packet has dispersed substantially. This is a preparation effect. It does not give a stable localized solution at arbitrary times.

We increased s from 10 to 24. An eight-tick tangent calibration fixed the new amplitude at .0204681 to match the R109 width-10 packet's initial quadratic energy. We left the nonlinear law, harmonic, checkerboard and coupling γ = .001 unchanged. The cubic interaction was introduced in R107. It explicitly makes spatially varying charged motion source an ordinary scalar field. No external field or compensating shell was applied.

## Three comparisons

First, we propagated the nonlinear law with and without the added coupling. We also propagated a separate linear charged wave a and its retarded scalar response. The independent scalar recurrence is δ²φ = (f′ₙ − L)φ + .001 D P(a La), using R109 notation. The paired inward gradient at N1300 agreed with this prediction to relative L² error 1.16 × 10⁻⁶. The gradient without the coupling was 2.81 × 10⁻⁹ of the predicted norm. This test isolates the implemented interaction.

Second, we tested a static point source with strength J computed from the tangent trajectory, with no fit to the measured profile. The potential is J/(4π c² r) and its centered inward difference is J/[4π c²(r²−1)], where c² = .04(25+K). We used the same temporal and spatial filters as R109. Each window covers eight frames and each error is RMS over 18 relative discrepancies, six axial directions and radii 56, 60 and 64. At t = 108.8, 115.2 and 120 the respective potential errors were .066%, .244% and .209%, and gradient errors were 2.30%, 1.18% and 1.67%. All 57 overlapping eight-frame windows between these endpoints passed. These are correlated measurements of a deterministic simulation.

Third, we predicted the potential from the initial parameters alone. The Gaussian-envelope calculation in gaussian.md uses a dispersing charge density and integrates the retarded continuum Green function. It uses no measured source waveform or normalization from the lattice run. Across the same three scheduled windows it predicted the full nonlinear potential within .367% RMS and the gradient within .399%. The static point approximation using the same analytic strength gave 1.80% gradient error. The Gaussian approximation did substantially worse on retrospective narrow launches, including 22.0% gradient error on the R110 lower packet.

## Localization and scope

The charged RMS radius increased from 29.227 to 32.081, a 9.77% change. The minimum fraction of squared charged displacement within radius 56 was 97.19%. Removing the coupling changed the final radius by less than 4 × 10⁻⁷. This argues for slow dispersive spreading as the reason the source remained compact during the observation interval. At radii inside the packet the force is substantially weaker than the point prediction. At larger distances the outgoing wave is still time-dependent. The experiment does not establish a static asymptotic field, universal acceleration or binding.

## Scale and boundary controls

The full N1360 geometry would have 12,577,280,000 values per field slice including the counter. We evolved a symmetry reduction. Simultaneous x,y inversion preserves the counter update, and independent W reflection preserves the resting source. We retained the full y range and folded x and W, with y reversed on crossing the x cut. At N700 the reduced trajectories matched the original R109 measurements within 2.32 × 10⁻¹⁷ maximum absolute discrepancy and the paired gradient within 5.98 × 10⁻¹² relative L².

The N1300 and N1360 matched-energy profiles differed by 7.37 × 10⁻⁹ in relative gradient L². This is evidence against appreciable box sensitivity in the measured interval. The graph's exact domain of dependence extends beyond the nominal continuum front at these late times. R109's narrow, short run remains the strict pre-boundary control.

At N1300 the original amplitude .075 at width 24 produced 13.43 times the matched initial quadratic energy. It still gave 9.77% radius growth and 1.77% aggregate point-gradient RMS error, practically unchanged. All tested residual excursions remained within the guard. No comparison here assumes that this quadratic energy is conserved by arbitrary nonlinear backgrounds.

## Replay

Run `sh replay.sh`. The symmetry check requires R109 localized/wide700.bin. Retrospective continuum comparisons use R109 wide700.json and R110 lower.json and equalE.json. To regenerate trajectories, run `sh launch.sh check700`, `python3 check.py`, `sh launch.sh pilot` and `python3 check.py match`, then `sh launch.sh NAME` for matched1300, matched1360 and fixed1300. The R109 binary layout now uses 406 instead of 206 spatial samples per axis. The pilot contains the tangent run only. The independent continuum comparison was specified during the first large run, before viewing its profiles.
