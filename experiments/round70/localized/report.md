# A shaped second input still needs help in a localized packet

With one spatial phase pattern and no reference subtraction, the asymmetric write failed the 225-reading transfer test in every configuration. The primary filtered receiver recovered 121 of 225 products at k=2, including 40 of 144 nonzero products. The matched empty-field result was 85 of 225, with four nonzero successes. Supplying a separate measurement of the first input alone changed the outcome sharply. The direct k=2 receiver then recovered 221 of 225 on the carrier.

## Transfer from the extended geometry

We kept the localized R63/finite W wave and its 150 × 150 × 300 periodic domain, launch speed parameter 0.35 and five counter labels. At laboratory time 60 the first source B added 0.01 times a radius-ten truncated Gaussian times cos(2π(z−by)/5) to the current slice. Two ticks later A added 0.04 times the unperturbed carrier times cos(2π(ax/5+ky/25)) to the current and preceding slices, using the corresponding independent carrier value on each. The blank received the very same increments. This requires the undisturbed reference field during preparation. A spatial phase ramp replaces an ensemble of separately prepared phase settings.

For each W position in a moving interval of radius five, the detector sums a cosine counter projection over 21 X positions. It samples nine Y lines y=5j for j from −4 to 4. The direct receiver takes the k/5 coefficient of the middle five lines. The filtered receiver uses all nine, binomial weights and removes constant, linear and quadratic trends before demodulation. Both square the complex coefficients before adding over W, then decode the nearest doubled product phase. The 25 ordered pairs were each measured at nine times from +36 through +60 after A. Scores count repeated readings. The rectangular detector measures phase, with no whole-volume concentration test.

## How much does the first input obscure?

The direct receiver at both frequencies and the filtered k=1 receiver each recovered 81 of 225 on the primary carrier. All their correct answers were zeros. A constant zero estimate does equally well. The filtered k=2 result of 121 improved on the original R63 value of 105. For this filtered measurement the median root signal magnitude with B alone was 0.00535 compared with 0.02194 for both sources. In the direct k=2 measurement those medians were 0.03231 and 0.03462 respectively.

A diagnostic second run with B alone lets us subtract each of its lines before the same measurement. In that direct k=2 diagnostic all 25 cases passed at each of the first eight times. At +60 the four pairs with a=±1 and b=±2 modulo five returned zero. In total the receiver recovered 140 of 144 nonzero products. The blank recovered 24 of 144. The filtered k=2 version with subtraction recovered 96 nonzero products on the carrier. A reference measurement introduces a resource absent from the primary test.

Truncating A at radius ten gave 125/225 unassisted filtered k=2 and 221/225 assisted direct k=2. Shortening B to radius four while preserving the full matched A gave 81 and 185 respectively. The earlier two-impulse preparation gave 105 and 177. [All detector and blank counts](counts.md) are retained.

## Is the first operand itself needed for subtraction?

In a retrospective check the mean of the five separate B-only references gave the same 221/225 direct k=2 score without knowing which b was supplied. A fixed b=0 reference gave 213. Deliberately changing the reference to b+1 gave 223. These diagnostic scores indicate sensitivity to cancellation of a shared background. They provide no criterion for selecting a new reference on unseen trials.

Under the map (x,y,z) → (x,−y,−z), the graph and B pattern are invariant, and so are the undisturbed W wave and the cosine counter measurement. Consequently B alone gives equal readings at opposite Y positions. A second reflection (x,y,z) → (−x,y,−z) maps b to −b, leaving the symmetric X aperture unchanged. Both identities held within 1.61 × 10⁻¹⁴. Odd differences in Y can therefore remove the first-input contribution exactly in this geometry. Preserving two components of the desired phase under that operation is a separate encoding problem.

## Replay

The baseline reproduced all 990 R63 observation lines exactly. Run sh replay.sh with the R63/finite archive present or sh replay.sh --gpu for fresh measurements on the authorized cloudml GPU 0. Files 0 through 3 contain the original, primary matched, matched truncated and short-B runs respectively. Each record names blank flag, a (−1 for B alone), b, k and elapsed ticks, then nine lines per W position. The paired reference checks in controls.py were added after the primary results.
