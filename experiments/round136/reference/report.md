# Can the two input waves provide their own phase reference?

**Yes, for a global detector that resolves the internal counter.** A single frame of the original R134 moving encounter suffices at the scheduled time, even after shifting the experiment and changing both input phases. A detector restricted to the neutral profile can use a small prepared reference wave. Motion defeats a third strategy based on the instantaneous center of the clock.

## What the detector knows

Use the compact R134/encounter recurrence copied in origin.cpp and tile.inc. Coordinates x,y,z run modulo five and W runs around a periodic axis of N=5dL sites. Set δ=2π/5, ΔX=0.2/d, d=8, L=40, γ=.001. The launch centers at physical coordinates −5 and 5 are arbitrary relative to the detector. On x=a,y=0 prepare the left envelope times cos(δz+α). On y=b prepare the right envelope times cos(δ(z+W)+β). Each moves toward the center. Both envelopes have radius 2.5 and shape cos¹⁶(πX/5) in their local coordinate X. A rotating second counter harmonic of radius 2 and amplitude .15 sits between them with axial wave number .22. All primary observations use time 6.4. A common orientation, sampling lattice, period and time are known. The detector receives neither a nor b.

Let ⟨ ⟩ denote averaging over x,y,z. Define

$$
Z_m=\frac{2\Delta X}{40}\sum_j\langle u_j\rangle e^{-im\delta j},\quad
F_j=2\langle u_j e^{-i\delta z}\rangle,\qquad
(A_0,B_1)=\frac{\Delta X}{40}\sum_j F_j(1,e^{-i\delta j}).
$$

When the detector moves its index origin by s, $Z_1$ gains $e^{i\delta s}$. This is exactly the phase of adding s to a product. No decoder of this phase alone can distinguish the two operations. But the same shift multiplies $B_1$ by exactly the same factor. Both $A_0$ and $B_1$ gain the same phase from moving the z origin. Hence

$$
D=Z_1\frac{A_0\overline{B_1}}{|A_0B_1|},\qquad
\widehat p=3\,\mathrm{round}\!\left(\frac{\arg D^2}{\delta}\right)\pmod 5
$$

is invariant under both changes of origin for any field, provided the coefficients pass their gates. Squaring removes signs and 3 inverts 2 modulo five. The gates are $10^{-6}$ for each charged reference, $10^{-12}$ for the neutral signal, with a second neutral threshold of $10^{-10}$.

The connection to the product is a separate, dynamical claim. With twist q the row shift at column a advances z by qa each step. B has relative phase δqab+β−α at the corresponding comparison. A neutral cross term compares two first counter harmonics by conjugation. In the linear propagation of the separate packets the spatially integrated A component has a real response up to its launch phase by y reversal and conjugation. At B's carrier the axial symbol is real, the integrated envelope derivative vanishes, and x reversal combined with conjugation preserves the transverse response. Thus the reference should subtract β−α. Finite envelope leakage and nonlinear feedback can spoil this prediction. The exact shift identity alone cannot prove multiplication.

## Direct tests

The original protocol tests the pilot and centroid. The subsequent self.md protocol tests the two charged references on the unmodified moving launch. Its 132 evolutions include three complete 25-pair tests with eleven omissions apiece.

* At amplitude .25 the charged-reference method recovered every product at both thresholds. The minimum neutral signal was $2.388\times10^{-10}$. The smallest charged reference was $1.09\times10^{-4}$.
* At 1.5 it again recovered all 25. The minimum neutral signal increased to $8.596\times10^{-9}$, approximately the expected squared amplitude ratio of 36.
* With .25, α=.37, β=−.82 and a physical displacement of 137 sites, the uncorrected phase shifted every answer by +2 modulo five. The corrected readout recovered every answer. A deliberate +δ error on the measured A reference shifted all answers by +1.
* All 33 omissions were silent. At t=0 and 2.4 all complete inputs were silent, and at t=4.8 all 75 were correct at the lower threshold. Across the 132 final frames, five combined W and counter reindexings each left all corrected decisions unchanged. These are deterministic checks on the same frames.
* For a=2, b=0,1,2 the neutral readout reversed with q=−1, survived removing the clock or shifting its phase by .71 radians, survived d=4, d=16 and L=80, and vanished at γ=0. The maximum angular residual modulo π across those three pairs at d=4,8,16 was .04029, .01977, .00984 radians respectively. The nearest decision boundary is π/10 away from the ideal phase. The shrinking errors suggest resolution dependence. Three resolutions give limited extrapolation.

## What remains possible with less internal access

The first 207 trajectories use only a neutral profile and a projected clock intensity profile. A weak neutral pilot $10^{-5}f(2,X)\cos(2\delta W)$ at the clock center gives a second Fourier component. Use $\arg[(Z_1^2\overline{Z_2})^2]$ and invert 4 modulo five, gating $|Z_2|>10^{-9}$. The two shifts cancel exactly. At .25 and 1.5 this neutral-only method recovered every product at both thresholds, with all 22 omissions silent. Removing the pilot disabled this decoder. A +δ pilot error added 2 to each answer and a +δ B offset added 1. The pilot therefore supplies a real calibration assumption. Physically translating three experiments by 137 sites reproduced exactly the circularly shifted profiles. The pilot decoder was unchanged and raw labels moved by +3. Zero twist produced zero in the three pilot controls.

An alternative subtracts N/5 times the argument of the normalized first spatial Fourier coefficient of projected clock intensity. A stopped launch worked for all pairs at both amplitudes. A moving clock shifted every primary answer by +3 at d=8 and L=40. Its error changed to +4 at d=16 and +1 at L=80. Remembering the initial center worked, at the cost of a second observation in the same frame of reference.

For the separate clock channel replace $Z_1$ by the intensity coefficient at N/5 divided by total intensity, with integrated intensity at least $10^{-6}$ and fractional contrast above $10^{-12}$. At .25 this channel was silent at d=8. At 1.5 the charged-reference and pilot methods each decoded 25/25 with minimum contrast about $2.13\times10^{-12}$. At d=4, .25 a much larger apparent contrast of $2.666\times10^{-9}$ persisted even with γ=0. It is a false signal. These fractional contrasts use different normalization from R134's absolute Fourier coefficients.

## Numerical scope

The largest physical deviation in either batch was below .231. Initial displacements and specified velocities occupy separate A, B and central supports. For both amplitudes, with and without the pilot, check.py compared the first two stored fields against the sum of three separately registered launches for all 25 pairs. A and B never shared a nonzero site on these slices. The second slice included tiny extended tails near the central packet, with 5–7 shared axial sites per side. The largest superposition residual was $1.65\times10^{-83}$. Bitwise separation of every evolved support would be too strong.

The measurements require global sums and a chosen period, and the direct one-frame method needs access to the charged waves. They establish a phase readout for these preparations. A detector restricted to a finite neighborhood, a physical clock that reads itself, a choice of orientation from the dynamics, or general integer multiplication still require separate tests.

Use `sh replay.sh` to rescore stored little-endian profiles and repeat the two-slice check. Use `sh replay.sh --fresh` to rebuild the C++ kernels and regenerate both batches. Byte hashes are specific to the numerical environment. In run.log decision columns are raw, pilot, instantaneous center and initial center. In self.log they are neutral, stricter neutral, clock, deliberate mismatch and raw. A counter key is a modular error, with None for a missed detection. For the phase residual use $|\arg[(D e^{-i\delta qab})^2]|/2$ from self.json.

