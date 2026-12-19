# R692. Why the adjacent pair loses energy in one commuting assignment

**The base model has a growing counterrotating wave that radiates through the third harmonic. Swapping the mass assignment closes that channel for this wave.** The predicted amplitude growth rate is .732×10⁻⁶. A fresh nonlinear CPU experiment measured .731×10⁻⁶, and the R669 base-pair potential-energy fluctuations grew at .744×10⁻⁶. A separate mode in the swapped model grows about eleven times more slowly and radiates into the neutral field.

This accounts for the principal base-versus-swap contrast during growth. It does not predict the final saturation level, the native graph's larger loss or the full ranking of orientations. The original [R669 forecasts](../../round669/rotation/protocol.md) failed. The late fractions of the post-assembly E100 baseline were .93690 in base, .99839 in swap and .75573 in native. Using literally identical data for the two commuting launches gave .93692 in base, so the small retuning of initial amplitude is unimportant here.

## What internal momentum selects

Use the two commuting assignments b and s from [R609](../../round609/commuting/report.md). In both, the Hessian of the potential about vacuum has the same eigenvalue lists for each central momentum. In an x-independent background a linear perturbation retains its x momentum p. For signed harmonic j it has z momentum 2j modulo 5. At nonzero z momentum the mass is independent of y momentum. In this case the charged part acts locally in y. The neutral component instead couples adjacent y sites by a Laplacian of weight 1/8. At p=0, a zero charged field at a particular y stays zero there. In fact z can be translated separately at different y sites in this sector. Inverting the R669 q coefficients puts both excited sites at y=0,1 with equal phases. Their reflection y→1−y leaves three orbits with weights 2,2,1. The remaining two orbits have only neutral fields. This symmetry reduces 125 fields to seven real fields without changing the nonlinear force. Direct evaluation agrees with the full commuting stiffness to within 4×10⁻¹⁵. R669's small noise also excites omitted sectors. This reduction tests a mechanism, not an exact reproduction of that noise.

For time and central phase exp[γt + iΩt + ij(4πz/5−ωt)], the signed temporal frequency is fⱼ=jω−Ω. A bound j=1 wave near Ω=2ω has negative f₁. The rotating background can couple this wave to a positive f₃. Here k_z=6 mod 5=1. At p=0 the mass threshold for this outgoing sideband is .359436 in b and .622283 in s. The lighter states in s survive in other p sectors. Thus a charge-resolved mass histogram alone fails to specify the channel.

## Calculation

Use the stationary harmonic solver of R486 and R609 with the above three y orbits. The neutral matrix has rows (1,−1,0), (−1,2,−1) and (0,−2,2) divided by 8. The charged matrices are scalars times the identity. The equal-action R494 weak reference gives a first base rate .612×10⁻⁶. For an estimate specific to each formed cloud, measure only the mean central norm in the R669 interval 1–2 million. Linear interpolation between stationary solutions at actions 10.75 and 11.20 gives action 10.87868 in b and 10.92607 in s. The norm match is approximate, with a continuous-time profile and finite-step archived velocities. Neither the late energy decline nor the measured growth rate enters this interpolation. The order of the archive's growth was visible before computing the prediction. See [protocol](protocol.md) for chronology.

Linearize the original force about the stationary approximation. Use a centered radial second difference on half-offset radii, retain j=−N…N and impose signed outgoing or evanescent conditions in the exterior. Root-find the inverse projected resolvent near Ω=2ω. In both cases over 99% of signed action lies in j=1. Writing S as summed signed frequency times spatial mode norm squared and F as outward signed wave-action flux, the check γ=−F/(2S) agrees to rounding. The base flux is almost entirely positive through j=3, while S is negative. That component is evanescent in s. Two independent implementations in real quadratures and signed harmonics give the same poles. The quoted small rates are finite-truncation estimates.

| Case | ω | Ω | f₃ | γ ×10⁶ |
|---|---:|---:|---:|---:|
| b, h=.5, N=4, R180 | .405882 | .811105 | .406541 | .73198 |
| b, h=.5, N=5, R250 | .405882 | .811105 | .406541 | .73227 |
| b, h=.25, N=4, R200 | .405884 | .811111 | .406543 | .73080 |
| s, h=.5, N=4, R180 | .406743 | .812860 | .407371 | unresolved near zero |

## Fresh counterrotation test

Launch the N=4 approximations with signed perturbation ±.002 multiplying the fundamental displacement by 1+ε and its momentum by 1−ε. Evolve full original forces in the seven-field subspace with R669's fourth-order radial stencil, h=1, R800 and exterior damping from 400. The center readout at r=5 is the z Fourier projection with positive exponential on r(X−1), giving a positive-frequency carrier and negative-frequency counterrotation. Fit the counterrotating line in the half difference between the two runs using consecutive 20000-unit Hann windows from 40000 through 400000. At r=160,161 measure the k_z=1 projection at twice the carrier plus the signed counterrotation frequency. Fit log amplitudes against time.

| Law and dt | Core γ ×10⁶ | Exterior γ ×10⁶ | Exterior / core | Exterior phase change per radius |
|---|---:|---:|---:|---:|
| b .1 | .73257 | .73253 | .022236 | .193703 |
| b .05 | .73092 | .73086 | .022217 | .193708 |
| s .1 | −.000025 | unresolved | <4×10⁻¹⁴ | unresolved |
| s .05 | −.00000045 | unresolved | <4×10⁻¹⁴ | unresolved |

Both rate criteria in the protocol pass. As a secondary check after seeing dt=.1, the pole predicts an exterior-to-core amplitude ratio .022241 and phase gradient magnitude .193745. At dt=.05 the measured exterior frequency is .406549. The s exterior signal is numerical noise. Its fitted slope and phase in the raw output have no physical interpretation.

## Relating the wave to the actual R669 energy decline

The R669 traces save integrated energies only every 500. In 100000-unit bins between 4 and 7 million, potential RMS grows exponentially at .74395×10⁻⁶ in b and .74406×10⁻⁶ in the identical-input b control. Kinetic RMS gives .74476×10⁻⁶ in b. The potential RMS slope is negative in s. A dominant aliased b potential line in 4–5 million corresponds to .811053 if assigned the nearest alias to the computed .811105. This frequency identification is conditional. Coarse sampling cannot determine the alias. The independent fine-rate experiment above resolves the wave.

An exploratory prediction converts measured potential variance into outgoing power. In the archived convention omit 4π in both energy and power until the final conversion. Let Zⱼ be the pole eigenvector for transformed radial displacement, F₋ⱼ the background force gradient of the potential in the opposite harmonic and c an unknown mode amplitude. Then the potential variation has complex amplitude cA with A the integral of rΣⱼ⟨ZⱼF₋ⱼ⟩ up to 150. Its variance is 2|cA|² for a locally monochromatic wave. At the outer boundary, the radiated power is 2|c|²Σⱼ fⱼFoutⱼ, where Foutⱼ is the signed outgoing action flux per unit amplitude, averaged over the cell. Their ratio cancels the unknown amplitude. The pole gives P/Var(V)=3.466×10⁻⁶ for b. The finer radial calculation gives 3.460×10⁻⁶. This assumes the growing response supplies the variance. It ignores inward reflections, energy stored between apertures and nonlinear drift.

Integrate the estimated power from the center of the 4.0–4.1M block to the center of the 7.0–7.1M block and compare with the change in block-mean E150, restoring 4π. The prediction is .05216 against .05705 measured. The same ratio holds in the identical-input control. The fixed conversion **overpredicts** by 34% over 7.05–9.05M and 62% over 4.05–9.95M. This marks failure of the linear estimate during saturation. Applying that same b coefficient to s variance explains only 1.5% of s's small E150 change in 4.05–7.05M. That comparison is a negative control, not a model of all s losses.

## An instability that survives the swap

A signed-harmonic search also finds an even p=0, j=2 bound state in s with Ω=.2095633 and f₂=.603924. Its positive action is balanced by negative signed flux into the j=0 massless channel. The predicted growth is .06750×10⁻⁶, consistent at N=4 and 5. The odd pair perturbation cannot radiate into the uniform neutral field. Its computed rate for this branch is below 10⁻¹³. In the p=1 shifted sector there is also an even j=−2 candidate with Ω≈−.464237 and γ≈.00108×10⁻⁶. The nonconstant neutral threshold .41563 is below |Ω| there. These probes do not exhaust the spectrum. A separate odd p=0 base j=1 candidate gives .504×10⁻⁶, smaller than the even rate.

To test the s prediction, add a k_z=4 perturbation at signed amplitude ±.001 times the fundamental envelope and use quadrature velocity at .604. The direct CPU run at dt=.1 gives these rates in 10⁻⁶ units from individual 40000–400000 traces.

| Signed amplitude | Core j=2 | Outgoing neutral |
|---|---:|---:|
| +.001 | .06797 | .06763 |
| −.001 | .06771 | .06754 |
| +.0001 | .06739 | .06637 |
| −.0001 | .06747 | .06771 |

The neutral line is near .209526, with phase change .20953 per radius as expected for an outgoing massless wave. The difference of the two ±.001 records fails badly as a growth estimator. It gives apparent decay and visible beating. The launches differ in frequency by 1.058×10⁻⁵ for the new line and 4.69×10⁻⁶ for the carrier. Before repeating at ±.0001 I predicted that both differences would drop tenfold. They fell to 1.058×10⁻⁶ and 4.69×10⁻⁷. The individual traces support the slower instability. Its amplitude in the R669 launch is unknown. A long quiet interval in s does not establish stability.

## Reproduction

Run `sh local.sh` for the spectral calculations and analyses from the compressed CPU measurements. Run `sh replay.sh` on Apple silicon with clang++ to repeat all evolutions. Set PYTHON to a NumPy and SciPy interpreter or use the default R408 environment. Calculations reuse R609, R486, R494, R571, R600 and R669 sources or data. The growth files retain the carrier and differenced complex signals at stride 2 in complex64. Single-run second-harmonic checks retain their six measured quadratures as doubles. The files with dt in their names tabulate midpoint, carrier, counterrotating frequency, inferred outgoing frequency, carrier amplitude, counterrotating amplitude, amplitudes at 160 and 161 and phase change. The single-run files use the analogous second and neutral harmonics. See poles (`predictions.txt`), independent signed search (`complementary.txt`), fresh rates (`growth.txt`), archive fits (`archive.txt`), power comparison (`loss.txt`) and slower mode (`single.txt`).
