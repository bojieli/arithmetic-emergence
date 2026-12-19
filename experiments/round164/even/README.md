# Can a six-counter field retain the distinction between 0 and 3?

## The arithmetic and its cost

Let δ=2π/6. A data transmission uses row b and column a, a second transmission uses that same row b with column 0. Keep each sender's prepared phase fixed across both launches. The phases need not be shared between senders or known at detection. The receiver compares two complex axial harmonics Z, measured separately from the clock intensity or the neutral field.

The graph transformation (x,y,z)→(x+s,y,z+sy) commutes with the y step that adds x to z. Each detector is invariant because it projects on the transverse clock template or the counter mean before summing over x and y. It maps the A column to a+s and the B phase to β−δsb. Consequently the exact data signal for each b is a function of β+δab at fixed α, while the reference samples that same function at β. This argument uses no multiplicative inverse and remains valid for composite moduli. In particular at b=2 the columns a and a+3 give identical product classes, and b=3 has only two classes.

If the dominant response has the form
\[
 Z_{a,b}=C_b\exp(i(β−α+δab))+e_{a,b},
\]
the receiver can report
\[
 \hat p=\mathrm{round}\,[\arg (Z_{a,b}\overline{Z_{0,b}})/δ]\pmod6.
\]
A common unknown transfer phase, including a common minus sign, cancels. This uses a phase difference and six-bin quantizer. Neither input address enters the decoder. The first-harmonic dominance assumption is testable and does not follow from symmetry. If both residuals are at most ρ|C_b| with ρ<sin(π/12), angular error is at most 2 asin(ρ)<π/6, sufficient whenever both magnitudes clear the gate. The fit to all classes in diagnose.py is a retrospective explanation, never a detector input.

If instead the detector doubles the relative angle before rounding, it measures 2p mod 6, identifying 0 with 3, 1 with 4 and 2 with 5. No inversion on the six symbols exists. This ambiguity is exact for the doubled angle of ideal phasors. Imperfect trajectories may leave other side information. A π sign change on only one transmission likewise shifts the undoubled result by three. A separate reference slot and a stable relative phase are essential resources. Two identical clock initializations, synchronous spatial origins and storage are assumed. We simulate independent resets, without a physical reset mechanism.

## What changed in the model

The code implements a new six-counter version of the R141/R160 field. Merely relabeling five output bins cannot generate this system. On each site x,y,z modulo 6, w modulo 120×6d, the physical displacement divided by ε=1/d is
\[
 n+\Re(F e^{iδz}+R e^{2iδz}).
\]
The scalar law's counter-averaged squared bond differences have weights 1 for the mean and 1/2 for each of F and R. Every charged mode feels a linear difference with the same real, mean-dependent bond coefficient. Thus the initially absent real third harmonic stays zero. This is an exact invariant subspace of the modified scalar field, not a low-frequency truncation. audit.py separately compares the six real scalar accelerations with modal reconstruction on a random periodic state.

The unit moves advance x, advance y while adding x to z, or advance w. Set k=K/d² with K=.20890894205034952. The positive free Laplacian L uses these links with stiffness k and long moves of six steps with stiffness 1+K−k. In the transverse periodic tile the six-step moves are identities including their counter shifts. Six axial steps preserve all sixth-root carriers. The clock lives in complex harmonic 2, distinct from the real Nyquist harmonic 3. Its transverse vector is
\[
 \psi_{xy}=e^{-2iδxy}f_y,\qquad f_0=f_3=1,\quad f_{1,2,4,5}=(\sqrt3-1)/2.
\]
The transverse unit Laplacian acts on f as (4−2cos(2δy))f_y−f_{y−1}−f_{y+1}. Direct substitution gives the eigenvalue 3−√3. This fixes the clock rest gap used in the preparation. Harmonic 2 has order three in z. It senses the product via an axial **intensity** harmonic of order six, sourced by the separate F mode.

Keep S=(1−L/[12(1+K)])n and b(S)=S/√(1+S²). The added potentials are the local ε⁴S⁶/6 term and negative γ/2 times the sum over undirected bonds of the bond weight times [b(S_i)+b(S_j)] times the counter mean square difference of S plus the charged field. In this interaction the unit axial link gets 5k/6 and the five-step link k/6. At p a multiple of δ the two cosines agree. The derivative of their weighted sum vanishes since sin(5p)=−sin p. This generalizes the R128 one/four cancellation to one/five. The corresponding transverse five-step link equals the reverse unit link. A free long move is separate from these interaction links.

Use physical spacing and step h=ε/6 so a long displacement spans ε as previously. Freeze the temporal coefficients g=(1,η,η,1) of R141. The raw recurrence has coefficient (g_next+g_prev)/g_now on the current slice and −1 on the previous slice, with the negative potential gradient multiplied by h²/ε²=1/36. The first step uses half that force increment. This is an explicit choice of six-counter dynamics. No derivation of this rule from the original five-counter checker background is assumed.

## Test and results

We use γ=.032, d=4, period 120, sender amplitude 3 and initial locations ±30. The compact radius-19.5 clock at amplitude .15 is smoothed by 3d successive six-site averages. At the fixed origin the detector uses 2d centered six-site averages. Their combined support extends 5/6 unit to either side. The same normalized weights enter both Fourier sums. For R project onto ψ, square the modulus, and divide the first intensity harmonic by the weighted intensity. For the mean use its first harmonic directly. This assumes synchronized sampling of transverse tiles and does not model delivery latency. At nominal speed 1.09951, collecting the last axial sample would add at least .758 time unit.

A single fixed α and a pseudorandom phase β per b are withheld from the detector. We reuse each b's zero-reference launch, including as the identical zero-column data shot. Thus six of 36 entries compare a state to itself. For b=0 all products are automatically zero. There is no injected noise. This is a clean signal and symmetry test.

At the primary T=29.5:

* The mean channel recovers all 36 ordered pairs. Its largest phase error is .00696 bins. It recovers every product at every recorded time. But the 10⁻¹² gate gives **two false answers** when a single sender is absent. The largest omitted-source coefficient is 9.22×10⁻¹⁰. Removing both sources or turning off γ gives abstention. Thus a correct product table alone is insufficient.
* The clock channel at 1.024×10⁻⁹ yields 18 correct and 18 abstentions. Rows b=0,1,5 pass. Rows 2,3,4 never clear both thresholds. No negative control fires. Dropping the gate would give three wrong products. In the b=3 row the fitted first response is 8.01×10⁻¹¹ and the maximum residual is 1.45 times that response. The corresponding mean residual ratio is .00533. This explains why the sign can fail in a weak clock channel.
* In row b=1 both channels report 0,1,2,3,4,5 in column order. Doubling before quantization yields 0,2,4,0,2,4. A deliberate π shift of the data sender for (3,1) changes both undoubled labels from 3 to 0. A common unknown phase is removable. Independent sign changes are not.
* A fresh phase choice at (1,3) preserves the mean answer 3. The clock abstains. Reducing step size by half at (3,1) preserves the correct mean. The clock contrast drops from 7.00×10⁻⁹ to 7.16×10⁻¹⁰ and abstains despite phase error below .000009 bin. The timing and clock threshold therefore do not transfer reliably even across these two resolutions.

The clock has no accepted readings at 28 or 29. At 28.5 there are 18 correct and 18 abstentions. At 30 there are 24 correct and 12 abstentions. At 30.5 and 31 it gives 36/36, and at 32 it gives 30 correct and six abstentions. The code also saved 31.5, omitted from the original list of planned times. At this extra time three answers are wrong, four abstain and 29 are correct. The errors occur at (3,1), (4,1), (4,5). These additional times cannot replace the prespecified result.

## Follow-up holdout

After seeing the primary data we selected a 10⁻⁸ gate in the gap between the mean detector's omitted and active amplitudes. Separately, we chose T=30.5 for the clock. Both choices were fixed in holdout.md before the new phase panel. With a=1 and all six b, the revised mean criterion passed 6/6, with none of seven omission states triggering. Its weakest active amplitude was 1.73×10⁻⁷ and the strongest omission was 9.22×10⁻¹⁰. The original mean gate accepted **all seven omissions** on this panel. The later clock test passed 6/6, also with seven silent omissions. At the original clock time only three of these six answered.

The clean field can distinguish all six residues under shared phase and timing conditions. The repairs are exploratory and only one nonzero data column was tested in the fresh panel. There is no estimate of a noisy error rate, autonomous reference generation or stability at other mesh sizes.

## Replay

The folder is self-contained. Run `sh replay.sh scores` to rescore archived data, or `sh replay.sh` to run all 65 single-threaded simulations sequentially. Requirements are Python 3.9+ and a C++17 compiler named c++. The exact archived hashes are machine specific. Use score.log and scoreheld.log for the gate outcomes, diagnose.log for doubled symbols, incorrect labels and harmonic fits, and audit.log for the independent scalar check. The optional provenance script build.py constructs six.cpp from a previous solver. It is unnecessary for replay. The acceleration check found maximum scalar versus modal difference 3.56×10⁻¹⁵ and third-mode leakage below 7.13×10⁻¹⁶.

Two-digit filenames use data column then row. Time index 3 in scores.json corresponds to T=29.5 and code 6 means abstention. Raw simulation records contain the launch parameters and a list of rows with time, peak displacement bound to date, weighted receiver power, normalized clock harmonic, mean harmonic and two additional unused first-counter reference harmonics. Complex quantities are stored as real and imaginary parts.
