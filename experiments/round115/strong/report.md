# Positive bond density in the localized twisted lattice

The [R114 bond law](../../round114/edges/report.md) avoids the sign ambiguity of the [saturated site interaction](../../round113/filtered/report.md). We tested the original localized upper carrier on the five-counter graph, with q=.16, amplitude 70, δ=.2, κ=.20890894205034952, R=1, γ=0 or ±.001 and periodic boundaries. There is no damping or sustained external source. [Protocol](protocol.md) and [replay](replay.md).

## What the sign guarantee means

Use w=Qu, S=TPu, P the counter mean, L the positive weighted graph Laplacian, Q=I−P and T=I−L/[12(1+κ)]. With cᵢⱼ the symmetric weights, assign

    Mᵢ = ½ Σⱼ cᵢⱼ(wᵢ−wⱼ)²,      b(s)=s/√(1+s²).
    ΔV = −γ Σᵢ b(Sᵢ) Mᵢ.

The neutral acceleration is γ T P(b′M). Every matrix entry of T and P is nonnegative, so at each site the direct force has the sign of γ or is zero. Both operators preserve sums, b′>0 and Σ M=⟨w,Lw⟩. If every edge difference vanished, connectedness would make w a constant. Indeed X and Y generate a unit counter shift by commuting around a square, and ordinary X,Y,W moves connect the visible positions. A constant in Q must vanish. Thus the integrated direct force is strictly signed at any finite nonzero charged state. The charged acceleration is γ times Q applied to Σⱼ cᵢⱼ(bᵢ+bⱼ)(wᵢ−wⱼ). A scalar directional derivative audit on three mixed states gives maximum error 2.28×10⁻¹⁰ normalized by max(1,|finite difference|).

Each edge's charged stiffness factor is 1−γ(bᵢ+bⱼ)∈[.998,1.002]. A lower bound on charged spatial energy limits the response to uniform neutral offsets. For any differentiable reciprocal spatial energy E(s,w) with a lower bound at fixed w, the integrated added force J=−∂E/∂s cannot have a strictly positive floor on the whole ray s≥0. For the bond model the **total area** under this response over all uniform offsets is exactly 2γ⟨w,Lw⟩ even on a nonuniform background. [Proof and numerical check](bound.md). Neither this theorem nor positivity of the direct force determines the sign of the evolved neutral displacement.

## Width and size controls

The 120²×240 stress test reached tick 1,600 with either sign and peak below 175. Its 24-unit transverse span is smaller than the 38-unit diagnostic diameter. The 320²×640 grid can fit the apertures tested. At tick 1,600 all six signed runs were within .10 of their zero controls in projected core and amplitude, and within 15% in both widths. Peak |u| stayed below 184. Initial sources agreed with their site-model counterparts within 1.4×10⁻¹⁵ relative. In the zero-control reruns all shared shape metrics in the two implementations agreed exactly on all 313 sampled ticks. Their weighted densities can differ even for γ=0 because the two diagnostics evaluate different candidate sources. The table uses positive γ. Negative γ gives the same core ratios to five decimal places.

| Width | Core, zero | Core, bond | Core, site | Transverse ratio, bond | Axial ratio, bond | Last-quarter v, bond |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | .57843 | .56983 | .56979 | 2.125 | 1.778 | −.20577 |
| 9.5 | .93488 | .93161 | .93163 | 1.004 | 1.029 | −.20395 |
| 12 | .94070 | .93778 | .93782 | .888 | .953 | −.20467 |

Core refers to signed projected action in the moving cylinder relative to the initial volume total. Radius and half-length both equal twice the launch width. The ratios use RMS distance weighted by counter variance and normalized to launch. The small core for width 6 also appears at zero coupling. The coupling did little to rescue the narrow launch.

At width 9.5 the first 128 ticks of tangent-projected direct forcing contributed 5.27% of the value from replacing b′ by one on the same trajectory. The positive source can be strongly attenuated even when the moving core resembles the undriven reference. The [all-tick reversal experiment](reversal/report.md) measures why the displacement can even have the opposite sign.

## Full horizon and concentration outside the aperture

On 500²×1000×5, both signs reached 7,232 updates, T=1,446.4, and met the predeclared trajectory tests. Minimum core ratios over the sampled last quarter were .781924 at either sign and minimum central amplitudes .85894 and .85944. The endpoint projected action ratio was .96703 volume-wide. Final transverse and axial widths were 1.54788 and 2.56049 times launch, close to the 1.6 and 2.6 limits. The last-quarter velocity was −.171188, versus −.171100 uncoupled and −.211123 at launch. The neutral mean ended near ±1.09127. The minimum measured weighted density before multiplying by γ over both nonzero full trajectories was .06646.

The bond and saturated site cases differ in endpoint core ratio by at most .000015, amplitude ratio by at most .000043, and widths by less than .021% relative. By comparison the bond runs lost 3.46 percentage points of core relative to zero coupling, and the two widths increased 12.38% and 11.43%. A numerical agreement on these launches does not imply equivalent interactions. The direct force sign guarantee distinguishes the models on other states.

A separate [post hoc aperture check](aperture.py) uses nonnegative counter variance weights rather than signed action. Normalize the weights at each time to sum to one. Let p and q be the fractions inside concentric moving cylinders with radius and half-length a=9.5 and 2a. At the endpoint both signs give p=.42949 and q=.80255. The contribution to the axial second moment from inside the outer cylinder cannot exceed a²[p+4(q−p)] ≈173.44. The measured axial second moment is 295.85. Hence the 19.75% outside the cylinder contributes **at least 41.37% of the axial second moment**, with exterior axial RMS at least 24.89. The diagnostics are therefore sensitive to distant low-density tails. This is a deterministic bound, independent of any fitted packet profile.

## Additional volume check

The [separately frozen size forecast](size.md) **failed for axial width at both signs**. From 500²×1000 to 540²×1360 at tick 1,600 the normalized axial RMS rose 6.49%, exceeding the 5% tolerance. The core changed by .00021, central amplitude by at most .00057, transverse RMS by .051% and velocity by .104%, within the other thresholds. Both larger runs retained .93242 core. The positive mean was −.182 there, −.509 in the primary volume and +1.460 in the smaller one. The sign of the added force remains certain. The sign of the observed mean is strongly volume dependent.

For scale, the positive launch axial second moment rose from 50.19 to 56.91. Taking both normalized axial distance distributions as measures on [0,136], the change in expectation of a function between 0 and 136² cannot exceed 136² times their total variation distance. This yields only a .000363 lower bound on that distance from the moment alone. The actual difference may be much larger. The positive counter variance fraction within the cylinder changed by only .000192. Comparing a small number of moments does not determine the spatial distribution.

The larger-volume result covers the early horizon only. The final 500²×1000 packet traveled more than one axial period and all simulations have periodic boundaries. Neither the narrow long-run width margin nor the early volume test establishes stable confinement on an unbounded lattice. The [next model](../../round129/active/report.md) also changes the onsite law, the participating modes and the interaction bonds. This strong launch exceeds its affine regime.
