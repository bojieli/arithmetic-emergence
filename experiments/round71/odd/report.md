# Exact suppression of a single input does not guarantee multiplication

Taking a difference between symmetric detector lines removed every measurable response to either input alone. With both inputs present, the new receiver decoded just 60 of 225 readings for the original impulse and 97 for the wave-shaped input. The error cannot be repaired by adjusting independent real channel gains alone.

## Why the symmetry works

In this graph a forward Y step increments the counter z by x modulo five. Reflecting y and z together exchanges forward and reverse Y steps while preserving the graph. The initial W wave is independent of z and symmetric in y. The first input B is proportional to cos(2π(z−by)/5), which is also invariant. The ordinary field evolution respects the reflection. Because the cosine counter projection is unchanged by z reversal, the projected B-only signal on opposite Y lines must agree.

A alone is independent of z. With no counter content initially, every counter value stays equal and the first cosine harmonic vanishes. The two arguments hold on both the moving packet and the empty background. In the simulations all 90 B-only records and 270 A-only records per preparation were below the receiver threshold. The largest root signal magnitudes were 1.08 × 10⁻¹⁴ and 1.02 × 10⁻¹⁵ or less respectively, compared with the 10⁻¹² root threshold. B-only line values reproduced the R70 archive exactly.

## Encoding and readout

We used the localized R63 W wave on a 150 × 150 × 300 periodic base with five labels, speed parameter 0.35. A Gaussian B pulse of amplitude 0.01 was truncated at radius ten. Two ticks later the A input at θ = 2πax/5 + δ used the pattern

    cos(θ) sin(2πy/25) + sin(θ) sin(4πy/25).

We used either a one-slice Gaussian impulse or the matched R70 preparation adding 0.04 times each of two undisturbed wave slices. The blank received the same increment. The primary offset δ was zero. The fixed alternatives ±π/4 were tested independently without pooling. No second history or B-only reference was used for decoding.

Let Lⱼ be the cosine counter projection at y=5j summed over the 21 X positions from −10 through 10 at a fixed W coordinate. For j=1,2 set dⱼ=(Lⱼ−L₋ⱼ)/2. Form cᵣ=(4/5)Σⱼ dⱼ sin(2πrj/5) for r=1,2. The two sine vectors are orthogonal on these lines. With this normalization a pure synthesis sampled directly would give the original coefficients. The actual instrument samples the evolved field. It forms

    Q = exp(−2iδ) Σ_W (c₁+i c₂)²

over W positions within five length units of the independent moving center. Divide the nearest residue phase index by two modulo five. The 25 input pairs were sampled at nine times from +36 through +60 after A. Repeated readings of each trajectory are dependent. This rectangular test does not measure spatial confinement.

## What failed

At zero offset the impulse gave 54/144 nonzero products, 6/81 zero products and 60/225 total. The matched write gave 46/144 nonzero products, 51/81 zero products and 97/225 total. Corresponding blank totals were 65 and 54. All two-input amplitudes exceeded threshold. Neither primary preparation recovered any pair correctly at all nine times.

For a=0 and zero offset the second sine component of the source vanishes identically. Nevertheless its measured root-mean-square channel norm was 0.0300 against 0.0733 for the first channel on the impulse runs, and 0.0273 against 0.0763 on the matched runs. These figures aggregate squared channel norms over W, then average over all b and observation times before taking the square root. The measured channels mix during propagation and spatial sampling.

The shifted preparations also failed. At offsets −π/4 and +π/4 the impulse gave 82 and 66 total successes. The matched preparation gave 94 and 74. See [all counts](counts.md).

## Why separate gain correction is insufficient

A retrospective diagnostic applies to zero offset. With nonzero real gains g₁ and g₂ the imaginary part of Q becomes 2g₁g₂ Σ_W c₁c₂. Its sign can only be preserved everywhere or reversed everywhere. Every nonzero doubled product phase requires a particular sign of that imaginary part away from ties. For the impulse, 78 of 144 nonzero observations had the required sign and 66 the opposite sign. For matched A the corresponding counts were 68 and 76. None was ambiguous at a normalized tolerance of 10⁻¹⁰.

Therefore even an ideal choice of two fixed nonzero real gains could recover at most 78 nonzero products for the impulse or 76 for matched A. This rules out gain adjustment as a complete repair for these two instruments. It leaves alternative encodings, cross-channel transformations and other observables open.

## Replay

Run sh replay.sh with R70/localized available. To regenerate on the authorized CUDA host run sh replay.sh --gpu. The source derives from R70, with GPU 0 used for both runs. Files 0.txt and 1.txt contain impulse and matched observations. Their fourth field is the signed offset in units of π/4. Negative a or b marks the corresponding input as absent. Nine transverse projections follow for each W coordinate. results.json records all amplitudes, phases, control checks and scores. signs.json contains the post hoc sign test.

[Reflection limits](reflection.md) give a separate proof of the sign ambiguity for pure spatial parities and quantify how often the mixed preparation breaks it in the required direction.
