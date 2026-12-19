# What phase information is required for multiplication?

There are three different observation models. A receiver that measures only the clock projection and the transverse mean in a single transmission faces an exact non-identifiability problem with unknown launch phases. A receiver that also measures two local harmonics of the first counter mode already has an internal phase reference in R143. A clock-only receiver can instead use two transmissions if the relative phase is repeatable. All three models require specifying the measurement geometry, the timing, and the arithmetic decoder.

## Why a single clock record is ambiguous

Use δ=2π/5 and unit twist on the periodic transverse tile. A is launched on x=a,y=0 with counter dependence cos(δz+α). B is launched on y=b uniformly in x with dependence cos(δ(z+w)+β). The second-mode clock is proportional to a y-dependent amplitude times exp(2iδ(z−xy)). All statements here apply to both the initial displacement and canonical momentum.

For any s modulo five, permute sites by
\[
 (x,y,w,z)\mapsto(x+s,y,w,z+sy).
\]
A y step originally adds x to z. After this map it adds x+s, exactly the new value of x. The x and axial moves also commute with the map. Counter averaging, the graph operators, the scalar interaction and the step schedule respect this permutation. The clock template is unchanged because z+sy−(x+s)y=z−xy. The A column moves to a+s, and the B phase in the new coordinates is β−δsb.

Let Y contain the entire axial record of the transversely averaged counter mean and the projection on that clock template. Then
\[
 Y_{a,b}(α,β)=Y_{a+s,b}(α,β−δsb)=Y_{0,b}(α,β+δab).
\]
This is exact for the ideal clean initial conditions. It also holds in distribution for noise invariant under the site permutation. In particular, if β is independently uniform, the conditional distribution of Y given b and α is identical for each a. For b≠0 and uniform a, even an observer with all times and all axial samples has at most 1/5 probability of identifying the product. Fresh independent uniform β in each repeat preserves this ambiguity for the reflected pair below. These conclusions concern Y. An observer retaining transverse coordinates or the first counter mode has other information.

The clean numerical check compared (2,2) with (3,2), adjusting β by −2δ. The products are 4 and 1. Over 31 snapshots on 73 axial sites, maximum differences were 2.78×10⁻¹⁶ in the complex clock projection and 8.07×10⁻¹⁷ in the mean. The first-mode projection differed by up to .379.

## Why the original detector can remove unknown phase

In one snapshot let I be the first axial Fourier coefficient of projected clock intensity divided by weighted intensity. Let V be the corresponding harmonic of the transverse mean. The detector also measures A₀ and B₁, the zeroth and first axial coefficients of the transversely averaged first counter mode. Write Z for either I or V. At the encounter the leading coherent cross term has phase
\[
 \arg Z\simeq β-α+δab+\theta_b\quad(\bmod\ \pi).
\]
The offset includes propagation and window effects. The exact permutation above explains the combination β+δab. A single harmonic response to that combination and a small residual phase after calibration are empirical properties of this preparation. The permutation alone does not prove either one.

The R143 rule takes
\[
 3\operatorname{round}\!\left(2[\arg Z+\arg A_0-\arg B_1]/δ\right)\pmod 5 .
\]
The reference bins track α and β, including propagation. Their phase difference cancels the leading interference phase. A change of axial Fourier origin rotates Z and B₁ together, and a common rotation of the first counter mode rotates A₀ and B₁ together. Both cancel exactly in the formula. Independent launch rotations require the bins to continue to isolate the two source contributions. Leakage or a vanishing reference can defeat this. The original code does not need supplied numerical α and β, but it does require access to a field beyond the clock. It takes only measured phase differences and a fixed finite-alphabet quantizer. It does not feed estimated integers a and b into a multiplication algorithm.

## A two-transmission clock-only scheme

A sends its column a on the first use and the reflected column −a on the second. This is a fixed reflection of A's own address. B sends the same row b both times. The relative sender phase β−α must be stable, with matched windows, axial origin and timing and the same receiver preparation. Reinitialize the simulation between transmissions. The two measurements are independent uses of the same channel. A physical device reusing one lattice without reset was not tested.

Use Z₊ and Z₋ from the two clock intensity harmonics. Decode
\[
 \hat p=4\operatorname{round}\!\left(2[\arg Z_+ - \arg Z_-]/δ\right)\pmod5.
\]
The leading phase difference is 2δab. Doubling removes a possible sign and gives 4ab in fifth-turn units. Multiplication by 4 implements the fixed inverse of 4 modulo five. One can use phase subtraction and a lookup, with no variable integer multiplication at the decoder. The same comparison also applies to the mean field. The decoder uses storage and a second transmission in exchange for eliminating observation of the local first mode.

If the repeat changes β−α by ε and the two propagation errors differ by e, the nearest-bin answer is guaranteed whenever |e−ε|<δ/4, up to integer multiples of π. The ideal tolerance is about .314 radians. A common shift in both source phases leaves the relative phase unchanged. Independent oscillator drift need not. Deliberately changing β by δ in the reflected transmission changes the two-transmission product from 4 to 1. The original local references still recover each individual value in that example.

## Experiment and resources

The underlying R143 scalar update uses d=8, axial period 120, unit twist, receiver radius 19.5 and sender amplitudes 3. The primary R146 law has γ=.032, fresh independent pseudorandom physical displacement errors ±10⁻¹¹ and an intensity contrast threshold 1.024×10⁻⁹. The clean γ=.001 cases use 10⁻¹². Disabled noisy controls use the stronger gate. For the mean use amplitude threshold 10⁻¹². The local reference amplitudes must exceed 10⁻⁶. Both transmissions in the reflected protocol must clear their channel's threshold.

This isolates phase identifiability using the R149 fixed observation at T=29.4 and X=0. We take one aperture, eighteen centered five-site averages with axial support ±.9. Transverse projection is over all 125 values in each slice. Under nominal axial speed 1.099509 even instantaneous slice processing requires until at least 30.219 to collect the aperture at the origin. No claim about the earlier delayed tracker, trigger-time selection, receiver enclosure or autonomous measurement follows from this fixed-time diagnostic.

## Results

The 30 primary noisy launches cover 25 ordered pairs plus a second transmission for each a=0 case. Each sender uses a deterministic pseudorandom phase chosen separately, with one A phase per reflection orbit and one B phase per row. The decoder has no access to those phase tables. This finite design does not sample every possible relative phase.

* The raw clock and raw mean each give 4/30 correct. Adding the two measured local reference phases gives 30/30 on each channel. The weakest clock contrast is 2.79 times threshold. The smallest reference magnitude is 9.09×10⁻⁵. The largest local clock phase discrepancy after doubling is .0285 fifth-turn bins against a .5-bin decision boundary.
* The reflected clock-only comparison and the corresponding mean-only comparison each recover 15/15 pair groups. These are three groups for each b. Reversing a group determines the opposite product algebraically, so there are 15 separate comparisons. The largest doubled clock discrepancy is .0375 bins.
* The two disabled launches and six single or double omissions all abstain, individually and as four paired tests. Their largest clock contrast is .0533 times threshold. An additional +.817 radians common drift on the second transmission preserves the answer 4. The deliberate relative drift gives the erroneous 1 described above.
* Under clean γ=.001 the stable reflected pair also returns 4. Feeding the symmetry-equivalent histories into the paired rule gives zero, as expected because the required phase stability has been deliberately violated.

The data show that reference information can be measured in the participating fields or supplied through a repeated preparation. Neither result demonstrates an autonomous multiplier. The detector uses a prescribed Fourier basis, spatial correspondence, finite-alphabet decoding and timing. The experiment concerns multiplication modulo five alone.

## Replay

Run `sh replay.sh scores` for archived scoring and `sh replay.sh` to regenerate 44 sequential scalar simulations. The source generator reads R149/rejection and R145/disorder and uses the R143/delivery header. The manifest checks exact reproduction on the current machine. Files j0 through j29 form the primary panel, j30 through j34 are initial controls, j35 is the relative phase drift, j36 through j38 the clean check, j39 through j41 complete omission pairs, and j42 and j43 test common drift. The initial protocol and extension are recorded separately. Code 5 denotes abstention. Each result triple gives decoded label, amplitude relative to gate, and doubled phase error measured in fifth turns. An invalid reference gate also suppresses that local channel.
