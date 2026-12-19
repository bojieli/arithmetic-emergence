# Do three moving clocks agree on a rate change?

Twelve moving oscillators slowed relative to their stationary copies. Over a later measurement window their rate ratios agreed with $\sqrt{1-v^2}$ within **0.187%** at the measured velocities. There are reproducible differences between clock types. All three types have exactly the same dynamics on the twisted and untwisted graphs because they are uniform over the hidden coordinate.

## Independent rates from the same rule

The graph has x and y periods 10, a hidden residue z modulo five, and a W cycle of length N. The three forward steps advance x, advance y while adding x to z, or advance W. Include their inverses. The untwisted control omits the change to z. Use a real field and $t=0.2$ per tick,

$$
u_{n+1}=2u_n-u_{n-1}+t^2\left[\sum_{j\sim i}u_n(j)-7u_n(i)+0.1u_n(i)\log u_n(i)^2\right],
$$

with zero logarithmic product at zero. Any field constant across z remains so, since each neighbor permutation gives the same value. A dense check on the original $N=9$ graph compared all 4,500 vertices over ten ticks for each clock type and got exactly zero difference. This identity holds for arbitrary N and duration.

Choose three initial transverse sign patterns $1,(-1)^x,(-1)^{x+y}$. Since the force is odd and the signs are eigenvectors of the transverse graph Laplacian, the solution stays exactly of the form sign times a real axial field f. Its reduced equation is

$$
f_{n+1}-2f_n+f_{n-1}=t^2[\Delta_W f_n-M f_n+a f_n\log f_n^2],
\qquad M=1,5,9,\qquad a=0.1.
$$

Here $\Delta_W$ is the unit-spacing second difference. M follows from the chosen pattern. The microscopic coefficients are identical. These oscillators form sheets extending across x and y, localized along W. We measure the signed field on the line $x=y=0$. Averaging the signed field over x and y would cancel both alternating patterns. The measured resting angular frequencies are 1.0684, 2.2865 and 3.0710.

## Launch without a prescribed clock rate in motion

Use $N=193$ so a pulse can travel for many cycles before reaching the seam. With signed axial displacement d and amplitude A initially one, prepare

$$
f=Ae^{-ad^2/2}\cos(kd),\qquad
p=av_*d f+Ae^{-ad^2/2}\omega_*\sin(kd).
$$

Set $D=M+a-a\log A^2+2(1-\cos k)$, $\omega_*=\sqrt{D(1-t^2D/4)}$, $v_*=\sin k/\omega_*$. These are launch estimates from a linear lattice dispersion. The previous frame is $f-tp+t^2F(f)/2$, where F is the full nonlinear acceleration. The evolution receives no subsequent input. At rest set $k=0$.

For each clock separately adjust k by 14 bisections in $[0,1.12]$ to approach target speeds 0.10, 0.17, 0.22 and 0.25. Only centroid motion during times 20–100 sets k. No clock period enters this adjustment. Report velocities measured anew on times 100–220, since a pulse can change speed. These are held-out times of deterministic trajectories, not independent samples.

## What counts as a tick

Construct an instantaneous energy diagnostic from the centered time derivative, the potential $f^2(M+a-a\log f^2)/2$ and axial squared differences with half of each bond energy assigned to each endpoint. The total per transverse site is the conventional continuous-time energy evaluated on discrete frames. It is approximate under this update. Its centroid defines the observation path. Fit the path versus time by least squares. No seam is crossed.

At each tick interpolate the real field through eight axial samples around the measured center. Record upward sign changes with linear interpolation in time. Regress their times on the crossing count to estimate a period. This signal is independent of the formula used to predict rate change, although the sampling path depends on the field itself.

Across all moving cases at least 96.92% of the diagnostic weight stays within seven axial sites of the center during measurement. Each record spans 19 to 58 complete cycles. The largest single-period deviation from its fitted mean is 0.816%. These checks support using the oscillations as finite-duration clocks. They do not establish that arbitrary perturbations preserve the prepared sheets.

## How closely do they agree?

For each case compare the measured moving angular frequency divided by its own rest value with $\sqrt{1-v^2}$ using speed unit one. That normalization comes from the long-wavelength second difference. The exact fastest edge of the update is one graph step per tick, or five sites per time unit.

* For target 0.22 the measured speeds were 0.22001, 0.22056 and 0.22359. The rate ratios were 0.97415, 0.97498 and 0.97385. Their relative discrepancies from the Lorentz formula were −0.1380%, −0.0409% and −0.0851%.
* At target 0.25 the corresponding discrepancies were −0.1863%, −0.0810% and −0.1353%. The slowest-rest-frequency clock had the largest discrepancy at each of the four target speeds.
* At target 0.22, reversal and enlarging N to 257 changed rate ratios by less than $2\times10^{-13}$. Replacing eight-point spatial interpolation with four points changed them by less than 0.000020. Restricting the window to 140–220 changed the three relative discrepancies to −0.1445%, −0.0292% and −0.0458%. At amplitudes 0.65 and 1.4 with the same k, each compared to its own stationary copy, all six discrepancies were below 0.177% in magnitude.
* The ratio of time-averaged moving to stationary energy diagnostics differs from $1/\sqrt{1-v^2}$ by as much as 6.40%. The launch changes the initial field and can change the internal excitation. The energy proxy also has discrete-time errors. This comparison cannot isolate the energy transformation law of a fixed object.

## Why near agreement can occur on a lattice

For a narrow linear carrier with rest frequency $\Omega_0$, matching its gap gives the lattice relation

$$
\frac{4}{t^2}\sin^2(\Omega t/2)=
\frac{4}{t^2}\sin^2(\Omega_0 t/2)+4\sin^2(k/2).
$$

The observed phase rate along a group trajectory is $\Omega-kv$, with $v=d\Omega/dk$. At small v the ratio to rest is

$$
1-\frac{\sin(\Omega_0t)}{2\Omega_0t}v^2+O(v^4).
$$

Thus even a linear lattice can resemble the relativistic law while retaining a frequency-dependent correction. The JSON includes this linear benchmark evaluated without expanding in v, matching the measured rest frequency and group speed. It is an illustrative comparison because the nonlinear clocks have finite bandwidth and cross the logarithmic singularity in the force derivative. The three clocks show approximate common slowing over a limited speed range. They establish neither exact universal proper time nor a role for arithmetic twisting in producing it.

Run `python3 run.py` with C++17. The numerical evolution uses the exact symmetry reduction and no harmonic filter. JSON records include calibration-window diagnostics, the main test, a shorter late window and interpolation controls. All times are in units of five microscopic updates.
