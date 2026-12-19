# Does the extra energy coupling preserve multiplication?

**At γ=0.001 the existing detector still reads every tested product at tick two.** The additional interaction changes one of the two measured Fourier coefficients in a predictable direction. It also permits propagation over two edges in one tick on a patterned background. The two observations concern different features of the dynamics. The operand supports used here prevent an earlier nonlinear encounter.

## One modified rule

Start with the original periodic alternating state from [the two-write calculation](../../round90/jointcollision/report.md). The amplitude is 84.79318771573914 times (−1)^(x+y+w) on both slices, with no drive. Let L denote the positive spatial Laplacian, κ=0.20890894205034952 the short-link weight and one the fifth-step weight. The squared step is τ=0.04. P averages over five counters at each visible site. The field component v=(I−P)u has mean zero over the counter. Let C=12(1+κ), T=I−L/C and S=TPu. Add the potential

    −γ Σᵢ Sᵢ vᵢ (Lv)ᵢ.

The acceleration added to the centered update is

    γ [ TP(v ⋅ Lv) + S ⋅ Lv + L(S ⋅ v) ].

Dots indicate pointwise products. Variation of S gives the first term. Varying each v gives the other two. P commutes with L, and multiplication by a counter-uniform S preserves the zero-mean subspace. Those last two accelerations thus have exactly zero counter average. All three terms are present in the numerical evolution. The undisturbed checker has S=0 and v=0. The potential starts at third order in perturbations, so the linearization at the pure checker is unchanged. This statement does not extend to general backgrounds.

## How far does one step reach?

Computing the full acceleration requires at most two original edges in visible space and may use all counters on a visible site. To show the two-edge range is attained, place a unit counter cosine at y=5 and add an impulse at y=0 at the same x and w. Both fifth steps preserve the counter. At y=10, z=0 the extra displacement after one step is −τγ/C for an impulse constant over the counters and −τγ/(2C) for the same unit cosine as the intermediate pattern. The first comes from L(S ⋅ v), the second from TP(v ⋅ Lv). At γ=.001 the measured changes were −2.7573072 × 10⁻⁶ and −1.3786536 × 10⁻⁶. Nothing changed beyond ten y sites in the test. This control used a simple patterned state with no carrier. The interaction allows a two-edge signal even though a wave on the empty checker sees a one-edge linear stencil.

## Why the first product still arrives on the second tick

Use visible periods M,M,5N with M=100 and N a multiple of twelve. A positive short Y step advances z by qx. Write θ=2πw/(5N) and δ=2π/5. A and B are added on the current slice only.

* A writes e cos(4θ+δz) at x≡a modulo five, y=12.
* B writes e cos(3θ+2δz) at all x and y=12+d. For b from zero through four, d takes the values 10,6,2,−2,−6. Each d is congruent to b modulo five.

The two writers have no access to each other's label. Their y separation is exactly two edges. At preparation v is just the sum of the two writes and S=0. The first extra term depends on products between sites no farther apart than one edge *before* the final T operation. No such product includes both inputs. At the first update the neutral signal spreads and the charged component evolves exactly as at γ=0. The two operands have no joint contribution yet. A-only and B-only neutral signals respectively have periods N/4 and N/3 under axial translation and a counter relabeling, supplemented if needed by an x shift of five to restore checker parity. These symmetries survive the new potential. The two target bins are absent in either solo experiment after transverse summation. Therefore the earliest joint reading is tick two.

The receiver sums the counter mean over x,y and computes Z₁ and Z₂, twice the complex Fourier coefficients with negative exponent on N adjacent w samples. On the first tick where both magnitudes exceed 10⁻¹⁰ it returns three times the nearest fifth-turn of arg(−Z₁² conjugate(Z₂)), modulo five. We tested ticks zero through two. A record without an event by tick two is a blank for this test. We measured both individual harmonics at early times. The protocol requires known wavelengths, orientation, aligned phases and a global sum. Causality here concerns the first available field signal. It includes no time cost for transporting measurements to one receiver.

## How the angle changes

Let zₚ=exp(2πi qab/5), U=84.79318771573914 and V the absolute alternating amplitude at tick one, about 35.21. Let kᵣ be κ for r=±1 and one for r=±5. Sum over all ordered steps r and d−r in this set. The unmodified leading signal at zero origin has Z₁=−H zₚ⁻² and Z₂=−H zₚ⁴, where

    H = (M/5) τ⁴ e³ Σ kᵣ² k_{d−r} / (40 V²).

The extra neutral acceleration involves v ⋅ Lv at tick one. Both incoming linear waves have different counter frequencies, so their product has zero counter mean. Their nonlinear distortions at their original columns can mix with the other wave's front on an adjacent site. In particular, the quadratic distortion from the original logarithmic force changes sign under x→x+5 and cancels upon summation. The cubic distortion of B supplies a third harmonic of amplitude −τe³/(120 U²). Its counter frequency is six, equivalent to one. Combining it with the conjugate linear A wave gives axial index 3×3−4=5 and phase qab in fifths of a turn. The corresponding A third harmonic with B cannot enter the two observed bins. Both orientations of the edge enter v ⋅ Lv. Their factor two cancels the factor one half in the cosine product. The output filter T multiplies the first Fourier coefficient by 1−λ₁/C.

The resulting leading prediction is

    Z₁ ≈ −H zₚ⁻² + G zₚ,      Z₂ ≈ −H zₚ⁴,
    λ₁ = 4κ sin²(π/N) + 4 sin²(5π/N),
    G = (M/5) γ τ³ e⁴ (1−λ₁/C) Σ kᵣ k_{d−r} / (120 U²).

The first update also changes the neutral background at contact. This can modify the later on-site response. The prediction neglects these and higher Taylor terms and retains the unchanged carrier in H. It approximates the complete Fourier coefficients. The tests separately saved the explicit second-frame extra acceleration, making it possible to check G directly.

## Observations and controls

At e=10, γ=.001 we tested N=12,24,36,60 and q=1,−1,0. All 300 active cases first read at tick two and all 132 omissions stayed silent. The corresponding 49,500 active windows and 21,780 omission windows count repeated translated readings of the same records. The earliest two frames had no individual harmonic larger than 1.44 × 10⁻¹⁴. The weakest active harmonic exceeded 8.77 × 10⁻⁹. Reversing q negated the products. At zero twist every active response decoded zero.

The largest angle error against the ideal arithmetic was 0.13165 radians. The prediction including G missed the actual angle by less than 0.000701 radians. The direct extra term in the first coefficient agreed with G zₚ within 0.526% relative. Its counterpart at the second coefficient was smaller than 2.88 × 10⁻⁷ H. These tests show a measurable feedback on the arithmetic detector.

At N=24 and q=1, the original γ=0 control passed all 25 cases. At γ=.001, amplitude .25 gave 25 blanks. Amplitudes 2.5, 20 and 40 passed all products. At amplitude 60 four products failed. A sign reversal of both inputs at e=−10 gave 25 wrong answers under the unchanged angle convention. At e=10 raising γ to .005 caused four failures. At +.02 only 13 products passed and at −.02 only nine passed. All eleven omission controls remained silent at every setting.

## Predicting when the original detector fails

At positive e and γ, define r=G/H. The change in the measured phase is approximately twice arg(1−r zₚ³). For qab equal to 2 or 3 the first failure boundary is r=sin(π/10). These classes are especially sensitive when both paths are short. At N=24, e=10 the first estimate gave a threshold slightly above γ=.005, whereas that control failed. We corrected the B third-harmonic amplitude by including higher powers of the original force. For positive e<U the multiplicative factor is

    R(e) = Σ_{odd n≥3} [6 × 2^(3−n) / (n(n−1))] binom(n,(n−3)/2) (e/U)^(n−3).

The coefficient is obtained by selecting the third cosine in cosⁿ and dividing by its n=3 contribution. We retained degrees through 179. This correction, devised after seeing the first failure, gives R(10)=1.00525223 and a threshold near γ=.00498337. It still omits smaller changes to H.

A [new bracket test](hold.md) chose five other combinations of amplitude, period and twist. At 0.999 times each predicted threshold every product passed. At 1.001 times the threshold exactly the four predicted input pairs failed in each setting. The largest corrected phase discrepancy was below 0.000210 radians. This tests the transition in this particular decoder. It does not imply a dynamical loss of the arithmetic information.

## Can a different measurement recover the information?

A [separate test](decode.md) formed the translation-invariant quantity

    I = −Z₁² conjugate(Z₂) / |Z₂|³ ≈ (zₚ − r conjugate(zₚ))².

For each of the five candidate roots, measure the distance from either square root of I to the line zₚ−r conjugate(zₚ), allowing any real r. Choose the closest line. This uses the relative magnitudes and phases of the same two Fourier coefficients, with no supplied coupling.

Across 13 new settings this decoder gave 325 correct out of 325 compared with 225 for the original detector. All 143 omissions stayed silent. The result requires a positive preparation amplitude. The lines can intersect. In the earlier γ=0 control this decoder selected only 15 of 25 correctly in floating point, while the original decoder passed all 25. An unambiguous arithmetic observable for arbitrary coupling does not follow.

## Checks and reproduction

The main solver exploits exact translation by ten in x and simultaneous w→w+N, z→z+1. It evolves the deviation from the known alternating solution. The latter sums to zero in the receiver, so this step needs no second trajectory. Each N-point cyclic aperture was scored explicitly and its five exactly repeated origins counted. The check.cpp implementation evolves a ten-column periodic cell with all five counters and applies the complete derivative by varying each edge contribution. Its N=12, q=1, e=10, γ=.001 decisions all matched. The two solvers' profiles differed by at most 5.32 × 10⁻¹² in absolute units. Independent differentiation of the potential along a test direction agreed with an extrapolated centered difference to 2.44 × 10⁻¹⁴ relative.

Run python3 run.py, python3 check.py, python3 hold.py and python3 decode.py to regenerate the four JSON files. Verify with shasum -a 256 -c protocol.sha256 hold.sha256 decode.sha256 replay.sha256. Reacquire the primary arrays with python3 acquire.py and the follow-up arrays with python3 hold.py --acquire and python3 decode.py --acquire. Python 3 and a C++17 compiler suffice. Binary arrays store 36 cases in increasing order a then b, including −1 for omission. In each case four N-sample profiles contain the field at ticks zero, one and two and the explicit added neutral increment at tick two. The [primary plan](protocol.md) predates the main simulation. The higher-order mechanism and alternative decoder are later tests.
