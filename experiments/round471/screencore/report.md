# R471 — Projected screened orig cores exist and still disperse

**A native preparation delays the loss but the most promising tested core ultimately loses almost all its energy inside radius 25.** For mass screening at ω=.394591845, E25/E₀ falls from .903 at t=800–1200 to .0012 at 5000–6000 (.011 on the finer simultaneous space/time run). This rules out identifying the initial plateau with lifetime. These are unforced radial classical tests of local screening prescriptions. Other profiles, sectors, perturbations or quantum dynamics remain open.

## How the cores were prepared

Adopt R466's harmonic ansatz with j rotating at jω and counter label 2j modulo 5, DC and a real fundamental, outgoing complex higher harmonics. Use 25 real fields, uniform in internal y,w, radial three-dimensional space. Add R445's local W(s) with s=mean X² at each spacetime point, μ=.2536√.1291940014. Mass uses μ²(√s−1)²/2 and CW uses μ²[s²(log s−1/2)+1/2]/8. The shift of the radial DC ghost corresponds to vacuum screening. Outer charged harmonics use the discrete outgoing or evanescent root at the vacuum. No pin. Kernels use harmonic convolution for the quartic and phase quadrature for W. The N=8 runs use 100 phase points. Doubling changes projected forces by <2×10⁻¹⁷. Directional Jacobian tests including partially switched rules agree to 4×10⁻⁹.

At N=2, interpolation from rev to orig stalled. Starting with unscreened R466 orig profiles, continuing the lift and then descending ω worked for CW. The N=6 mass branch stalled near .336 even at half spacing and doubled R. Interpolating CW→mass at .33 succeeded for both N=6 and 8. Thus an unsuccessful continuation path would have been a misleading negative result. This does not prove connection to the same sheet at higher frequencies.

## Residual and power

Projected residual maxima <10⁻¹⁰. The remaining defect is physical in the approximation. The imaginary fundamental is excluded to permit a steady outflow. Higher harmonics are truncated. The table reports volume-weighted RMS norms over internal cells and phase, integrated in space in quadrature. The switched column measures the new harmonic forcing on a rev profile at matched ω. It excludes its spatial discretization error. N=8, h=.25, R=120.

| lift, ω | switched forcing | imaginary fundamental | harmonics 9–24 | outgoing power | measured net E50 export |
|---|---:|---:|---:|---:|---:|
| mass .33 | 1.1873 | .03862 | .02579 | .007739 | .09194 |
| CW .33 | 1.1430 | .02322 | .01626 | .003953 | .06480 |
| mass .37 | .76358 | .03606 | .00257 | .006435 | .01983 |
| mass .394591845 | .46652 | .02978 | .000039 | .004445 | .00275 |
| mass .407 | .26217 | .00499 | .000122 | .000943 | .07360 |

The non-polynomial lift has harmonics beyond 24, excluded from the stated band. Steady outgoing power uses each vacuum open channel's discrete wave number and boundary amplitude. It equals the work of the unsolved quadrature to within 10⁻⁸ absolute. This checks normalization, not a prediction that the unforced state maintains that power. For CW .33, N=6 power changes from .00431814 to .00431815 on doubling R and .00401795 on halving h. The measured column is the net energy lost inside 50 between windows 100–200 and 800–1200 divided by 850. There is no damping inside that sphere. It includes relaxation and transport. At .407 even the initial E25 is only 24% of total energy. The broad shape is a poor comparison to compact objects. The projection error and steady flux alone are poor predictors of retention.

## Unforced evolution

Use R463's finite-volume leapfrog solver with file-based starts. Taper the higher harmonics over radii 60–80, evolve under orig, R=300, damping outside 150, h=.25, dt=.05 by default. Energies include kinetic, gradient, quartic and lift terms. All windows exclude the left endpoint. Match rev-prepared controls either at fixed ω or by solving for ω at the same initial total energy before evolving under orig.

| lift, ω | N | E₀ | native E25/E₀ at 800–1200 | switched at same ω | switched at same E |
|---|---:|---:|---:|---:|---:|
| mass .33 | 8 | 127.471 | .293 | .180 | .113 |
| CW .33 | 6 | 103.489 | .382 | .121 | .159 |
| mass .37 | 6 | 75.570 | .653 | .0207 | .132 |
| CW .37 | 6 | 66.759 | .657 | .0201 | .232 |
| mass .394591845 | 8 | 47.996 | .903 | .0130 | .222 |

The .33 switch duplicates R463. The matched ω cases carry unequal initial energy. The matched E comparison changes frequency and shape. For mass .33 the N=6 native result is .187 compared to .293 at N=8, so the late fraction there is not converged. For CW .33, N=6 halving dt gives .338 and halving both h and dt gives .375. For mass .37, corresponding results are .630 and .643. These tests support a substantial preparation effect and substantial subsequent loss.

### Longer run at mass .394591845

| evolution h, dt or control | E25/E₀ at 800–1200 | 2000–3000 | 5000–6000 |
|---|---:|---:|---:|
| .25, .05 | .9031 | .2134 | .00116 |
| .25, .025 | .9033 | .2289 | .00375 |
| .125, .025 | .9024 | .3561 | .01101 |
| .25, .05, taper at 95 | .8975 | .2128 | .00115 |
| .25, .05, same E switch | .2220 | .1541 | .13225 |
| .25, .05, same ω switch | .0130 | .00231 | .00337 |

Initial retention is robust. The later detailed timing and residual fraction have substantial discretization sensitivity. Peak relative energy-plus-damping-work error is .000142 for baseline, .0000226 for fine. The late reversal against the equal-energy control makes a generic lifetime improvement particularly difficult to claim. A persistent low-energy remnant is not excluded.

## Replay

Run `R445=../../round445/screen R466=../../round466/native sh replay.sh` from this folder with SciPy, NumPy, g++ on a Linux CPU host. Remote defaults refer to neighboring directories on cloudml3. Scripts use up to six CPU workers. R466 seeds are strong_0.37_4 and fine_0.394591845_4 and fine_0.407_4 NPZ. R445 supplies full-mass h=.25 binding seeds. Logs and all 38 time histories plus principal NPZ files are copied back. Run `python3 score.py` to read time histories. Columns after filename are E₀, mean E25/E₀ at 100–200 and 800–1200, mean E50/E₀ at 800–1200, export rate, maximum relative energy budget error. Longer runs add E25/E₀ at 2000–3000 and 5000–6000, E50/E₀ at 5000–6000 and net export rate between these windows. All jobs complete.
