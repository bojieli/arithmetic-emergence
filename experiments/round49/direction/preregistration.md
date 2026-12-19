# Directional transport protocol

Written before the round 49 sweeps. This is an internal prospective decision record. Prior rounds 42, 43 and 47 already found favorable W propagation, poor short X localization and a high-speed W failure. This protocol tests joint operation of two phase readouts, transport and binary decoding, including a previously untested diagonal and connected counterfactual graphs. The effect sizes below are engineering tolerances chosen in advance, with no statistical significance attached.

## Inputs

Use the real five-residue field and two-frame launch of round 47, h = 1 and dt = 0.2. Change only direction, graph, preparation and box. For unit d in {W, X, (X+W)/√2} contract the coordinate parallel to d and evaluate the carrier and internal Gaussian envelopes at the resulting rest-frame coordinates. If q = d·(x,w), use S = γ(t − vq) and (x',w') = (x,w) + [γ(q−vt) − q]d. The magnetic Gaussian uses x',y as the two narrow coordinates and w' as the broad one. Its spatial phase is −B(x + d_x vt)y/2, as in the X and W endpoints of round 42. The ordinary preparation uses zero magnetic field in the shape, launch phase and trial frequency while retaining the first residue harmonic.

All graphs use the same local real nonlinear equation and periodic base. The Y move increments y and adds j to the residue. Test these four pairs.

1. Arithmetic j = x mod 5 with magnetic preparation.
2. Connected flat j = 1 only on the distant y seam and zero elsewhere with identical magnetic preparation.
3. Connected noncommuting j = 1 when x is nonzero modulo five and zero otherwise with identical magnetic preparation. The unit rectangle shifts residues by a position-dependent amount.
4. Connected flat as in 2 with ordinary preparation. This is a preparation control and is evaluated separately.

For each pair run rest and launch parameters 0.2, 0.4, 0.6 for the three directions. Use +0.01 for calibration and ±0.003 as distinct held-out signs. The signed projections use no sign correction before decoding. Both readouts use the same packet and same energy tracker, on the y = 0 plane. Track both X and W by unwrapped circular energy moments. Fit a straight line to unwrapped local first-harmonic phase during times 0–60 of +0.01 at the same graph, launch and direction. Freeze the slope and intercept. Read the sign of the projection on this predicted phase for each ±0.003 launch, normalized by its nominal magnitude. Use the corresponding sign's independent stationary run for rest-rate calibration. No true sign is available to the detector.

## Fixed criteria and ranking

At unit sample intervals from t = 61 through the end, both held-out signs must pass all gates.

* Transport requires net displacement projected along d during this interval of at least 75% of nominal v times elapsed time, and perpendicular drift at most 10% of nominal displacement. At least 95% of samples must have both at least 70% of the energy weight and 70% of the nonuniform tag weight inside radius five around the energy centroid.
* Binary readout requires at least 99% of samples with correct sign and at least 95% with signed normalized projection greater than 0.25.
* Clock operation requires normalized tag amplitude ≥0.25 and carrier amplitude ≥0.25 in both moving and resting records on at least 95% of samples jointly. All one-unit displacements must be subluminal. No absolute wrapped phase increment for either clock or rest reference may reach 2.8 radians. Both phase slopes against laboratory time divided by their respective rest slopes must match mean √(1 − |ΔX|² − |ΔW|²) to within 0.01, and differ from one another by at most 0.005. Require positive moving and rest slopes. Clock tests use the entire held-out interval with no censoring of failures.

Screen on periods (x,y,w) = (80,40,80) through T = 120. Rank speed choices for each graph-preparation and direction by the number of gates passed across the two signs (six possible), then worst-sign fraction simultaneously satisfying both core thresholds, then worst-sign fraction exceeding the signed margin, then higher nominal speed. Validate the top-ranked speed even when all speeds fail. Validate also v = 0.4 for every pair and direction as a common matched control. Validation uses freshly launched fields on periods (200,60,200) through T = 360, the original smaller-box phase forecasts with no refit and new same-box rest calibrations. Report every result. The independent larger grid and later window test numerical transfer, with correlated deterministic trajectories. No claim of independent random trials, invariant propagation, causal isolation from boundaries or proof of an emergent spacetime follows from a pass.

Cross-check the W arithmetic +0.01 case against prior round 47 at v = 0.4 on the identical 80 × 80 × 481 box. Confirm graph indexing using the commuting preparation's X/W exchange symmetry. Save parameters, reference histories, test histories, decisions and raw observables before interpreting the outcome.
