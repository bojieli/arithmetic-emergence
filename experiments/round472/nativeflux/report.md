# R472 • Native orig radial profiles through 100000

**All three R466 powers pass the quantitative test after correcting a low-velocity absorber problem.** No pinned background, continuous charge projection, velocity forcing or charge threshold is used. All 25 radial fields evolve under orig. The source profiles solve a four-harmonic outgoing approximation, not the exact time evolution. A pre-existing second-harmonic tail tapers from 200 to 280. h=1 and integrated current through 500 use the R458 implementation. These preparations change the initial energy relative to the same-frequency revised profiles.

## Main test

Use the difference in mean cumulative flux between [90000,100000) and [10000,20000), divided by 80000. Column labels give absorber start and step. Layer width 200, peak drag .5. Predicted powers use the outgoing harmonic ghost, with no fit to the time data.

| initial ω | predicted power | ratio 800/.05 | ratio 800/.025 | ratio 1200/.05 |
|---|---:|---:|---:|---:|
| .394591845 | 5.9189×10⁻⁹ | .97443 | .98297 | .97428 |
| .4089 | 3.16498×10⁻⁷ | 1.13527 | 1.46509 | .72057 |
| .412 | 1.49478×10⁻⁹ | 1.02569 | 1.00794 | 1.02663 |

At .394592 and .412 agreement is within 2.7% in every row and shifting the averaging windows leaves it within 3%. There is genuine outward transfer while the cores persist. The smallest observed E250 over the three settings remains above 99.75%, 99.43% and 99.90% of initial finite-grid energy respectively. These results apply to radial symmetry and a specific initial preparation. The long-term transverse fate is outside this experiment.

At .4089 the last successive 10k block averages yield power ratios 1.446, about 1.6 and about .22 respectively. The location of the boundary matters much more than phase smoothing of the averaging windows. Positive net outward transfer is clear, but the nominal prediction fails the 10% criterion with this layer. See long_results.txt, long_phase.txt.

## Energy and I

All nine averaged energy decreases inside r=500 agree with integrated power within 0.03% of measured power. The absorber work also agrees within 0.2% for .394592 and .412. At .4089 the slow group velocity introduces storage and delay between the surface and the absorber. I is N₂−4N₁. Averaged outgoing I current times initial ω tracks energy flux to 0.2% at the same surface for all nine settings. This is appropriate for radiation dominated by the co-rotating second harmonic, carrying two units of I per energy 2ω.

Such agreement does not establish an exact Noether symmetry. I varies strongly with sampling phase. The much smaller difference between integrated I current and the decrease of interior I is especially sensitive to tapering. For .394592 a Hann taper gives (ΔI+outgoing I)ω divided by predicted integrated power around +.0021 to +.0027. For .412 it gives roughly +.000013 and a rectangular window even changes sign. The outgoing-channel steady torque estimated from −5P₃/(3ω)−5P₄/(4ω) would be much smaller and negative. That estimate omits any slow variation in the bound profile and charge stored in off-resonant amplitudes. No such tiny radiative torque is established here.

## Why the absorber matters

At ω=.4089 the asymptotic wave number of the newly allowed 2ω channel is only about .0157. The free radial wavelength is about 400. The R444 calibration used k≥.15. Independent monochromatic scattering is needed below that range. For uᵢ(t)∝exp(−iΩt), the damped velocity Verlet step with drag γᵢ gives the exact added imaginary diagonal 2i sin(Ωdt)tanh(γᵢdt/2)/dt² in the Helmholtz equation. reflection.py solves the banded system at Ω=.8178. Its left lead contains the incident and reflected propagating waves and the grid's evanescent solution. Two fixed zeros close the right end, reproducing the wave boundary. As a negative control γ=0 gives unit reflected power for every tested k.

| k | width 200, peak .5 | width 1400, peak .01 | width 2800, peak .005 |
|---|---:|---:|---:|
| .0157 | .42675 | 1.21×10⁻⁵ | 1.33×10⁻⁹ |
| .04 | .09188 | 2.97×10⁻¹¹ | 1.16×10⁻¹³ |
| .15 | 3.36×10⁻⁸ | 1.75×10⁻¹⁶ | 2.95×10⁻¹⁷ |

Near the actual layer the long-range scalar tail raises local k, so these free-wave values illustrate a sensitivity and do not predict exact reflection inside the nonlinear problem. This failure also limits the interpretation of earlier R458 results at weak binding.

## Replay and data

For the headline figures run python3 local.py with NumPy here. Columns are power/prediction, energy decrease/prediction, ωI flux/prediction, ω times current-corrected I change/prediction, and minimum E250/E0. The local archives store every 100-sample block's mean, minimum and maximum, first/last observations, and R466 initial binary data. This preserves the nominal analysis exactly to printed precision. The denser records at every unit time for checking the Hann and shifted-window analyses remain on cloudml3:/public-tools/r472. To regenerate there, run sh start.sh, sh fine.sh, sh thick.sh and sh half.sh successively with R466 data in ../r466. The live gates in those scripts were for limiting cores during simultaneous work. Alternatively run the Python drivers directly after compiling run.cpp and thick.cpp with g++ -O3 -ffast-math -march=native. The R466 export files native_* are used only for h and dt follow-ups. The h=1 inputs agree to 1.2×10⁻¹⁶ absolute. For prediction cross-check run PYTHONPATH=. python3 ../r472/model.py from ../r466. No GPU.

## Space and step refinement

For a time-matched check through t=40000 use Hann means over 10000–20000 and 30000–40000. At .394592 the power divided by the R466 prediction is .98256 for h=1, dt=.025, .98620 for h=.5, dt=.025, .98744 for h=1, dt=.0125 and .99109 for h=.5, dt=.0125. The corresponding last two I residuals in units of measured P/ω are +.0027649 and +.0027647. Thus this small positive residual survives space refinement under the smooth taper, even though it cannot be attributed to the predicted steady radiative torque. At .412 the ratio 1.00791 for h=1 dt=.025 becomes 1.00793 for h=.5, and 1.00338 with h=1 dt=.0125. The .4089 h=.5 standard layer check gives 1.03437 against 1.03435 at h=1. This last agreement does not control reflection.

## Corrected near-threshold measurement

The wide layers resolve the .4089 discrepancy. Over the primary 100000-unit experiment, at h=1 dt=.05, edge 800 with widths 1400 and 2800 gives predicted-power ratios .98927 and .98897. Edge 1200 gives .98891 and .98890. The measured integrated power is **3.130–3.131×10⁻⁷**. Shifted windows give 3.110–3.138×10⁻⁷. Over the shorter time-matched 40000 test, width 1400 and edge 800 yield 1.00102 at dt=.05 and .98760 at dt=.025. The strongest time refinement is limited to that shorter interval for wide layers. Absorber work is smaller than the flux through 500 because slow radiation is still filling the distant layer. The E500 loss rate agrees with the integrated flux within .03%. At 100000, the ratio of the interior change plus I current times ω to predicted power is about .000085, while the normalized outgoing I current is .9904–.9907. These conclusions use the same preparation and extraction as the first test.

All three profiles therefore reproduce their predicted positive outward power within 3% in the controlled long runs. This supports the outgoing harmonic mechanism in these preparations. It also rules out explaining the small total emission at the two outer frequencies solely as a reflecting wall. Unconditional localization and nonzero outward power coexist over this interval. No transverse sector or infinite lifetime was tested. The width-200 data near .4089 should not be used to fit a rate.
