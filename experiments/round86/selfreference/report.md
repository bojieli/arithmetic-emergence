# Two harmonics provide a reference in the same field

The [local observer test](../../round83/localphase/report.md) found an exact ambiguity. In some boxes a shift of the observer's origin produces the same readings as changing the product. Here we created a second neutral wave in the same trajectory. Its phase changes twice as fast under translation. Combining the phases removes the origin.

In nine selected boxes the new measurement recovered all five products modulo five at every tested position. The reference requires two extra prepared waves, a fixed relative phase and knowledge of the frequencies in the local fit. The measurement uses a single trajectory. Isolated-wave trajectories serve only as diagnostic controls.

## Construction

Use [the alternating cubic model](../../round80/cubic/report.md) with step .2 and κ = .20890894205034952. Let N be the axial period and q = 2π/N. Prepare two counter-index-one waves A and C at axial wave numbers m q and n q. Prepare two counter-index-two waves B and D at (2m−1)q and (2n−2)q. Both first-index waves use the lowest even transverse eigenmode. The two second-index waves use the highest. Each complex amplitude parameter is .01. There are no second-order corrections or external drives. Run the rectangle of sides a,b on A only, giving A phase φ = 2πp/5 with p = ab modulo five.

At cubic order the combinations A A B* and C C D* produce ordinary waves at q and 2q, respectively. A star denotes complex conjugation. After averaging over counters and both parities their respective input phases are 2φ and 0. Other allowed terms have two first-index factors and one conjugated second-index factor, or one first-index factor and two second-index factors. Enumerating these twelve combinations and their conjugates gives all possible cubic frequencies. For the selected modes only the two desired terms enter q and 2q. In particular the reference uses a different resonant branch to avoid collisions.

For a local expansion of the ordinary field in real parts of Z₁ exp(iqw) and Z₂ exp(2iqw), moving the origin by s adds qs and 2qs to their phases. The following signed bispectrum is invariant under that change.

    B = −Z₁² conjugate(Z₂)
    arg B ≈ 4φ ≡ −2πp/5  (mod 2π).

The minus sign uses the negative real gains predicted by the earlier cubic calculation at the chosen observation. The absolute phase prediction is approximate. Translation invariance of the exact Fourier combination is algebraic. Reversing the axial orientation conjugates the result, so an orientation convention is still needed.

Reject either amplitude at or below 10⁻¹¹. Otherwise select the nearest of the five phases. The measurement needs no product labels, separate zero-loop sample or known position. It does require coherent preparation of the reference pair. An unknown change of their relative phase can imitate a different product.

## Measurements

The box lengths were 300, 340, 550, 620, 800, 840, 1020, 1090 and 1310 sites. The lengths and incoming modes were selected using linear phase mismatch before nonlinear simulation. The scheduled time rounded the first half-cycle of the slow 2q wave to a whole four-tick block. Selection details are in protocol.md and modes.py.

Each axial column averages the full field stored at double precision over five adjacent x values, two y values and all five counters. The global detector uses the first two Fourier coefficients of the column means. The local detector uses 65 consecutive columns, 3,250 scalars, centered at each of thirteen sites. It fits sines and cosines at all distinct allowed cubic frequencies by least squares, using repeated orthogonalization and a numerical check of the resulting linear inverse. A comparison detector fits only q and 2q.

* We evaluated five representative products at every length and all 25 input paths at N = 550. The extra 20 trajectories gave exactly the corresponding representative column means. This yields 65 path records, with 45 distinct period and product settings.
* The global detector passed 65/65. The local fit passed 845/845 position and path readings. Worst errors were .09798 and .09842 radians or less, respectively, within the predefined π/10 limit. The two-frequency local fit passed only 190/845, with 641 wrong and 14 silent. Other harmonics leak into a short observation window.
* Compared with the appropriately phase-rotated isolated pair at the same time, the complex amplitude of either low harmonic changed by less than .0049%. This tests interference on the selected launches. Signal magnitudes were about 1.58 × 10⁻¹¹ to 6.09 × 10⁻¹⁰ against a background with peak about 85.
* For the 45 representative trajectories, the local fit passed all 585 positions with raw field quantization steps 10⁻¹³ and 10⁻¹². At 10⁻¹² the worst phase discrepancy .3184 exceeded π/10 while staying within the decision boundary π/5. Steps 10⁻¹¹ and 10⁻¹⁰ gave 516 and 192 correct, respectively. The global detector retained 45/45 at all steps. These are deterministic quantization checks on the output. Evolution uses perturbation variables and higher precision than these coarse sensors.

## Failure conditions

At N = 550 removing any of the four incoming waves left all detector trials silent. Reversing the path gave the opposite product. Adding 2π/5 to the reference C wave gave p+2 modulo five as predicted. Applying the same path to all four waves yielded identical column means for all inputs and read zero. Removing the twist also gave exactly identical observations for all inputs, but the readout was a constant nonzero class.

Choosing n = m−1 creates a cross term C C B* at −q. The global decoder then passed 1/5 and the local fit 14/65. The experiment does not identify this single term as the only cause because the incoming modes and detuning also changed. Generalizing to unknown frequency labels, unknown observation time and noisy data requires further tests.

The waves extend across the entire box and the measurement combines multiple sites without modeling communication time. The 13 readings from each trajectory share the same launch. They are deterministic checks, not independent trials or evidence of a universal interaction.

## Reproduction

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py`, `shasum -a 256 -c replay.sha256` and `python3 summary.py` in this folder. Python uses the standard library and compiles self.cpp with a C++17 compiler. The result arrays store complex values as [real, imaginary]. In the summary, global means global Fourier extraction, all means the full local harmonic fit and low means the two-frequency local fit. Suffix 0 denotes the original doubles. Other suffixes specify decimal precision. Byte equality depends on compiler and floating-point implementation.
