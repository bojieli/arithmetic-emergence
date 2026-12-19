# R478 · A finite radiation minimum and an independent internal instability

**The radial minimum survives a total-energy test. It does not stabilize the internal y modes.** This is the orig interaction, with a prepared radial core from R466. The narrow feature concerns emission at a given input frequency. There is no evidence that an object evolving freely from other initial conditions is attracted to this frequency.

## Where the minimum lies

At fixed harmonic cutoff N and harmonic-balance mesh spacing h, solve at 21 frequencies spaced by .00002 from .38776 to .38816. Sample minima and the interpolated half-width between points where the total first doubles are below. No curve fit or recentering was used. Time-domain rows instead use nine frequencies with spacing .00004, unforced integration h=1 dt=.025 and a Hann window from 4000 to 12000.

| calculation | sampled ω | minimum power | half-width |
|---|---:|---:|---:|
| balance N=4 h=.5 | .38792 | 1.50e−11 | .0000954 |
| balance N=4 h=.25 | .38794 | 1.57e−11 | .0000969 |
| balance N=5 h=.25 | .38796 | 1.51e−11 | .0000953 |
| coherent waves at r=200 | .38798 | 1.49e−11 | .0000949 |
| full current at r=100 | .38798 | 1.75e−11 | .0001018 |
| full current at r=200 | .38798 | 1.90e−11 | .0001061 |
| energy deposited in absorber | .38798 | 1.89e−11 | .0001050 |

The shift with discretization and truncation is several grid points, so report a center near .38795–.38798, not an exact optimum. The width is about 0.025% of ω on each side. By comparison, at .387 full outward current is 2.15e−9 and the 2ω projection is 2.15e−9. The effect is substantial but confined to a small range of preparations.

## What is left at the bottom

The total current is −4πr² times the internal average of velocity times radial derivative. The simulation integrates it at every time step. We average the derivative of the resulting cumulative flux with a Hann weight. Recomputing from instantaneous samples spaced by .4 gives essentially the same numbers. A spatially independent check uses cumulative work against the damping layer from r=400 to 600. Coherent powers project velocity and derivative onto counter sectors k=2j mod 5 and temporal frequency jω, with no fitted frequency. For an unnormalized complex harmonic coefficient the factor is −8π/5 after averaging the counter index and summing orthonormal x eigenmodes. Summing spectral cross products of sqrt-Hann-weighted data over all frequencies and sectors reproduces the sampled current by Parseval. That identity checks normalization and is not independent physical evidence.

At .38798 in the main run, the coherent second harmonic in the **lightest eigenchannel contributes 1.47×10⁻¹¹**. The normally dominant third eigenchannel has fallen to approximately 2×10⁻¹³. At .388 on the finest time and space combination the lightest channel is 1.48×10⁻¹¹, the third 2.68×10⁻¹², and the coherent third temporal harmonic is only about 7×10⁻¹⁶. The first temporal harmonic is evanescent and its tiny finite-surface estimate changes sign with the window. The fourth and fifth harmonics are negligible here. Neither an apparent zero of a single amplitude nor a small coherent flux proves a vanishing total loss.

## Numerical sensitivity at ω=.388

| h, dt | total current r=200 | absorber | coherent r=200 | lightest at 2ω |
|---|---:|---:|---:|---:|
| 1, .05 | 3.27e−11 | 3.46e−11 | 1.58e−11 | 1.43e−11 |
| 1, .025 | 2.02e−11 | 2.03e−11 | 1.61e−11 | 1.45e−11 |
| .5, .025 | 2.04e−11 | 2.05e−11 | 1.58e−11 | 1.48e−11 |
| .5, .0125 | 2.47e−11 | 2.48e−11 | 1.75e−11 | 1.48e−11 |

The total loss is resolved in sign and scale. It is not converged to percent accuracy. In particular the trend with step size is nonmonotone. Shortening the time window to 8000–12000 shifts the finest-grid total at r=200 from 2.47e−11 to 3.46e−11, while the coherent projection stays within 0.1%. Near-zone storage, small excitations of additional modes and sensitivity to launch errors limit the precision of the total.

The fine h=.5 dt=.0125 follow-up at .38794, .38798, .38802 gives total 2.32, 2.28, 2.80 times 10⁻¹¹ and coherent 1.60, 1.57, 2.06 times 10⁻¹¹. The two central frequencies are effectively unresolved on this criterion.

## Stability test and a delayed radial failure

A separate instability is visible just outside the dip. At .3894 the 2ω component remains ~2.0×10⁻⁹ but the total exceeds 10⁻⁸. A second line near angular frequency .76887 in the same counter sector is visible on all three tested meshes. At h=1 dt=.025, the total flux rises from 1.96×10⁻⁹ over 1000–4000 to 3.27×10⁻⁸ over 8000–12000. The same increase occurs halving h or dt separately.

In unforced continuation to 40000 the .3894 radius-50 energy averaged over the first and final 5000 changes from 20.11 to 7.35. Integrated net flux through 200 reaches 10.84. Moving the absorber onset from 400 to 800 gives 7.47 and 11.24. Adding a 10⁻⁴ Gaussian perturbation in the k=1 fourth eigenchannel instead gives 7.15 and 11.33. This is substantial energy loss, with a surviving core at the end. The same unperturbed test at .38798 retains E50=20.669 to three decimals and net outward flux ~2×10⁻⁶ through t=40000. A residual sideband grows here too. An eventual instability is unresolved. These longer probes use h=1, dt=.025 and are not a continuum rate measurement.

R470's independent 125-component runs at .388 find y perturbation growth rates .001064 and .001060 on halving dt, despite nearly unchanged E100. Thus the low radial radiation and y instability coexist. The y test addresses the transverse stability of a specific internally uniform preparation. It does not rule out a different mixed orientation carrying localized matter.

## Reproduction

Run sh replay.sh using cloudml3 and the R466 files. score.txt, focus.txt and refined.txt contain cumulative and instantaneous averages. bands.txt and refinedbands.txt give sums at r=200 and signed spectra. lines.txt isolates the 2ω band. longscore.txt gives successive 5000-unit summaries of the longer runs. Their raw compressed records are archived locally, short runs are on cloudml3:/public-tools/r478. The R470 results are independent checks from the transverse lane.

At the time of writing R470 measured exponential y growth .001064 at dt=.05, .001060 at dt=.025. The eventual transverse amplitude reaches 6.375 by 24000 but E100 remains ≥20.85848 from initial 20.85882. The word instability here means departure from the uniform-y solution. Energy dispersal was not established in that run.

Replay note. Run sh replay.sh only after R466, since the setup consumes its harmonic profiles. R478 uses h=.25 N=4 R466 starts for the original five points and the same solver here for the refined grid. The signed spectral convention of longscore.py uses the complex conjugate of the k=1 convention in bands.py. The corresponding second harmonic appears at −2ω there.
