# Decoupled linear comparison

## Equations and detector

Write X=1+u. The [completed lattice](../../round1201/slow/report.md) uses D=(shift−I)/√8, M=DᵀD and site energy ⟨X²,M X²⟩/8. The quadratic term is ⟨u,M u⟩/2. Edge forcing from D((Gu)²)/2 is quadratic in the field. Starting at the prepared equilibrium, all edge departures are therefore zero to linear order. The edge contribution to the stress is at least cubic for these preparations. The field modes of M are the label Fourier modes. Modes 1 and 2 and their complex conjugates span the initial mean-free real displacement. Uniform forcing across labels leaves each Fourier space invariant. Thus each complex wave solves

    ∂ₜ² qₖ = B Δh qₖ − a(x,t) mₖ² qₖ,
    mₖ²=(1−cos(2πk/5))/4,   B=.95.

Δh is the centered second difference. For t in [0,128] define g=x exp(−x²/(2·96²)) taper(x) sin²(πt/128)/128. The taper is 1−10r³+15r⁴−6r⁵, r clipped to [0,1] from (|x|−240)/48. The two profiles set a=1−g and a=(1−g/2)². Thereafter a=1. Both start with q=exp(−x²/(2W²)), ∂ₜq=−imq. Reversing one relative sign has no effect in this linear limit. A common multiplier also cancels from every normalized measure.

Per mode use energy density [|p|²+B|Gq|²+a m²|q|²]/2 with p=∂ₜq, G the forward difference. Split each bond energy equally between its two endpoints. Orthogonality cancels all cross terms in the five-label energy. With the present amplitude convention the label-averaged physical quadratic energy is A²/2 times the sum of these two energies. Measure x by the energy centroid of that sum. The detector combines information from the entire field. The mode propagation is decoupled, while the path choice is shared. The potential is externally prescribed and work equals the time integral of the spatial sum of ∂ₜa m²|q|²/2.

[linear.cpp](linear.cpp) uses a periodic interval [−640,640), a fourth-order symmetric composition of leapfrog steps as in R1211, and eight-node Lagrange interpolation at the energy center. The R1211 primary comparison used length 768. Its extended comparison used 1280. The common endpoint test against the primary runs compares different domain lengths. At W=12 the launch tails and the finite propagation distance through 208 leave both boundaries far outside the observed packet. [score.py](score.py) inverts the negative unwrapped angle of each stationary signal with monotone cubic interpolation. The detector's path age sums √(Δt²−Δx²/B). Each elapsed age or its difference from the other age is scored on all common pairs with path age ≥32. Retention follows R1211 with a strict aperture |x−center|<24 and fractional energy normalized to the total at that time. The field is dispersive and neither a detector set by a causal local controller nor a material bound state has been demonstrated.

## Spectral and kinematic controls

At release each mode has Fourier coefficients Q and P. For lattice wave number p and frequency ω²=m²+4B sin²(ph/2)/h²,

    F=(Q+iP/ω)/2,   R=(Q−iP/ω)/2,
    q(x,t)=Σ exp(ipx) [ F exp(−iω(t−128)) + R exp(iω(t−128)) ].

F and R refer to temporal frequency signs in a fixed complex graph mode. They need not coincide with positive and negative directions of group velocity. Parseval gives energy weight ω²(|F|²+|R|²), and the energy centroid speed is its signed average of B sin(ph)/(hω), with opposite signs for the two components, up to boundary flux. This also equals B times the centered momentum divided by energy. After the pulse, phase evolution for a straight trajectory is sensitive to ω−pv. At the continuum group velocity, the wave number derivative of this quantity vanishes. In continuum notation write √B p=m sinh r, v=√B tanh s. Then

    (ω−pv)/(m√(1−v²/B)) = cosh(r−s).

The discrepancy is (r−s)²/2 to leading order for small mismatch. This kinematic cancellation does not require interactions. In geometrical optics the same mass rescaling already holds during the pulse: the Hamiltonian √(Bp²+a m²) divided by m depends on p/m and a. For identical central p/m at launch, both central rays follow identical equations. Finite packet widths break exact equality because a common spatial width does not give the same distribution of p/m.

[spectra.py](spectra.py) reconstructs both signals from the actual release data. The resting solution can also be propagated back from release since it has a=1 throughout. Fourier coefficients below 10⁻¹² of the largest summed coefficient magnitude are omitted from the sums after energy and momentum checks. Projected moving phase matches the measured branch at release up to the closest integer cycle. The moving trajectory is held fixed in these checks. A projected rest signal uses its own initial phase. In controls.csv the mono control advances one monochromatic moving phase by m√(1−v²/B) per time unit, using v=BP/E at release. Its mono_both variant also uses a rest phase mt, so agreement is built in. Neither is an independent prediction of the packet.

[dispersion.py](dispersion.py) expands the exact lattice frequency around the forward energy-weighted mean wave number. It uses the projected spectrum, retaining its complex amplitudes and evaluating the same spatial path. The plane case keeps only the mean and uses its exact lattice frequency. The zero-order frequency expansion gives a stationary envelope with small signal in the tail and is unreliable. First order restores group transport. Quadratic and higher terms account for packet dispersion. The approximation concerns this measured spectrum and sampled duration. No uniform convergence across arbitrarily wide spectra is assumed.

## Replay

Run bash replay.sh for archive and reference hash checks, followed by all clock, bandwidth and comparison tables. To regenerate the histories use SOLVE=1 with a fresh copy without data. NumPy, SciPy, clang++ and four local CPU workers suffice. Reference data are read from round1211/together. The W=12 nominal and timestep tests plus the wide sweep at h=.125 are in scores.csv. The width comparison in width.csv includes the additional h=.0625 runs.
