# Three measured lines forecast the mean clock shift in a generated field

At 104 held-out settings, a first-order calculation using the field history along three intersecting lines predicts mean fractional clock shifts within .00542% relative. A single line already predicts the sign and magnitude within .573%. The result attributes a measurable portion of the clock response to propagation away from the receiver. Obtaining the underlying field histories from a local measurement remains a separate problem.

## What the clock measures

The R216 charged source evolves to time 56. At that time the charge is removed on both slices while preserving the generated neutral field. Two infinitesimal, spatially extended charged harmonics are then launched separately in five translations each. The receiver projects both final slices onto the incident mode over a 5×5 cell after four time units. For vacuum predecessor ratio l and projected final field pair (q,z), the positive-frequency component is (z−l* q)/(l−l*). Divide its additional phase by minus the elapsed vacuum phase. A negative result means that the clock accumulated fewer cycles than in vacuum. The target is the mean over the five translations. These tests use ideal repeat preparations and source removal.

The measured field p=⟨γS/√(1+S²)⟩ forces the first-order change y in the projected clock mode. For free clock qₜ, free on-site coefficient fₜ, spatial eigenvalue λ, and positive Laplacian D on a measured line, solve from zero initial perturbation

    yₜ₊₁ = [2+.04(fₜ−λ−D)] yₜ − yₜ₋₁ + .08 λ qₜ pₜ.

Project the result using the linearized phase. Let F(D) denote the forecast at the receiver. The three-line forecast is F(Dₓ)+F(Dᵧ)+F(Dw)−2F(0), with the stencils specified in protocol.md. This discards mixed spatial derivatives. Its residual includes nonlinear response and any mismatch of the sampled transverse projection.

## Accuracy and limits

Each box has 26 held-out means. All were negative, with magnitudes .695 to 1.900 times 10⁻⁶ across the four boxes. Vacuum nulls were below 7.83×10⁻¹⁵ in magnitude. Individual translations span up to .837% of their mean magnitude. The three-line bound concerns means and cannot be assigned to an individual clock.

For side lengths 104 and 120 at d=1, the axial RMS errors were 5.38 and 5.36 times 10⁻⁹. Adding both transverse corrections reduced these to 3.47 and 3.20 times 10⁻¹¹. At d=2, the corresponding errors were 4.27 and 4.23 times 10⁻⁹, reduced to 1.80 and 1.65 times 10⁻¹¹. A weighted scalar average alone had errors of 5.77 to 6.53 times 10⁻⁹. Thus the 5% acceptance criterion is too weak to distinguish these explanations. The RMS comparison is informative.

Prediction conditional on measured histories remains accurate even where the histories themselves differ markedly. Changing side 104 to 120 at d=2 changes a held-out mean by up to .000070% at W=6, .099% at W=18, 4.31% at W=30 and 14.14% at W=36, relative to the larger box. Refining at fixed side changes some means by 28.82% relative to the finer setting. These are sizable finite-size and spacing effects on the generated environment. The tests neither establish an infinite-volume clock shift nor remove the need for nonlocal information.

Run sh replay.sh and python3 summary.py to regenerate the phase scores and comparisons with standard Python 3. The order of the four archived keys is small (104,1), wide (120,1), middle (104,2), fine (120,2).
