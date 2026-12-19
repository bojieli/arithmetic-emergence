# Which field carries the product?

The counter modes reproduce the focused encounter. A detector using the neutral and first counter modes reads 4 at the second mode's charge center. Removing the second mode preserves the answer at those sites. In the second mode itself we cannot resolve a joint effect on the clock phase. The evidence supports a clock passing through a field that carries the answer. It leaves autonomous recording in the clock open.

## Independent discretization check

At d = 8 and q = 1 use the R139 focused preparation with a = b = 2 on a periodic length 120. Write the physical perturbation as
\[
 \epsilon [m+\Re(F e^{i\delta z}+R e^{2i\delta z})],\qquad \delta=2\pi/5.
\]
The R134 modal solver evaluates the flux of each undirected bond once with the appropriate counter phase transport. Its interaction uses the squared differences of the filtered mean and the two charged modes, the latter each weighted by 1/2. Thus F and R affect one another through the mean. The raw second-order update for each mode uses
\[
 u_{n+1}=\frac{g_{n+1}+g_{n-1}}{g_n}u_n-u_{n-1}+.04\,f_n,
 \quad g=(1,\eta,\eta,1),
\]
with a half force on the launch step. At the 341 read frames through T = 34 both current and previous microtime factors are one. We recover the signed axial density from adjacent R positions as
\[
 \rho_n(w)=h^{-1}\sum_{xy}\Im(\bar R_n R_{n-1}),\qquad h=.025
\]
using launch momentum at zero. The center is the signed first moment divided by total charge. Phase is the argument of the interpolated projection onto the clock's transverse template there.

All 24,552 calls match the R139 scalar archive across eight common launches, three location choices, three radii and 341 frames. The worst center difference is below 7e−13 and the worst phase difference below 2e−12 rad. This checks the same discrete experiment in two representations. It leaves shared model and preparation assumptions intact.

## Transport and time

Total initial Q is 46.2067883. Relative drift stays below 4.3e−15 and the negative part divided by Q below .000265. The speed divided by the reference c ranges from .175011 to .200001 over .1 steps. The first simultaneous three-radius answer at the nearest charge center occurs at 28.1. The first run of three consecutive unanimous frames ends at 28.9. The corresponding completion times are 28.3 at the intensity peak and 28.9 at the fixed origin. At 28.9, ±4 around the nearest charge site contains .512865 of Q and .514135 of projected intensity. The small majority makes this sensitive to aperture choice.

Unwrapping the decreasing clock phase and inverting the focused resting phase record by linear interpolation gives age 28.353534 at 28.9. Summing .1 times the square root of one minus squared relative speed gives 28.339370. The maximum absolute age discrepancy through that read divided by the latter age is .09736%, compared with .22281% for the unfocused launch through its read at 29.1. Replacing the limiting speed with the finite-d bare long-wavelength value, using 1+K−.96K/d² in place of 1+K, changes .09736% to .09387%. Both require a separate resting calibration and access to the global trajectory.

## Leakage and sensitivity

For window radii 1, 2 and 4, use the R139 cosine-to-the-sixteenth taper. A and B are the low and first axial carrier bins of the transversely averaged F and V is the first axial carrier bin of the mean. Require |A|, |B| > 1e−6 and |V| > 1e−12. The label is three times the nearest fifth-turn of the argument of the squared product V A conjugate(B), modulo five. All 165 active individual calls at the charge center are correct. Omitting either input, retaining the clock alone or setting coupling to zero gives no individual calls at any location.

At the actual moving sites from 27.0 to 29.5, recompute the three complex bins from snapshots. For each bin compare the active run to the sum of the independent one-input runs minus the clock-only baseline. This synthetic overlay yields no answers in 78 tests. Its neutral carrier stays below 2.71e−14. It can reach 64.2% of the active value in weak frames below threshold. In the nine accepted windows from 28.7 through 28.9, it stays below .354% of the active value. The smallest accepted |V| is 2.99e−12 and the largest angular error is .052 rad against a .628 rad boundary. Snapshot rounding and recomputation change V by less than 3.7e−18.

Rotating B by one fifth-turn or removing the clock leaves all nine accepted labels intact at the original sites. The clock-free detector at the fixed origin independently completes at 28.9. These interventions concern this preparation and these thresholds alone.

As a follow-up, subtract the clock-only phase from the active phase at 28.9. Both implementations find +1.08329e−8 rad. Yet the joint contrast φ_AB − φ_A − φ_B + φ_0 is −5.77e−15 rad in the modal computation and −1.33e−15 in the scalar computation. The individual shifts are measurable while the joint part is unresolved. This diagnostic uses each run's own center. A stronger recording test would require decoding from the outgoing R field alone on held-out inputs, with timing and launch phase randomized.

## Replay

Run `sh replay.sh` here using Python 3 and C++17. The generator reads R134/audit and the comparison reads R139/transport/focus.json. The checksum test is for exact reproduction on the development machine. Float and compression details can differ on other platforms. See `analysis.log` and `results.json` for trial scores and leakage checks. In `sensitivity.log` the columns are representation, observable (4 center, 8 phase, 9 magnitude), frame, maximum input effect, maximum joint contrast, signed final effect and signed final contrast.
