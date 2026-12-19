# A moving arithmetic clock tests two nonlinear interactions

At .8 times the limiting speed, the revised field returned all 25 ordinary products from a clock phase measured at a prescribed proper time of 3.2. Five reversed twists and two reversed velocities also produced the expected labels. All 16 controls were silent. This is a direct microscopic calculation with one extended moving preparation. The input and detector require an external reference. The clock is not a bound particle.

## Construction

Keep every axial site W; reduce x,y and the counter z to period five in the deviation. Use the [R129 law](../../round129/joint/report.md), sixth-power neutral potential and two alternatives for the spatial difference energy. The original uses the one- and five-link energies. The revision uses 4/5 of the one-link and 1/5 of the fourth-link energy with the weak coefficient K. The free propagation operator retains the original one and five links in both cases. The fourth step in x,y equals the inverse unit step on this tile. Along the extended axis the difference matters.

For initialization, compute the limiting homogeneous history F of the 625 components in [R122](../../round122/ode/report.md) with a rotating second harmonic ψ from [R125](../../round125/joint/report.md). Use F(0)=A+B+.1 Re ψ, F′(0)=.1 Ω Im ψ for the two first-harmonic inputs A,B and the free rest frequency Ω of the clock. On the microscopic grid the internal axial index is W modulo five. The physical axial position is X=.2ε W. For a boost β=v/c set

    τ = Γ(t−βX/c),  Γ=(1−β²)^(−1/2),  c²=H(1+κ₀)(1+η²)/2.
    g = (1,η,η,1),  η=1+.04 f′(A_background), H=mean[1/(gₙ gₙ₊₁)].

Use the normalized deviation u with physical value εgₙu. Its current value is F(τ) at t=0, and the centered initial momentum is ΓF′(τ)/H. The first kick uses half a time step of the actual microscopic acceleration to convert centered momentum to the next half tick. This specifies the equivalent two input slices. Subsequent kicks and drifts are the exact transformed recurrence at critical tuning. No advance knowledge of an operand is used by the receiver. **The initializer uses the entire interacting history with both operands.** It places existing interactions at nonzero X on the lab initial slice. This tests how an already prepared calculation transforms. It is not an independent two-sender launch experiment.

No axial data wrap around. We start with enough positions for the entire backwards influence region and discard the outside after each tick. The dependency radii are 14 and 15 sites from the two five-step filters and the longest link in the interaction. The largest monitored physical deviation in the main survey was .05135 in units of a unit validity bound. The final slice is decoded immediately and is not included in that running peak. An independent implementation using the original untransformed recurrence and periodic boundary outside the influence region agreed within 2.52×10⁻¹⁵ in the central 221 slices through the final checkpoint for the two tested laws at d=4. It used common slices 0 and 1.

At t=Γ times the chosen proper time, at X=vt, reconstruct each internal component by 20-point interpolation on its own W residue. Project on the known clock mode and extract the first harmonic of its relative phase along the five internal W values. Decode the neutral harmonic and clock harmonic separately as in R125, requiring magnitude above 10⁻¹². Reducing interpolation order to 12 changed the clock harmonic by less than 3×10⁻¹⁶ in the main survey. Halving the initialization and reference integration steps changed the selected d=8 clock harmonic by less than 8×10⁻¹⁷.

## What the product label hides

In the main survey over d=1/ε equal to 4,8,16,32, the two tested pairs were (2,1) and (2,2). Some scales include negative velocity and zero twist. All 36 active records returned the neutral product by proper time .8 and both signals by 3.2. The six disabled controls stayed silent. At .8 the revised clock phase returned no active labels. The four early successes were on the original law.

At β=.6 and d=32 the relative complex errors |Z_moving/Z_reference−1| of the neutral harmonic at 3.2 were 1.04947 and .60669 for the original law. With the revised interaction the errors were .001908 and .002574. Both laws still yielded the right integers. The reference is the rest *limiting* history. The rest finite-grid errors at this scale were below .000030. The moving carrier phase error for the revised law fell from .00605 radians at d=4 to .000092 at d=32. Signs, precision and complex amplitude matter even if a discrete label passes.

A subsequent holdout used d=12 and β=.8, with all 25 ordinary pairs, including five overlapping launches for b=0. All target labels were present at 3.2 and every clock reading at .8 was blank. The two tested complex errors at the later time were .01539 and .01735. Reversing velocity and averaging the two complex measurements reduced them to .00077 and .01357. The remaining error is larger for the weaker second combination. No interpolation of the readings in time was needed. The assigned proper time is part of the test.

## Reproduction

Run sh replay.sh on the reference system. The ODE helper tile.inc is the first part of R122/ode/solve.cpp. The second implementation in check.py uses R129/joint/joint.cpp. The printed omission targets in holdout.log come from the earlier fixed-pair reporter before the omission mask is applied. holdout.json stores the correct null targets and analyze.py scores them.
