# Can a static receiver separate a generated sum from an incoming wave at the same frequency?

**Yes if the two waves occupy distinct spatial channels.** A fixed set of reciprocal oscillators registered all 49 signed sums in a simulation with a strong incoming wave at the same internal label and free frequency. A direct wave placed in the designated output channel fooled the apparatus every time. The measurement identifies a channel. Inferring how it was populated requires a restriction on the allowed inputs.

## Field and receivers

Use periodic spatial coordinates x, y, z of period M and an internal coordinate j of period P. Let X, Y, Z be the unit characters $\exp(2πix/M)$ and its y and z counterparts. Write $e_l=\exp(2πilj/P)$. Inputs on the three axes have fixed spatial tags X, Y and Z and internal labels a, b and d. Use independent random unit phases ξ, η and ζ.

$$u(0)=1+0.22(ξXe_a+ηYe_b+ζZe_d),\qquad \dot u(0)=i\sqrt{1.3}u(0).$$

The apparatus has one complex oscillator per residue l, initially at rest. Set $W_l=(XY+εZ)e_l/\sqrt{1+ε^2}$, normally with ε zero. The inner product is the mean over all sites with conjugation of the first argument. Use unit-pitch periodic second differences D,

$$L=(D_x+D_y)/4+D_z/2+(P/12)^2D_j,$$

$$\ddot u=Lu-(1.3-0.1\log|u|^2)u+κ\sum_l W_l R_l,\qquad
\ddot R_l=-ω_l^2 R_l+κ\langle W_l,u\rangle,$$

$$ω_l^2=1.3+2\sin^2(π/M)+4(P/12)^2\sin^2(πl/P),\qquad κ=0.1.$$

The factor of two in z stiffness makes $Ze_l$ and $XYe_l$ exactly degenerate under the free field operator. Equal free frequencies do not imply identical nonlinear time traces. The static interaction energy $-κ\operatorname{Re}\sum_l\bar R_l\langle W_l,u\rangle$ produces reciprocal forces. The solver evaluates these spatial sums throughout the evolution. This is an engineered, spatially extended coupling equivalent to a fixed Fourier filter, with no intermediate measurement, switch or relaunch. A local physical implementation remains open.

At time 4 choose the oscillator with largest bare energy $(|\dot R_l|^2+ω_l^2|R_l|^2)/2$ if it exceeds $10^{-8}$. This is a calibrated threshold after exploratory timing runs. The receiver bank covers all labels. Neither its configuration nor its decision rule uses a, b, d or the desired sum. Choosing d equal to the sum is an adversarial test preparation.

## Why this works and when the label is exact

Near the uniform reference the logarithmic source contains a quadratic cross term with character $XYe_{a+b}$. The incoming $Ze_d$ has no direct overlap with this channel. A change in spatial origin multiplies each ideal receiver character by a constant phase. Transforming the corresponding oscillator by the same phase preserves the equations and its energy. Shifting the launch by (1,2,4,7) sites in the four coordinates changed the 49 target energies by at most $1.1×10^{-13}$ in relative terms.

For **matched periods M = P** a stronger statement follows without a small-amplitude expansion. Translate the coordinates by $(-a,-b,-d,1)$. All initial waves stay fixed. Each ideal receiver character is multiplied by $\exp[2πi(l-a-b)/P]$. Evolution preserves this joint symmetry from the zero oscillator state. Consequently the only oscillator that can respond is $l=a+b$ modulo P. This selection rule allows a vanishing signal. It does not force useful energy transfer. The argument assumes translation-equivariant dynamics and a unique solution along the trajectory.

For M and P of 11, every ordered pair from −5 through 5 with d equal to its sum passed the threshold in the correct residue. The weakest winning energy was $5.29×10^{-8}$ and the largest unwanted energy was $2.50×10^{-34}$. This is addition modulo 11. Wraparound is expected.

## Distinguishing channel selectivity from a coincidence

With M of 5 and P of 24, every ordered pair from −3 through 3 had d equal to its sum. The 49 cases included repeated operands, a zero operand, two zeros, opposite signs and cancellation. All 49 won with the right label. The weakest winning energy was $4.30×10^{-8}$. With only the reference and direct Z wave, no receiver crossed threshold. Moving that direct wave into XY instead produced **49 false positives** with energies at least 3,081 times the corresponding generated-signal energies. In 17-case subsets, omitting either operand, removing the reference or disabling the logarithm gave no detection.

A second test varied a and b independently from −5 to 5. A randomly chosen d differed from the sum. The ideal bank recovered all 121 sums. Coupling equally to XY and Z with ε of 1 made the direct distractor win all 121 cases. In a 41-case subset raising the distractor amplitude to 0.45 preserved all ideal decisions.

* With 61 paired trials, amplitude leakage ε of 0.003 preserved all decisions. At 0.01 only 16 sums won and at 0.03 none did. A separate direct-only control at 0.01 triggered all 31 trials. Correct classification in a live test can coexist with false detection in a blank test.
* Add independent Gaussian errors to the four real components of $ω_lR_l$ and $\dot R_l$, with standard deviation σ and threshold $\max(10^{-8},18σ^2)$. With 100 readout draws on each of the original 49 fields the correct fraction was 100% at σ of 0.00003 and 47.9% at 0.0001. The misses were abstentions. For an empty ideal bank, the normalized energy of each noisy oscillator has a gamma distribution of shape two and unit scale. The predicted probability of any false trigger at the higher threshold is about $6.95×10^{-6}$. Noise in the dynamics is outside this test.

## Numerical checks

Run `python3 run.py` with a C++17 compiler. The default centered integrator takes 16 steps per unit time with a second-order start. The squared magnitude inside the logarithm has a numerical floor of $10^{-200}$. For the 49 equal-label cases the maximum sampled relative total-energy drift at integer times was 0.000775 or less, including source, interaction and receivers. The larger-amplitude distractor control reached 0.00681 or less. In nine cases doubling the resolution from 32 to 64 steps per unit changed winning energies by at most 0.248%. Doubling the internal period at fixed circumference or changing the spatial period to seven also retained all nine labels. Amplitudes depend on the mesh and geometry. Two full runs reproduced identical JSON.
