# R466 · Long-lived radial cores prepared in orig

**The large early oscillation is mainly preparation dependent.** With no change to the orig evolution law, the four-harmonic core reduces the early Q swing by factors of hundreds and its energy profile remains nearly steady in radial evolution through t=15000. Outgoing waves are small but measurable in three of five principal cases. This is evidence for radiating, approximately periodic objects. It does not prove a stationary branch, unlimited lifetimes, stability against nonradial perturbations or formation from disorder.

## Construction

In the 25-component sector use the real field

    Xₓ(z,r,t) = Σ Aⱼₓ(r) exp(ij(4πz/5−ωt)), A₋ⱼ=Aⱼ*.

Let N denote the largest harmonic retained. A₀=Y and A₁=u/√2 are real. Set the remaining positive Aⱼ=(aⱼ+i bⱼ)/√2. The orig potential requires the cubic force

    Fᵢ = Σₜ Aₜ M(2(i−t)) [Σₛ Aₛ Aᵢ₋ₜ₋ₛ] / 2,

with componentwise products and M evaluated modulo five. Solve (−Δ−j²ω²)Aⱼ+Fⱼ=0 by Newton continuation from N=1, which equals the R406 rev profile. For N≥2 this includes backreaction on both Y and u. At fixed real A₁ only its real equation is solved. The imaginary defect in that first harmonic supplies the excluded dissipative imbalance. Thus the approximate outgoing solution is a preparation instrument. No forcing or projection is applied during evolution.

Use cell-centered second differences on r times the field deviation with odd reflection at zero. Impose a static 1/r neutral exterior, zero fundamental at R, and outgoing discrete ghost factor exp[2i arcsin(h k/2)] in every higher eigenchannel with k²=(jω)²−μȲ(R)². Evanescent harmonics decay. Reject locally open but asymptotically closed channels. The coarse exploratory base.log used vacuum μ before correcting this boundary approximation. All principal starts use the local mass. check.py verifies the convolution using the original real-cell force with 48 angular samples and checks its derivative by central differences. Worst errors over N=2…5 are 5.5×10⁻¹⁴ and 1.3×10⁻⁹.

The following absolute residuals are time-averaged L² norms integrated over the ball, with internal averaging and both Fourier signs. They include discarded harmonics through 3N and the unsolved imaginary component. They use the same radial stencil as the solve, before tapering. See fine.log for all contributions. The retained solved equations have pointwise errors below 10⁻¹¹. The N=5 check uses h=.5 rather than .25.

| ω | N=1 rev preparation | N=2 | N=3 | N=4 | imaginary defect N=4 |
|---|---:|---:|---:|---:|---:|
| .394591845 | .136 | .0507 | .00671 | .000682 | .0000165 |
| .407 | .0443 | .0103 | .000781 | .0000328 | 4.38e−9 |
| .4089 | .0325 | .00642 | .000428 | .0000793 | .0000780 |
| .412 | .0150 | .00188 | .0000797 | 3.89e−6 | 3.60e−6 |
| .414 | .00550 | .000349 | 7.54e−6 | 6.59e−8 | 1.36e−8 |

The small residual at .4089 is predominantly the loss term and remains after further harmonic refinement. It would be misleading to identify only the Newton residual with the entire error.

## Unforced test and the energy control

The R458 radial code evolves all 25 fields with unmodified orig forces, fourth order radial stencil, synchronized leapfrog, no pin, and a 200-wide absorber starting at 400. Standard h=1, dt=.05. Launch position and momentum from the above expansion at t=0. Interpolate coefficients by cubic spline, continue the mean exterior as 1/r, and taper harmonics j≥2 with cos² from r=200 to 280 to remove the far radiation field. Compare full peak-to-peak widths over t=0…1600. Q is N₁+N₂ inside 200. E50 is energy inside 50. I is the initial approximate N₂−4N₁ inside 200. Initial total E is the finite-domain energy, including the neutral tail up to the absorber exterior.

| ω | E rev → native | I native | Q width rev → native | E50 width rev → native | Q width rev at matched E |
|---|---|---:|---|---|---:|
| .394591845 |15.684 → 18.232|44.61|10.27 → .0388|.647 → .000718|17.82|
| .407 |10.507 → 11.410|27.66|2.720 → .00711|.993 → .00139|3.592|
| .4089 |9.335 → 10.000|24.21|1.756 → .00518|.987 → .00207|2.274|
| .412 |6.922 → 7.225|17.44|.540 → .00151|.582 → .00104|.649|
| .414 |4.665 → 4.766|11.48|.0922 → .000271|.0861 → .000133|.102|

Here rev denotes the starting profile only. Evolution always uses orig. Matching ω changes E. I independently solved for the rev frequency reproducing the native initial energy to ≤1.3×10⁻⁷ absolute in all five cases (match.log). The suppressed oscillation survives this comparison. The .394592 native profile thus cannot be identified by the old J38 label. It has energy close to the old J44 preparation.

At .394592 the successive N=1…4 Q widths are 10.27, .350, .0508, .0388. Halving h in evolution gives .0389 and halving dt gives .0255. Moving the taper start to 100 or 300 leaves .0388 to displayed precision. On the coarser profile mesh N=4 and N=5 give .04313 and .04310. Extending the profile domain 500→1000 on that mesh gives .04313 again. Precision in the small residual swing remains time-step dependent. The large reduction is robust.

## Outgoing power

The R447 flux normalization gives ∑(8π/5)jω Im(z)/h |r Aⱼ,α|² at the outgoing ghost z per eigenchannel α. No time-domain loss data enter this prediction. The full orig measurement below is the difference in mean cumulative energy flux in windows [14000,15000) and [5000,6000), divided by 9000. This deliberately avoids using one endpoint pair. The far comparison moves the absorber to 800. It also moves the surface, so this is a combined check. It does not identify either effect independently.

| ω | predicted | r=200 dt=.05 | r=200 dt=.025 | r=500 dt=.05 |
|---|---:|---:|---:|---:|
| .394591845 |5.92e−9|5.68e−9|5.79e−9|5.75e−9|
| .407 |1.45e−15|2.94e−8|5.37e−9|4.41e−10|
| .4089 |3.16e−7|3.45e−7|3.20e−7|3.29e−7|
| .412 |1.49e−9|1.56e−9|1.52e−9|1.54e−9|
| .414 |6.47e−14|−3.04e−11|−3.12e−12|3.11e−12|

Three rows reproduce the sign and scale. For .394592, .4089 and .412, the half-step cumulative-flux rates and E200 losses agree to 0.04% and the corresponding absorber work rates are 5.82e−9, 3.15e−7 and 1.50e−9. Energy balance is a consistency check. Moving the detector can delay energy reaching the absorber, especially close to threshold. Absolute pointwise total energy errors are comparable to the small integrated effect at .394592 at dt=.05. The independent current measurement and step refinement matter. At .407 and .414 the radiation level is unresolved. The .407 energy resides in a large evanescent tail sensitive to the chosen cutoff. At .414 even the apparent sign changes. No lifetime is inferred.

At .4085 the first locally closed exterior required a larger radial solve. Using R=2400 h=.5 gives a formal outgoing estimate of 1.01×10⁻¹⁷. The early Q width falls from 1.946 to .00531. This prediction lies below demonstrated time-domain sensitivity. In particular, the sharp threshold dependence inferred from the harmonic calculation is not independently resolved in full orig.

## Files

native_{ω}_{N}.npz contains r=0…1000.25 at spacing .25, X and P as absolute fields and time derivatives indexed [r,x,z] with vacuum X=1, scalar w and the standard taper. N=1 gives the corresponding rev control. fine_*.npz stores untapered amplitudes on the harmonic solver grid. d_fine, half and far archives contain the long evolutions, sampled every .4, columns time, E50, E100, E200, total energy, instantaneous flux, integrated flux, absorber work, I, integrated I flux, Q. For far replace 50,100,200 by 125,250,500. Local short-run summaries are in score.txt and launch.log, long comparisons in flux.txt, raw traces in cloudml3:/public-tools/r466. The score.txt width columns always use t≤1600.

Replay from this directory with sh replay.sh on the shared cloud environment, with NumPy and SciPy locally. R458 weak.cpp was adapted by launch.py to add Q and shorten the sample stride.

## Additional probes

For the far detector, delaying the taper onset from 200 to 410 reduces the apparent .407 current from 4.41×10⁻¹⁰ to 1.76×10⁻¹¹. The same .4089 test changes 3.29×10⁻⁷ to 3.17×10⁻⁷. This reinforces the distinction between the resolved and unresolved cases.

Six additional lower frequencies converged through four harmonics. In order ω=.391, .3882, .3853364, .380, .375, .370 the predicted power is 4.99e−9, 1.13e−10, 2.79e−8, 1.44e−6, 1.77e−5 and 1.51e−4. The apparent minimum near .3882 merits a resolved scan. The three largest predictions correspond to short-run integrated r=200 fluxes over t=1600 of .00227, .0270 and .216. Their products P×1600 are .00230, .0283 and .241. These are exploratory comparisons only, with preloaded outgoing fields, no long-window or grid control. The strong branch shows that weak early oscillation alone need not imply negligible radiation.

## Limit on the matter interpretation

The radial runs deliberately suppress the y-dependent modes of the larger cell. R470 reports transverse growth for the .394592 native profile. Any claim of stable matter in the larger model must account for those modes separately. Small radial emission and dynamical stability are different observables.

## Strong-branch radiation minimum

On a 13-point grid from .3870 to .3894 the power minimum falls at .3880 in all three calculations. The predicted values at the sampled minimum are 2.34×10⁻¹¹ for N=4 h=.5, 2.08×10⁻¹¹ for N=5 h=.5, and 2.03×10⁻¹¹ for N=4 h=.25. The last splits into 1.51×10⁻¹¹ for the lightest eigenchannel and 5.19×10⁻¹² for the third at 2ω, plus 6.37×10⁻¹⁶ in 3ω. The dominant channel dips below another channel. This is a candidate low-emission regime and provides no evidence of a true radiation zero. The location is limited by the .0002 spacing.

Independent drive-free time-domain test using N=4 profiles, h=.5, dt=.025 at radius 100. Fourier-project the measured velocity and radial derivative onto k=−1, sum over the five orthonormal Harper channels, and Hann-demodulate at the predicted 2ω without retuning. The outward coherent power over t=1000–6000 is 2.19e−9, 6.92e−11, 1.58e−11, 8.91e−11 and 1.97e−9 for .387, .3878, .388, .3882, .3894. The third channel at .388 contributes 1.04e−12 against predicted 5.19e−12. The lightest contributes 1.48e−11 against 1.51e−11. Moving the time window to 500–4500 or 2000–6000 changes the measured total at .388 by <0.1%. The observed dip is robust in this probe. Its exact depth, full broadband loss and location in the continuum remain uncertain.
