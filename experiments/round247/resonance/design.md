# Prospective finite-box validation of the cubic transfer

The analytic result, interval proof and four-tick differential check preceded this protocol. This validation asks if unrestricted nonlinear evolution of the ring reproduces the predicted sign, size, finite-time coherence and cancellation of the free energy defect. It uses the exact subspace and the notation of theorem.md.

For an N-site ring take $q=2\pi k/N$ nearest the resonant root, with optional signed frequency offsets in index k. Launch $A=\epsilon$, $B=\epsilon e^{i\phi}$, and conjugates, on current and previous slices in the free wave shapes. Reverse **both** amplitudes for the paired run. Evolve the complete nonlinear recurrence with ideal drive tuning, the saturating coupling and sixth-power potential, no other sources and no mean subtraction. The no-pump control uses zero drive coefficients and its own recomputed resonance. All data are from direct real-space evolution with double precision. Evaluate the total free Floquet quadratic per site including all Fourier components by FFT, keeping the zero-mode kinetic contribution explicit.

Denote by $D_P$ half the difference in the two Q excursions after P periods. With $\delta=2\theta(q)+\theta(-2q)-2\pi$ the prospective cubic estimate is

$$
\widehat D_P=2\epsilon^3\operatorname{Re}\left[e^{i\phi} C\sum_{j=0}^{P-1} e^{-ij\delta}\right].
$$

Set $\phi$ to minus the argument of C at the continuous, pump-on resonance with positive gamma. Include phases offset by $\pi/2,\pi$ and a negative gamma control. Use $P=1,4,16,64,128,256$. The primary sets are $(d,n)=(2,4),(3,1),(3,4)$ on rings of 327680 sites, strength .032 and amplitudes $5\times10^{-6}$ and $10^{-5}$, using the full interaction. The primary criteria are both raw excursions having the expected opposite sign, less than 1% relative paired error at P=256, and a doubling ratio between 7.8 and 8.2. Require the maximal error over sampled periods divided by the ideal resonant signal $2\epsilon^3|C_*|256$ to be below 1% for each control, where the reference coefficient uses the corresponding pump-on law at resonance and strength magnitude. For zero coupling use .032 as reference and require relative Q drift below $10^{-9}$. Other diagnostics are the fraction in the uniform mode and the ratios of unpaired to paired defects.

The controls include volume sequences from 320 to 327680 sites, larger 1310720-site rings, a pump-absent case, detuned cases offset by 128 Fourier bins either side of the nearest root, opposite coupling signs and altered strength, and the weaker one/four stencil. Score nulls and detunings by the signed prediction, since the nearest grid point may be off resonance. Treat a small paired response as an unresolved signal if comparable to free roundoff. The complete matrix is in schedule.json. The invariant obstruction is analytic. Passing this test would establish finite-time transfer in weak waves, with no conclusion about unbounded long-time growth.
