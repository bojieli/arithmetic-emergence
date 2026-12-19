# A tuned breathing mode suppresses its fundamental radiation and still leaks matter

**The model can nearly eliminate radiation at one frequency. A finite oscillation still radiates at twice that frequency, and matter escapes at three times the frequency.** A perturbation calculation predicts the outward matter power, including its strong dependence on oscillation amplitude. In four checks across two grids the measured local power agreed within 2% on the matched window.

These results apply to the spherically symmetric reduced equations of [R346](../../round346/matter/README.md), with prepared equilibria. They concern damping of a perturbation. A loss of oscillation energy can leave a bound remnant. We did not demonstrate complete disappearance, permanent nonlinear oscillation or stability of a mobile particle.

## 1. What cancels?

In units with unit radial action and scalar speed one the equations are

    i u_t = −u_rr − vu/r,
    v_tt = v_rr + |u|²/r − N⁶v⁵/r⁴.

N changes the strength of the nonlinear interaction. [R350](../../round350/source/report.md) found that the two scalar source terms nearly cancel in the main outgoing wave when a stationary matter profile is dilated at N≈1.084. We asked whether this is a property of a linearized oscillation and how long a finite oscillation lasts.

Write the equilibrium as u=exp(−iμt)U, v=W. A small disturbance propagates at frequency ω with time dependence exp(−iωt). An outgoing mode with −Im(ω)>0 decays in amplitude. At grid spacing .0625 and radius 960 the calculated damping rates were 1.258×10⁻⁶ at N=1, **1.746×10⁻¹⁰ at N=1.084**, and 4.537×10⁻⁷ at N=1.125. The tiny central rate is resolution sensitive. At .125 it was 2.202×10⁻¹⁰. The flux identity in the [derivation](derivation.md) agreed with all 36 complex calculations to better than 10⁻¹³ absolute.

We then imposed a real standing-wave boundary condition and sought an N where the wave's last spatial derivative also vanished. With outer radius 480, the cancellation points at h=.5, .25, .125, .0625 and .03125 were 1.0808855, 1.0826023, 1.0830280, 1.0831342 and 1.0831607. Extrapolating the two finest by h² gives **N≈1.08317 and ω≈.0330873**. Changing the radius from 240 to 480 shifted the finest value of N by less than 2×10⁻⁷. At that resolution and R=480 the two normalized source contributions were +.123581457284 and −.123581457287 at the scalar wavenumber. This is strong numerical evidence for a tuned, localized linear oscillation at a frequency where scalar waves can propagate. Existence of an exact mode on the infinite domain has not been proved.

## 2. Does the long run measure the linear lifetime?

We dilated the equilibrium matter profile by 3% at fixed action and left the scalar field unchanged, then evolved without forcing through t=4800. The outer radius was 5200. At N=1.084 and h=.25 the outgoing scalar velocity amplitude at the fundamental was 1.75×10⁻⁷, much smaller than the 9.71×10⁻⁶ at N=1. The second harmonic at N=1.084 reached **4.46×10⁻⁷**, larger than its fundamental. These measurements use detector radius 200 and retarded time 1000–4000. The stationary launch residual at twice the frequency was 5.79×10⁻⁹ for N=1.084. At h=.5 the dilated launch gave 4.36×10⁻⁷ and 4.62×10⁻⁷ for its first and second harmonics. The exact cancellation shifts with resolution.

We measured the oscillating part of the action within radius 10, denoted A. The ratios of late to early amplitude were .959, .921 and .913 in ascending order of N, comparing 3000–4800 to 600–2400. These changes are too large to infer the tiny linear damping rate from them. Dilation excites other modes and an initial adjustment. Slow matter can still arrive at a distant detector during the nominal late window. At N=1.084 the integrated matter energy current over 1600–4800 was −8.83×10⁻⁹ at radius 100 and +2.69×10⁻⁷ at 800. This launch does not give a unique late loss rate.

## 3. Can the nonlinear losses be predicted?

At the mesh-specific cancellation, −μ≈.079. A scalar wave can propagate at every positive frequency. Matter at frequency μ+jω requires μ+jω>0 to propagate at infinity. The first allowed positive integer j is **three**. Solving the forced second and third harmonics predicts

    scalar velocity amplitude at 2ω ∝ A²,
    scalar velocity amplitude at 3ω ∝ A³,
    outward matter action and relative energy currents ∝ A⁶.

The relative energy is E−μ∫|u|²dr. Each escaping unit of action at that harmonic carries relative energy 3ω. The calculated proportionality constants are independent of measured amplitudes. The prediction assumes a small oscillation of the selected mode. The third-order calculation followed the first observed cubic scaling, and the finer-grid runs provided a separate check.

The first prediction failed quantitatively with a launch containing only the linear eigenvector. At h=.25 and A near .01 the expected second-harmonic scalar velocity divided by A² was .00013449. We measured .000832 over retarded times 1000–4000. Another calculated mode near .066667 lies just .000457 from 2ω. Its beat period of about 13,750 is far longer than the record. Starting the linear eigenvector alone leaves an initial discrepancy of order A² that could excite such modes.

We changed the preparation by adding the theoretically calculated static and second-harmonic corrections. No drive was applied during evolution. With the same .01 target the measured coefficient fell to .0001525. At .005 it fell to .0001404. Over the two core windows the corrected runs gave amplitude ratios 1.00043 and 1.00003. The near constants are encouraging. They do not measure the much smaller decay directly.

## 4. Independent checks of the escape channel

At h=.25 the third-order calculation gave matter power .05419 A⁶. With the corrected preparation, at radius 200 over 1600–4800, the measured coefficient was .05201 at A≈.010 and .05335 at A≈.005. Power divided by action current was .099295 and .099381, close to 3ω≈.0993. Detector radius 400 gave coefficients .05276 and .05619. At radius 100, the smaller signal changed sign over this interval. At 800, delayed arrival affected the estimate. We therefore rely on the intermediate detectors.

For a matched resolution test we repeated both preparations at h=.125 through time 2400 and checked the local currents over 1600–2400 at radius 200. The measured power divided by the independently calculated power was .989 and .982 at h=.25, then .991 and .995 at h=.125. The smallest fine-grid power was 8.75×10⁻¹⁶, compared with 4.47×10⁻¹⁹ on the unperturbed fine-grid control. The scalar velocity amplitudes measured over retarded times 400–2200 were within 6% of the second-harmonic and .6% of the third-harmonic predictions in these four checks.

The comparison uses **local currents**. In the .01 corrected run at h=.25 the maximum stored-energy plus integrated-flux discrepancy at radius 200 was 1.12×10⁻⁸, larger than the 1.66×10⁻¹⁰ late matter export. Subtracting total energies cannot resolve that small loss. The direct current, its ratio to action transport, resolution checks, stationary controls and perturbative calculation provide distinct checks, all within the same model.

## What this establishes

At the tuned linear frequency two contributions to the outgoing scalar wave cancel. Nonlinear oscillations open other channels. On the finest frequency grid the predicted second-harmonic scalar power is about 3.7×10⁻⁹ A⁴ and the third-harmonic matter power about .0567 A⁶. The lower power of A wins in the zero-amplitude limit at exact tuning, but the matter coefficient is much larger. This explains why matter leakage can dominate at the tested amplitudes. Detuning can restore a leading scalar loss proportional to A². These are leading channel estimates. No full nonlinear decay law has been verified.

The next discriminating test would isolate the neighboring pole over several beat periods and track the complex amplitudes of both modes, matter loss and the changing equilibrium. Even a successful radial lifetime prediction would leave nonspherical perturbations and the microscopic dynamics open.

[Initial protocol](protocol.md) · [Second order](second.md) · [Preparation change](correction.md) · [Third order](third.md) · [Refinement](refine.md) · [Derivation](derivation.md) · [Data key and replay](columns.md)
