# R701. Early radiation from the native adjacent pair

The native adjacent pair launches a pronounced wave in the mass .81765 band near the second harmonic. The selected state excites this channel much less. Direct measurements separate this early wave from the counterrotation channel in [R692](../../round692/pair/report.md). The raw early energy flow still contains a larger, variable fundamental contribution in both preparations. The forecast of second-harmonic dominance for the net excess therefore fails in the stated 50–100k comparison. Only the band-specific contrast survives.

## Quantitative test

Repeat the two native [R669](../../round669/rotation/outcome.md) launches locally, with identical Gaussian initial data and original graph indices, h=1, dt=.1 and the same R800 cubic absorber starting at 400. Repeat the pair at the original dt=.05 as well. Each trajectory ends at 100k, 1% of R669. At r=10 and 150 measure transformed field u=r(X−1), centered velocity v and gradient g=∂ᵣu−u/r. The finer run also measures at 400. Fourier transform along z and diagonalize the remaining native stiffness separately at each z momentum. With the convention exp(2πikz/5−ift), the carrier has k=2 and the direct second harmonic has k=4, represented by the negative-frequency conjugate at k=1. Compute shell power as −4π times the cell average of Re(v* g) in each spectral bin, with conjugate partners restored and a unit-RMS Hann taper. Energy and power below include 4π.

The native quadratic acceleration of a carrier Y in the mass m₁ band contains −(M/2+m₁²)Y², up to the common carrier amplitude convention. Consequently the drive of a second band is proportional to its projection of Y². Define D = mean |P₄(Y²)|² / (mean |Y|²)² with P₄ the .81765 projector at k=4. The dynamic version uses a ratio of time averages at r=10 after projection of Y onto the lowest k=2 space. The measured squared alignment compares the projected product and actual second-band field in the time and internal-space inner product.

| 50–100k, dt=.1 | Adjacent | Selected |
|---|---:|---:|
| D at launch before noise | .31311 | .005833 |
| D during evolution | .25926 | .007933 |
| Squared alignment | .755 | .858 |
| Mean squared core second band, 4π included | .01057 | .000606 |
| r150 second-band power, all frequencies | 4.630e−7 | 8.112e−8 |
| r150 second-band power above vacuum threshold, outgoing sign of harmonic | 5.571e−7 | 6.099e−8 |
| r150 R692 channel, .35944 mass and absolute frequency .387–.427 | 1.612e−11 | 3.590e−13 |
| r150 lowest carrier band power | 2.624e−6 | 3.702e−6 |
| r150 total power | 3.114e−6 | 3.809e−6 |

Signed net power may lie below its superthreshold part. The raw rectangular window gives pair and selected second-band powers 1.283e−6 and 4.885e−8. The corresponding totals are 5.489e−6 and 1.397e−6, reversing their ranking. The spacing of early halo passages and changes in stored energy matter. The native pair also has a large timestep sensitivity at fixed times. At 90k, dt=.1 gives E150=11.511 versus 11.381 archived. The comparison is qualitative across timesteps.

## Exterior and frequency check

For a component of vacuum mass m write Ω=2 sin(f dt/2)/dt and S=sin(f dt)/dt. The discrete vacuum threshold is |Ω|=m. The local mass also depends on the uniform shift of the field. As a check, use only the displacement spectrum at r400, fix the mean transformed monopole U there and approximate the exterior mass by m(1+U/r). For each frequency solve the damped second-difference radial recurrence from the Neumann wall inward. If η=u₄₀₁/u₄₀₀, predicted power is proportional to S Im(η)|u₄₀₀|² with the same cell normalization. This omits the fourth-order correction, inhomogeneous mode mixing and time dependence of U. The measured power independently uses v and g. Hypothetical later damping onsets fix u₄₀₀ and retain a 400-unit layer. Their estimates are conditional responses, sensitive to narrow resonances. Full trajectories would change the supplied spectrum too.

The dt=.05 trajectory matches all 201 archived E150 samples through 100k to 1.52e−7 absolute. D=.2704 and alignment²=.756. During 50–100k at r400, U=−.8853 lowers the nominal local threshold from .817707 to .815897. The core peaks at .407904 and .815809. The latter lies below even the local threshold. Outward second-band power is 1.452e−6 of 4.373e−6 total. The R692 channel carries just 1.48e−11. The dominant second-band outward peak is .818825 at both radii.

| r400 second-band power ×10⁶, absolute frequencies .801–.833 with k=4 at positive frequency | Measured | Exterior model | Set U=0 | Start damping 1200 | Start damping 3200 |
|---|---:|---:|---:|---:|---:|
| Above vacuum threshold | .7545 | .7548 | .4716 | .7516 | .7589 |
| Below vacuum threshold | .6978 | .7250 | .0395 | .0705 | .0024 |

The mean-field exterior predicts total band power to 1.9% and identifies a strong sensitivity to the absorber. About half the wave reaching this layer lies below vacuum threshold and could return in a larger domain. Above threshold the same channel carries .7115e−6 at 150, close to .7545e−6 at 400. The two radii sample different retarded times. Power at 400 above threshold falls from 2.400e−6 in 30–60k to .662e−6 in 70–100k.

After examining the coarser results I tested whether a lower carrier sideband could select the escaping line via 3f−f_low. For dt=.05 the strongest carrier and the .404763 sideband predict .818950, one bin from .818825. The ±.00025 window contains 61% of superthreshold power. The other prediction .816311 is subthreshold. The coarser pair's strongest escaping peak misses both of its predicted windows, which together contain 35%. This is a tentative line assignment. A controlled perturbation of the lower sideband would be needed to establish the mixing pathway.

## Limits of extrapolation

In the actual R669 archive, E150 falls by .75960 from the 200–300k mean to the 1.2–1.3M mean. During this interval potential-energy RMS decays at a fitted −.557e−6. Applying R692's commuting conversion 4π × 3.466e−6 × Var(V) to native potential fluctuations would give only .0000518 loss. The next million loses .58232 versus .0000256 from that conversion. This is a scale comparison only. The native coupling coefficient could differ, and the archive cannot identify frequencies without aliasing. Potential RMS grows later at +1.867e−6 over bins centered at 2.25–3.25M. A second instability remains possible.

A useful next check is the same fine pair and selected detector at 0.25–1.25M with damping starts 400 and 1200. Compare signed superthreshold and subthreshold fluxes through 400 with actual loss once assembly transients have declined. These data establish an early graph-selective channel only. They cannot assign all late losses or certify stability in unbounded space.

## Reproduction

Run `sh replay.sh` here using clang++ on Apple silicon and the R408 Python environment or set PYTHON to a NumPy and SciPy executable. The script regenerates temporary raw data. See [chronology](protocol.md), archived and matched spectra (`spectra.log`), product projection and line measurements (`coupling.log`), fine run (`fine.log`) and exterior spectrum (`exterior.txt`). The two dt=.1 spectral files save z, mass, signed frequency, measured power, a vacuum plane-wave approximation and core squared displacement for bins with absolute power above 1e−12 or squared displacement above 1e−11.
