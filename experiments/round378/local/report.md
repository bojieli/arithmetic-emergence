# Does arithmetic protect a localized packet?

Only one channel is strongly suppressed in the primary comparison. This is a localization test along one spatial axis of the R376 variant, not a three-dimensional self-bound particle. The prepared packets overlap initially and propagate freely. Energy in the second harmonic can be returned to the carrier, so it is not a decay rate.

## Method

Use two counter-harmonic-one Gaussian wave packets with equal linear energy, opposite carrier momenta and transverse phase labels 0 and 1. All momenta use their own lowest-band eigenvectors, with phase aligned to the carrier. For each output momentum, coherently sum the forced-oscillator responses of all contributing pairs. The source coefficient is the R377 overlap times the sum of primitive eigenvalues. The two same-packet sums carry a factor 1/2 to compensate for counting ordered pairs. The mixed term has no such factor. The integral in response() uses exponentials and sinc to include zero initial displacement and velocity even near resonance.

We use the quadratic energy of each output mode, averaged over 21 equally spaced times in the final half-window. For B=N/5 coarse cells, each real input packet has energy 2B under our spectral normalization. The output norm sum is multiplied by B and divided by (4B)². These are coefficients of conversion in the weak-amplitude limit. A ratio of coefficients is not a percentage of a packet's energy. The direct simulation divides the same observed energy by the squared linear input energy.

## Outcome

At T=160 the ratio of energy on 01324 to that on 01234 in the highest output branch of the mixed term was 4.15, 15.40, 61.51 and 246.66 for σ=20,40,80,160. At exactly zero output momentum the affine reflection cancellation survives. At nearby momenta it need not. An overlap linear in momentum mismatch gives a squared suppression proportional to σ⁻², consistent with the observed approach to a fourfold change per doubling. The mixed term summed over all branches gave a ratio of only 2.21 at σ=160. All three transverse patterns together gave 1.90 and 1.95 at σ=80 and 160, failing the prespecified twofold threshold. At T=4σ the last two total ratios were 2.07 and 2.17, showing duration sensitivity.

At fixed T the change from N=2640 to 5280 altered the three leading diagnostics by less than 5×10⁻⁸ relative. Direct nonlinear integration on N=1320 with step .05 at two amplitudes and two widths reproduced the selected energy coefficient within .042%, the mixed sum within .31% and the total within .121%. The maximum measured relative Hamiltonian error at those settings was below 1.24×10⁻⁸.

## Exploratory comparison

Among 24 permutations normalized to f(0)=0, the two lowest totals for input phases 0,1 were the multiplying rules 04321 and 01234. Another multiplying rule, 02413, gave the largest total in these comparisons. The patterns used in preparation therefore matter. Averaging all 20 ordered distinct phase pairs at σ=160 for 01234 and 01324 gave total coefficients .3372 and .6603. An initial automation error reused the second input phase variable for the output frequencies. The sweep was corrected and rerun, and summary.py checks shared primary results to relative tolerance 10⁻¹⁰ with an absolute floor of 10⁻¹³.

Run bash check.sh, bash direct.sh and bash sweep.sh in sequence. See protocol.md for choices and thresholds. Results columns give rule, N, σ, T, selected branch, mixed sum, total, selected zero-momentum component, and 15 branch energies in three groups of five. Direct columns give rule, N, σ, step, amplitude, the three diagnostics, extra transverse energy, three predictions, three relative errors and peak sampled energy error.
