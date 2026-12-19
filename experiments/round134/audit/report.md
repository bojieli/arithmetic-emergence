# Compact collision audit

An independent evolution in counter harmonics reproduced all clock decisions of the [scalar encounter](../encounter/protocol.md) and [contrast follow-up](../encounter/contrast.md). **At the original amplitude the neutral mean reads all 25 products and the clock reads none.** A sixfold stronger launch and a relative-intensity detector recover all 25 at d=8. The absolute clock signal remains below threshold. At d=4 the same receiver reports a product even with no interaction. The clock pulse already has that Fourier component at launch.

## Independent discretization

Write the physical deviation as
\[
\epsilon [m+\operatorname{Re}(F e^{i\delta z}+R e^{2i\delta z})],\qquad \delta=2\pi/5.
\]
These three fields represent all five counter values exactly. A directed y step compares each complex amplitude with the neighbor multiplied by \(e^{ir\delta qx}\) for counter harmonic r. The mean squared difference entering the interaction is
\[
(\Delta S)^2+\tfrac12|\Delta F|^2+\tfrac12|\Delta R|^2,
\qquad S=(I-L/C)m.
\]
Here Δ includes the appropriate transport phase. The solver accumulates fluxes on undirected bonds. The transverse fourth powers equal reverse first steps. Axial distances 1,4,5 are kept separate, with weights in the added interaction \(.8K,.2K,0\) and in the bare operator \(K,0,H_{\rm long}\). This uses a periodic ring without copied boundary halos.

The scalar implementation advances transformed coordinates. [modes.cpp](modes.cpp) instead applies the second-order microscopic recurrence directly to \((m,F,R)\). With \(h=.2\), \(d=1/\epsilon\), \(g=(1,\eta,\eta,1)\) and \(\eta=1+h^2 a_0\), write \(\mathcal F\) for the force excluding the known affine temporal slope. The update is
\[
U_{n+1}=[(g_{n+1}+g_{n-1})/g_n]U_n-U_{n-1}+h^2\mathcal F(U_n)
\]
with the coefficient of \(U_n\) equal to \(1+\eta\) or \(1+1/\eta\). The first step uses
\[
U_1=\eta U_0+h\epsilon p_0+\tfrac12 h^2\mathcal F(U_0),
\]
with the same macroscopic velocity divided by \(\langle1/(g_ng_{n+1})\rangle\) as in the launch. The code reconstructs the reported transformed fields by dividing by g at readout. On 13 test launches, including reversed twist and zero twist, the largest discrepancies on the first two reconstructed scalar slices were \(8.33\times10^{-16}\) and \(8.89\times10^{-16}\). The preselected T=6.4 is tick 32d.

## Separating an induced intensity change from the free clock

Let ψ be the supplied transverse clock eigenvector, with short eigenvalue \((5-\sqrt5)/2\). Decompose the second harmonic as \(R=c(W)\psi+r\), where c evolves by the unforced linear clock equation. The nonlinear terms still use the complete R. Starting with r=0, solve its forced equation directly. With \(s=\langle\psi,r\rangle/\|\psi\|^2\), the measured intensity is
\[
I(W)=\frac{|c|^2+2\operatorname{Re}(\bar c s)+|s|^2}{g_n^2}.
\]
This computes the change without subtracting two large intensities. For stability, we replace the free term's binary64 Fourier coefficient with the independent 55-digit value when forming the full reported coefficient. No interacting baseline is removed from a scored record.

[free.py](free.py) transforms the compact launch analytically via its discrete cosine sum, raises the four-tick transfer matrix to the required power separately for every axial momentum, then evaluates the Fourier coefficient of the intensity by spectral convolution. For M axial samples and unnormalized complex Fourier amplitudes \(c_j\),
\[
C_{\rm free}=\frac{.2\epsilon}{20M}\sum_j c_j\overline{c_{j-M/5}}.
\]
All saved frames have g=1. Repeating d=4,8,16 at 80 digits gave the same displayed values.

At T=0 the free projected intensity is \(.15^2\cos^{32}(\pi X/4)\) on the four-unit support. The receiver tests harmonic 4d over that interval. At d=4 the target coincides with the highest nonzero harmonic of the pulse, with exact coefficient
\[
C_0=.15^2(4/20)2^{-32}=1.04773789644\times10^{-12}.
\]
For integer d≥5 it vanishes at launch. At T=6.4 the free magnitudes are \(1.05885726\times10^{-12}\) at d=4, \(3.44\times10^{-18}\) at 5, \(7.26\times10^{-22}\) at 8, and \(4.66\times10^{-27}\) at 16. Thus the coarse trigger is a genuine finite-sampling effect in the prepared pulse. The larger binary64 residual around \(10^{-20}\) at d=8 under zero coupling is numerical.

## What was detected?

Use the aperture-normalized first intensity coefficient \(C=(.2\epsilon/20)\sum_W I(W)e^{-i\delta W}\), integrated intensity \(M_I=.2\epsilon\sum I\), and the relative coefficient \(20C/M_I\) when \(M_I\ge10^{-6}\). The neutral coefficient Z uses the same aperture weighting as C. Phase decoding is the nearest fifth-turn of the squared coefficient times three modulo five.

At d=8, q=1, T=6.4, the original inputs of amplitude .25 gave \(|Z|=2.39\times10^{-10}\) to \(6.58\times10^{-10}\). All 25 neutral records passed even at \(10^{-10}\). The clock coefficient was only \(2.35\times10^{-17}\) to \(5.72\times10^{-17}\), or roughly \(6.73\times10^{-8}\) to \(2.40\times10^{-7}\) of the neutral coefficient in these different observable units. Relative clock magnitudes were \(5.92\times10^{-14}\) to \(1.44\times10^{-13}\). All 25 clock records were silent at \(10^{-12}\).

At amplitude 1.5 the clock intensity change increased by factors 36.000007 through 36.000027. Reversing both inputs leaves their common counter sector negated and the mean and clock identical. The largest absolute clock harmonic was \(2.06\times10^{-15}\). Relative magnitudes were \(2.133\times10^{-12}\) to \(5.193\times10^{-12}\). All 25 relative readings passed at \(10^{-12}\) and all were blank at \(10^{-10}\). The maximum squared-phase error was .04137 rad against a half-sector of π/5. The 11 omissions were silent. Reversing twist, stopping or reversing clock motion, or adding one fifth-turn to B produced the respective expected readings in five of five cases each. At zero twist one of five records was silent. The clock-free mean still read all 25 products.

At d=4, γ=0, all five tested records falsely trigger with residue zero. Removing a separate interacting clock-only baseline as a diagnostic gives a relative change for a=b=2 at amplitude 1.5 of \(2.1394\times10^{-12}\) at d=4 and \(2.1307\times10^{-12}\) at d=16. The squared phase error of that difference falls from .07179 to .01762 rad. This smooth diagnostic cannot rescue the uncorrected coarse receiver.

Across all 217 reference launches at T=6.4 the maximum absolute disagreements were \(2.27\times10^{-18}\) in Z, \(2.07\times10^{-19}\) in C and \(5.21\times10^{-16}\) in the relative clock coefficient. Clock and contrast decisions agreed on all 1,085 shared time records. A successful relative-intensity readout tests global clock modulation under controlled registration. It does not exhibit an autonomous local observer, and no physical measurement precision has been demonstrated.

Run `sh replay.sh`. The replay reads the sibling scalar archives and compiles its two-slice output for comparison. modal.json (`modal.json`) stores each launch and time rows of tick, complex neutral harmonic, complex binary64 free harmonic, complex induced intensity change, integrated intensity, position and a running amplitude bound through the preceding step. free.json (`free.json`) contains the high-precision reference. results.json (`results.json`) gives scores, timing diagnostics and refinement. The slice check (`slices.json`) covers the two launch frames.
