# Smooth initial data do not guarantee lasting boost symmetry

R384 measured instantaneous generators. Here the profiles evolve under the same Hamiltonian used in the bracket test. These are two varying spatial coordinates in a sector uniform along the third. The test does not move an observer or fit clock readings.

Use ε(t)=|{{K_x,K_w},K_x}+K_w|/|K_w(0)|. The normalization stays fixed even as the energy distribution moves. At R=32 and dt=1/16, ε rises from 0.001230 to 0.030128, 0.042336 and 0.060936 at t=16,32,64. The last result is 0.061019 at dt=1/8. Edge power stays below 10⁻¹⁰ throughout the sampled data. The altered gradient control ends at 0.81454, though its translation defect is time-step sensitive. A single scalar cancellation is insufficient evidence. For example the R=8 control at t=16 gives 0.00032 while its two-boost error is 0.283.

The maximum sampled ε through 2R at widths 8,16,32 is 0.2031,0.05272,0.06094 at full amplitude and 0.1638,0.01825,0.001429 at quarter amplitude. At quarter amplitude and R=32, the additional two-boost and momentum defects peak at 0.000752 and 0.000479. At full amplitude these reach 0.06627 and 0.08195. The maximum sampled high-frequency power fraction at R=32 rises from 1.75×10⁻⁷ in the weak case to 0.00183 in the strong one. This association does not identify the mechanism. At fixed t=16 the full-amplitude errors do decrease with width. Widening a state while increasing its observation time poses a different question.

Reproduce using run.sh and scale.sh on cloudml. Collect *.txt from the recorded host directory and run verify.py. Columns are R, gradient control, step, box in widths, time, ε, two-boost defect, momentum defect, translation defect, relative energy change, max |q| and boundary power fraction. The scale files append high-frequency fraction and amplitude multiplier. Peaks are sampled maxima, not uniform bounds.

## Is the initial neutral background necessary?

With the counter mean subtracted from both initial fields, peak nested errors over seven samples were 0.07976 and 0.07502 in the two phase choices. At quarter amplitude the values were 0.00360 and 0.00372. The counter mean regenerated, reaching peak absolute values 1.67 and 1.72 at full amplitude. In the linear controls on the subtracted inputs the mean remained below 7×10⁻¹⁶ and the peak errors were 0.001307. Thus the imposed initial background is unnecessary for the large error. The linear control removes all nonlinear coupling, so this alone does not isolate the mechanism.

The first linear-control script changed the evolution but inadvertently kept nonlinear diagnostics loaded from a second file. Energy drift revealed the mismatch. Discard those trial outputs. The corrected script changes the law, energy and variations together. Use neutral.sh for nonlinear files and linear.sh for corrected_*.out. verify_neutral.py checks the ten archived runs. Seed 0 without subtraction is already recorded in s_32_*.
