# A local measurement of the counter commutator

**A single localized disturbance detects the multiplication rule in four updates of the full nonlinear model.** The signature is a weighted sum over closed rectangles, with the product of the signed side lengths setting the counter shift modulo five. With the counter shift disabled the signal vanishes. This is a test of a consequence of the specified transformation law. The law itself was chosen.

## Readout without a spectrum

In an initially neutral field, add A times the vector (2,−½,−½,−½,−½) at one spatial site in both initial slices. At that same site read

    D(t) = [q₁(t) + q₄(t) − q₂(t) − q₃(t)] / (√5 A).

The vector is the sum of two real counter cosines. D is the difference of their normalized returns. No observer has to measure a frequency, perform an integral over space or compare separate runs. This measurement requires access to the counter values at the same site. The calculation does not provide an embedded observer or a mechanism for resetting the pulse.

## Why four?

The counter mean and the two charged cosines evolve together. The charged part obeys a linear recurrence conditional on the actual neutral history, even when it changes that history by a finite amount. This follows because the filter and the common source correction act on the counter mean. The charged force on an edge is scalar times a translated counter difference. For the three signed lengths the weights are

    w₁ = K[1−.8γ(bᵢ+bⱼ)],   w₄ = −.2Kγ(bᵢ+bⱼ),   w₅ = H,
    bᵢ = Sᵢ/√(1+Sᵢ²),   K = K₀/d²,   H = 1+K₀−K.

The terms with a previous slice or on-site factor add no new spatial hops. In fewer than four hops each closed path has zero signed area. Even a three-hop 1+4−5 return is collinear. On tick 4 the only paths with a nontrivial counter shift are ordered rectangles in XY. A rectangle with sides j,k shifts the counter by ±jk. If either is ±5 it vanishes modulo five. For j,k in {±1,±4} it is ±1 modulo five and contributes cos(2π/5)−cos(4π/5)=√5/2. Consequently

    D(1)=D(2)=D(3)=0,
    D(4) = (√5/2) h⁸ Σ_{32 ordered rectangles} ∏_{t=0}³ w(edge_t,t).

Here h=.2. The time order matters because the neutral field evolves. The formula applies to neutral launches plus the localized packet, with no other initial charged component. A second charged source could reach the readout independently. The side must exceed twenty cells to exclude winding returns within four hops.

## Direct verification

We propagated all five real components on 25³ and 45³ lattices and independently accumulated the ordered products on the measured neutral history. The 35 trials included uniform, vacuum and varying neutral profiles, unequal cosine amplitudes, a removed counter twist, three resolutions and both weak and finite pulses. For unequal amplitudes each cosine projection was separately normalized.

* The first-return prediction 1+h²[f₀−Σwₑ] agreed within 2.89×10⁻¹⁵ for each normalized sector. Through tick three the largest difference was 1.73×10⁻¹⁵.
* The largest absolute error at tick four was 1.76×10⁻¹⁵. Omitting the length-four rectangles raised it to 3.74×10⁻¹⁴. The latter still passes the original 10⁻¹³ tolerance. At γ=.032, d=1 and bias +.05 the unit-only error with A=.1 was 3.57×10⁻¹⁴, compared with 1.32×10⁻¹⁶ for all rectangles.
* The untwisted control stayed within 6.67×10⁻¹⁶ at tick five. At the larger size the two repeated tick-four values moved by at most 2.23×10⁻¹⁶.
* At γ=0 the exact result 4√5 h⁸ K⁴ gives 4.36127×10⁻⁸, 1.70362×10⁻¹⁰ and 6.64727×10⁻¹² as d increases from one to three. The observed values were 4.36127×10⁻⁸, 1.70362×10⁻¹⁰ and 6.64735×10⁻¹². The first possible detection stays at the same update, but its amplitude falls as d⁻⁸. Four microscopic updates correspond to a shrinking macroscopic interval. A fixed receiver threshold therefore need not detect a common elapsed time.

Run `sh replay.sh` here with Python 3. To reacquire in a separate copy run `sh run.sh` with Clang and C++17, then `python3 score.py`. Raw floating-point last digits may vary.
