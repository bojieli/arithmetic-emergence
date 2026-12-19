# R983 | Width dependence of an equal neutral impulse

**All three clocks stay close to the point speed. The spread does not decrease monotonically as the drive slows.** At radius 36 the largest across-clock spread is .079% of the impulse for the stress estimate and .227% for the energy centroid. Both remain below the 1% target. Changing which edge is held fixed can reverse the ordering of the clocks.

There is a related exact result under stronger assumptions. For an eternal periodic localized solution, the full first-order external impulse from a neutral plane step depends only on its integrated gradient and the energy divided by vacuum amplitude. The argument below combines [R670](../../round670/boundary/report.md) and [R697](../../round697/passive/report.md). It concerns a force integral. It does not guarantee equal finite-region velocities for radiating clocks.

## Velocity response

Launch the same neutral-stripped W, M and P as R945. Replace the clamped quintic step by S(t)=s((t−225)/w), with s(u)=10u³−15u⁴+6u⁵ on the unit interval. The incident field per impulse is −[S(t+z)−S(t−z)]/2 in wave-speed-one units. The center gradient integrates to −1 at every width. Compare the interval 105–305 after the final edge at the center. Use the [R972](../../round972/energy/report.md) dipole response and spherical estimators at physical radius 36, h=.5 and step .04. Divide speeds by the impulse and report the range as a percentage of impulse. Width 150 uses the R972 record.

| Width | Interval | Stress W | M | P | Stress range | Energy centroid range |
|---:|---|---:|---:|---:|---:|---:|
|150|480–680|1.000196|.999630|.999644|.0565%|.1159%|
|300|630–830|1.000370|.999620|.999585|.0785%|.2267%|
|450|780–980|1.000404|.999840|.999772|.0632%|.1979%|
|600|930–1130|1.000336|1.000105|1.000043|.0293%|.1082%|

The stress estimate solves the translated and boosted spherical moment equations for the velocity at each time and averages it. The centroid fits a slope after subtracting the moving-edge contribution from its denominator. The raw volume momentum divided by energy gives a range rising from .060% to .278%. It includes the pressure and boundary effects removed in the stress calculation. All are perturbative derivatives at zero drive amplitude. They share initial fields and evolution.

* At R28, R36 and R42, the maximum absolute deviations over all primary runs are .072% for stress and .234% for the centroid. The largest ranges are .123% and .361%. Halving the time step changes stress speeds by at most .000028 and centroid speeds by .000057. Coarsening to h=1 at widths 300–600 changes speeds by up to .000212. The small residuals deserve caution. Halving the time step yields stress ranges .0561%, .0786%, .0632%, .0292%. 
* Holding the last edge fixed at 825 and measuring 930–1130 gives stress ranges .0469%, .0177%, .0113%, .0293% in increasing width order. W is slowest at widths 150 and 300. With the original launch times but the same late window, stress ranges are .0481%, .0531%, .0475%, .0293%. The centroid ranges in that comparison increase from .0064% to .1082%. Slower drives also change which part of the evolving unforced orbit contributes and how long the body coasts before measurement.
* The isolated scalar field initially vanishes. A launch with a prepared Coulomb tail or a stationary body prepared in the distant past constitutes a different test. The common wave speed is imposed. No finite-amplitude or microscopic universality follows.

Per-clock measurements (`scores.txt`) and comparisons (`summary.txt`) include time-averaged conservation residuals for energy, momentum and energy moment divided by mean enclosed energy. At step .02 and radius 36 their maxima are 3.3×10⁻⁹, 1.4×10⁻⁶ and 1.2×10⁻⁵.

## Why the total impulse can be exactly independent of width

Work in the canonical continuous 3+1 theory. Let F=⟨s·∇V(X)⟩ be the projected scalar source on the isolated solution, with vacuum ρs. Subtract the prescribed free incident field εs b from X, keeping the full potential in the stress. The momentum balance in R697 gives external force density −ε F ∇b to first order. For the step above, with p=S′, the axial force integrated over all space and time per ε is

    I = ½ ∫ F(t,x) [p(t+z)+p(t−z)] d³x dt.

Suppose the unperturbed solution satisfies R670's periodic finite-energy assumptions with period T and integrable scalar source over a period. Set Q to the period-averaged spatial integral of F. For either sign define H±(u)=∫F(u∓z,x)d³x. These T-periodic functions are integrable over one period by the source assumption. The nth Fourier coefficient is a spatial Fourier transform of Fₙ at ±nω along the axis, with ω=2π/T. R670 shows that every nonzero coefficient vanishes. Otherwise the scalar equation would force an L² pole on the light sphere. The zero coefficient equals Q=E/ρ by the periodic energy identity. Hence H±=Q almost everywhere. Integrating against any bounded compactly supported p gives

    I = (E/ρ) ∫ p(u) du.

This is R670's uniform phase statement applied to the external force of R697. It does not require slow forcing, spatial spherical symmetry or a particular phase. The result is conditional on the existence of such an isolated periodic solution. Identifying I with the momentum of a measured body requires accounting for outgoing stress, initial data and the chosen aperture. Infinite planes are idealized imposed drives. An imposed compensating step later would also contribute to the full impulse.

## A scalar prediction for the actual finite launches

For launch time zero, extend F by zero at negative time. For spherical sources divide I, energies and integrated sources by the same 4π. Angular integration gives

    I = ∫₀^∞ dt ∫₀^∞ dr (r/2) F(t,r) [S(t+r)−S(t−r)].

The scalar initial displacement and velocity vanish by preparation. The retarded free Green function applied to the full nonlinear source gives the outgoing waveform q(u)=lim R[1−⟨X(R+u,R)⟩] as R→∞. Its source integral has kernel (r/2) times the indicator of |u−t|≤r. Interchanging integrals gives I=∫q(u)p(u)du whenever convergent. This is a scalar prediction from the unforced evolution. It does not use the driven trajectory. For these checks integrate the volume source through 1150 and sample the outgoing wave at radii 150, 200, 250 and 300 in wave units, h=.5 and step .04. At 300 the two calculations agree to less than 1.7×10⁻⁶ of the launch energy across the 12 comparisons. The finite-radius and finite-time tests do not bound all later contributions.

Initial energy includes the energy later carried out by the detached scalar transient. Estimate its radiation loss by L=∫q′(u)² du over the available waveform. This follows from the leading outward energy current of a massless spherical wave. It leaves the Coulomb tail energy in E−L. The ratio I/E at width 150 is .98635 W, .96658 M and .96588 P. Using the remaining energy makes a large difference.

| Clock | Launch E | Scalar L | I/(E−L), w150 | w300 | w450 | w600 |
|---|---:|---:|---:|---:|---:|---:|
|W|.900538|.012324|1.000036|1.000017|.999999|.999984|
|M|1.498718|.049391|.999524|.999643|.999896|1.000130|
|P|1.507457|.050784|.999549|.999602|.999820|1.000064|

Volume and waveform checks (`validate.txt`). This exploratory energy budget excludes massive radiation losses and the driven first-order momentum of debris. The ratio is a diagnostic, distinct from the finite-sphere stress estimator. Earlier R931 data (`lost.txt`) at h=1 and step .125 shift the adjusted ratios by about .0003. Interpreting the last digits as physical would be unwarranted. The radiation correction explains the scale of the percent-level raw mismatch without fitting a separate charge for each receiver.

Run `bash replay.sh` to rescore, or `bash replay.sh full` to regenerate the new trajectories with clang++ and the local R408 Python environment. The launch controls use stored R972 width-150 records. No production data were changed.
