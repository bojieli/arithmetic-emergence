# R481. Diffuse waves concentrate without charge, but miss the rotating waveform

**A diffuse, initially resting scalar cloud can concentrate under orig with no pin and no initial static attraction field.** For the real Gaussian the fraction of all initial energy inside radius 50 grows from 8.1% to a mean of 60.3% at t=10000–12000. Precisely the same preparation with the local cell mean held fixed falls to 0.41%. Changing the quadrature produces rotating clouds, which also concentrate. None of the diffuse launches settled into the R466 rotating waveform under the specified tests. A persistent concentration and a particular periodic object are different conclusions.

## Experiment and scope

Use all 25 fields of the y,w independent radial continuum model. No uniform-mode pin, no reduction of the orig interaction to a frequency list, no forcing during evolution. The center is regular. A cubic absorbing layer acts far outside the core. This imposes asymptotic vacuum conditions. The Gaussian starts are localized, coherent and centered with a preselected internal species. This is an isolated collapse test. It supplies neither a random gas nor a homogeneous cosmology. Radial symmetry forbids angular breakup and the suppressed internal directions can be unstable (R470).

The control solution is R466 N=4, ω=.394591845. Deform its width, remove or reverse the second harmonic, or start from R466 N=1 (rev shape at the same frequency). Match energy by scaling both X−1 and velocity by the same constant. Thus the label rev refers to the preparation only. This rescaled N=1 profile is distinct from R466's energy-matched frequency continuation. The neutral outgoing pulse control adds u=r(X−1)=.4 exp[−(r−30)²/50] equally in every field with u̇=−∂ᵣu, followed by the same energy matching. The pulse tail at r=0 is tiny and uses a regular grid cutoff.

For Gaussian starts take the lightest k=2 cell eigenvector eₓ with mean square one, A∝eₓ exp(4πiz/5) exp[−(1−ib)r²/(2W²)], X=1+Re A, P=m Im A with m=.41562694. The chirp b is 0, −2 or +2, the last two giving inward or outward initial current. The real variant sets P=0 and rematches total energy. No initial neutral response is supplied. Under orig the y-independent reduced equations commute with z→−z, since the two counter hops are ±x. With P=0 and even X, the field stays even. The sine-kernel charges including N₁, N₂ and I=N₂−4N₁ therefore vanish pointwise, irrespective of how the energy moves. The exact symmetry does not protect the concentration from dispersing. A follow-up adds 0.001 times the rotating momentum before rescaling.

Energy is matched to 18.24275249 within 10⁻⁹ in the baseline sphere. A distant layer includes more of the static native tail, so its common target is 18.24870384. The linear wave control reuses precisely the nonlinear input, giving E=18.24268013 with the quadratic energy. The frozen controls subtract the local cell-average acceleration and retain the other nonlinear interactions. All use the same radial stencil and current of R472.

## The primary test

At radii 2,6,…,50 record r times the internal Fourier amplitudes at every unit of time. Fit the single carrier frequency maximizing the summed squared norm of the first co-rotating component over all radii and x labels in each disjoint 2000-unit window. The relative RMS residual r₁ is the norm left after subtracting that single-frequency component divided by the full first-channel norm. Then demodulate at exactly twice the fitted frequency, align one time origin from the first harmonic on x=0, and compare both complex radial vectors to the independently calculated four-harmonic solutions. The d₁ and d₂ errors divide by the respective template norms, with no amplitude fit or independent phase for the second harmonic. The template grid uses h=.5, R=320 or 800, nominal Δω=.0005 and cubic interpolation. Newton did not converge at .3975 and .3980. Therefore near .397–.3985 the shape errors are provisional. Outside the grid .3915–.4085 they are omitted. This does not affect the negative classifications based on r₁ alone.

The predeclared cuts were E50/E₀≥.25, r₁<.05, d₁ and d₂ both below .10. Late averages use t=10000…11999 with endpoints excluded at 12000. Integrated net outward flux at 200 includes the transient, divided by total initial energy. The small native number is subject to numerical error. These are not lifetime estimates.

| Preparation | ω measured | E50/E₀ | r₁ | d₁ | d₂ | flux/E₀ |
|---|---:|---:|---:|---:|---:|---:|
| native | .39460 | .982 | .00046 | .00031 | .00270 | .000004 |
| width ×.90 | .39475 | .979 | .125 | .010 | .042 | .00018 |
| width ×1.10 | .39477 | .979 | .109 | .008 | .025 | .00049 |
| second removed | .39429 | .953 | .180 | .081 | .119 | .025 |
| second reversed | .40582 | .547 | .580 | .300 | .492 | .328 |
| rescaled rev start | .39640 | .875 | .316 | .147 | .289 | .083 |
| Gaussian 12 | .39883 | .810 | .255 | .158 | .848 | .142 |
| Gaussian 25 | .39848 | .863 | .194 | .101 | .627 | .074 |
| Gaussian 50 | .40175 | .755 | .378 | .116 | .271 | .145 |
| Gaussian 100 | .40553 | .587 | .325 | .094 | .191 | .149 |
| inward 50 | .40556 | .624 | .303 | .069 | .229 | .271 |
| outward 50 | .40814 | .463 | .295 | .094 | .193 | .382 |

The first and second shapes can match well in the coherent component while substantial sidebands remain. Widening by 10% leaves an aligned second harmonic phase offset of −.003 radians but a residual at 2ω of .243 relative to the full second-channel signal. The unperturbed native residual in this channel is .042, partly because higher harmonics can alias into the same counter sector. Reversing the second initial component is much more disruptive than deleting it.

In the follow-up, both +2% width and the outgoing neutral pulse met all cuts in the first window and every later one. Their late r₁ were .0255 and .0306. This establishes nearby persistence, not entry from outside the tolerance. Width +5% missed the cut with r₁=.0598 despite d₁=.0039 and d₂=.0088. In 25 windows through t=50000 that preparation had minimum r₁=.0564, or .0560 with the distant layer. At +10% the minimum was .0975. No persistent transition into the classified family appeared.

## Convergence and outgoing boundary

Baseline h=1, dt=.05, cubic drag starts at 600 and spans 600 with peak .08. The distant variant starts at 1200 with width 1400 and peak .01. The R472 monochromatic test at k=.0157, Ω=.8178 gives reflected power .069 and .0000121 respectively. At k=.04 these fall to .0000103 and 3×10⁻¹¹. This tests a free layer only. It does not determine exact reflection of the broadband cloud. The layer work and surface flux differ because energy can remain outside the detector, or cross inwards again.

| E50/E₀ late | baseline | dt=.025 | h=.5 | distant |
|---|---:|---:|---:|---:|
| +10% width | .97941 | .97943 | .97941 | .97909 |
| rotating W25 | .86302 | .86608 | .86298 | .86050 |
| rotating W100 | .58689 | .58679 | .58688 | .58502 |
| real W100 | .60323 | .60318 | .60323 | .60256 |

Through t=50000 the rotating W100 final-window mean is .6439 baseline and .6448 distant. The integrated flux is less stable at .2022 vs .1903. The carrier residual is .263 vs .217, both well outside tolerance. W25 drops to .528 in the long baseline run. The net flux integral through 200 matches the decrease of E200 to within 0.0001 of initial energy at t=12000 for the rotating and real W100 baseline. No rate is extracted from this difference. At t=12000 the rotating W100 control leaves .00387 inside 50 when frozen and .00412 when linearized, versus .587 with the full interaction. For P=0 the frozen energy fraction is .00410.

## The real-field branch

A standing-wave analysis is a post hoc test. Allow both time quadratures (cosine and sine) independently at the same fitted frequency in each spatial component. No rotating template is imposed. The real W100 prep at h=1, dt=.05 gives max |I|≈1.8×10⁻¹³ through 50000 and imaginary Fourier amplitude below 2.3×10⁻¹⁴ at the sampled radii. The amplitude in the parity-breaking trial increases from 0.12% to 1.06% of the first mode RMS. Its late E50/E₀=.63792 is close to the parity-even result .63791. This checks one small perturbation over a finite time. The perturbation's growth precludes an inference of stability.

The standing carrier residual of the baseline run changes non-monotonically. It is .807 in the first window, .310 at 10000, .509 at 12000, .414 at 30000 and .089 at 48000. The second harmonic still has residual .529 at 48000. This is not a periodicity proof. After t=2000 the instantaneous E50/E₀ sampled at unit stride never falls below .4730 at baseline. The emergent oscillation near .405 lies below the vacuum gap .415627 for this counter pair, which is consistent with a trapped carrier. Higher harmonics can radiate.

For the standing W100 through 50000, moving the layer outward changes the final-window E50/E₀ from .63791 to .63725, and the cumulative outward flux through 200 from .24218 to .23927 in units of initial energy. The last standing fundamental residual moves from .089 to .108, the second from .529 to .541 and ω from .404869 to .404645. The concentration agrees much better than details of its waveform. This control strengthens the localization result without supporting numerical precision in a putative cooling rate.

## Reproduction and interpretation

From round481/capture, run sh replay.sh with Python/NumPy/SciPy and the R466 native source inputs as listed in start.sh. The remote directory is in host. The C++ driver was adapted from R472 thick.cpp with the detector moved to 200, additional E50 and E100, and sampled core fields. Remote launches use at most six CPU workers. The low-level .dat files and full arrays are retained on cloudml3. Compact energy histories, per-window measured amplitudes, late standing snapshots, template vectors and scalar measurements are saved locally. Running python3 score.py with the local archives alone reproduces results.csv. Long-run filenames identify preparation, h, dt, layer start and duration. W100 prefixes g, s, x, f, a, l identify rotating, standing, weakly parity-broken, rotating frozen, standing frozen and linear launches.

Columns in energy_*.npz are t, E50, E100, E200, Etotal, flux200, cumulative flux200, absorber work, I200, cumulative I flux. Energy archives have stride 20. Results.csv uses unit cadence from full waveforms and features saved in feature_*.npz. The last-window slice in summary.txt includes the final sample instead of the sample 2000 units before it, so those means differ slightly. windows.txt gives per-2000-window start time, standing frequency, mean E50/E₀, standard deviation, minimum, mean accumulated flux/E₀, standing fundamental and second residuals, and imaginary-channel RMS fraction. standing_*.npz samples contain the last window of r times the two projected Fourier channels at radii 2,10,…,50, in addition to fitted amplitudes at all radii.

The initial rotating inputs are specially prepared at the lowest gap and the standing wave uses exact parity. The zero-charge result does not imply a stationary solution, indefinite stability, resilience against nonradial perturbations or an origin for the background. The evidence supports attraction into a localized, time-dependent state from a class of diffuse radial preparations. No preparation first failing the rotating profile cuts was later found to pass them persistently.
