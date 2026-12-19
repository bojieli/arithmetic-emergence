# Predicting and reversing a preferred spatial direction

## A change with three constraints

[Round 82](../../round82/shell/report.md) identified a persistent direction-dependent error after controlling periodic images with a spherical source. Its sign differed along a coordinate axis and a body diagonal. A fourth-order term in the lattice dispersion predicted the pattern. The [new experiment](protocol.md) changes the microscopic equation to vary the coefficient of that term through zero and tests whether the physical error reverses with it.

The old Laplacian sums weighted differences from neighbors one and five lattice steps away along each axis. Let w and a denote the respective weights. Give each of the eight neighbors at (±5,±5,±5) an additional weight q. In the five-counter algebra each fifth power leaves the counter unchanged modulo five. The three fifth powers commute there. All eight added links therefore have unambiguous endpoints, regardless of axis order. Adding their differences is a new physical assumption.

Each link crosses the alternating sign pattern. A weighted degree of 7.5 keeps its spatial eigenvalue at 15. On the counter-independent field, the exact positive spatial eigenvalue is

    λ(k) = 2w Σᵢ(1−cos(0.2kᵢ)) + 2a Σᵢ(1−cos kᵢ)
           + 8q(1−cos k₁ cos k₂ cos k₃).

The quadratic coefficient of |k|² must remain 1.01. The first two constraints give

    12(w+a)+16q = 15,     0.04w+a+4q = 1.01,
    w=0.25+25q/9,         a=1−37q/9.

The fourth-order term is −q|k|⁴−(B−q)Σkᵢ⁴ with B=(0.0016w+a+4q)/12. Isotropy to fourth order therefore fixes

    q* = 1.0004/(12+8/75) = 0.08263215859…

This gives w≈0.479534 and a≈0.660290. We compare q/q* equal to 0, 0.5, 1 and 2. All nonzero link weights are positive. The coefficient of the directional term relative to the old coefficient is 1, 0.5, 0 and −1. The remaining isotropic fourth-order change contributes a contact term in the leading expansion of the inverse. Higher-order terms can still select directions. Exact rational checks in weights.py caught an initial algebra error before any new nonlinear trajectory here was launched. The frozen protocol uses the corrected weights.

## Measurement

We use the smooth finite shell and central source of round 82, raised over 2448 ticks and held for 8192 ticks in each cube. The zero-weight cases are its recorded trajectories. We measure Φ as the mean of each complete eight-tick cycle on three rays with spacings d=0.2√j for j=1,2,3. To reduce detector bias the primary radial derivative uses

    −Φ′(r) ≈ [−Φ(r−2d)+8Φ(r−d)−8Φ(r+d)+Φ(r+2d)]/(12d).

We time-average the gradient over the last 256 cycles and divide by 1/(4π·1.01·r²). Subtracting one gives the fractional error at each point. We report its spatial RMS and its projection on the precomputed vector T of the old leading anisotropic errors. T uses the term proportional to H in round 82, differentiated with the same stencil. The signed projection ΣeᵢTᵢ/ΣTᵢ² tests the predicted sign reversal independently of isotropic error. The prediction uses the known parameters of the law and Gaussian. It includes no fitted scale factor. We retain the worst-cycle gradient RMS and the simpler two-point derivative for comparison.

## Results

All four sizes N=400,600,800,1000 passed the prespecified tests. In the near band, 8≤r≤12, the mean gradient RMS error fell from 0.4123–0.4126% to 0.0159–0.0162% at q*. Across 16≤r<24 the corresponding change was from 0.1383–0.1407% to 0.00132–0.00546%. The late mean gradient at q* agreed with the separately evaluated linear periodic inverse within 0.00082% RMS near and 0.00526% RMS far, relative to the free-space prediction.

The near projections were 1.033–1.034, 0.536–0.537, 0.031–0.032 and −1.003 to three decimals where applicable. In the outer band the largest discrepancy from the predictions 1, 0.5, 0 and −1 was 0.0182. This sign reversal provides a check that changing the predicted coefficient causes the directional effect.

At q* the simpler two-point derivative gave 0.0858–0.0866% mean near error. Using the fourth-order derivative alone on the original dynamics still left more than 0.41% near error. The remaining fluctuations in time were nearly unchanged by q. At q* the worst cycle of the last 2048 ticks had 0.0451–0.0659% near RMS error and 0.1734–0.2208% far RMS error. The mean profile overstates the accuracy available on a single cycle.

## Replay and scope

The counter-independent source does not test the coupling to counter-carrying excitations. This experiment only isolates a particular angular error in the response of the tuned wave. The exact arithmetic relation behind the additional links allows all four choices of weights.

Run sh replay.sh with Python 3 to verify the rational weights and recompute results from the recorded trajectories. The binary layout is the same as round 82 with one trajectory for each of the three nonzero choices of q. The idx field is twice q/q*. The control folder retains the last 256 cycles of the previous q=0 observations and their static prediction. If the full round 82 files are available, the reduction extracts the controls again. In a separate clean copy run sh inverse.sh with a C++17 compiler to regenerate the q* periodic prediction, and sh launch.sh with access to cloudml GPU 0 to regenerate the CUDA trajectories from scratch.
