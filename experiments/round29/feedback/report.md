# Can a charged clock still report its winding after it changes its own field?

**A coherent clock can give the wrong winding label.** A charged clock sources an electromagnetic field along its internal circle. That field shifts the phase a detector measures. For winding 11 at charge 0.2 and scalar mass 1, the detector failed on 36 of 161 samples even though the normalized signal always exceeded 0.976. Tracking a second observable, the electromagnetic phase around the full circle, restored every label at the tested fast sampling rate. It did not restore the original clock rate.

## What evolves

The [previous static calculation](../../round28/light/report.md) prescribed a Gaussian source. Here the source, electric field and internal component of the electromagnetic potential evolve together. The circle of length $L=12$, Maxwell law, logarithmic matter potential and periodic Wilson potential remain assumptions. Gravity is absent.

Take spherical symmetry in ordinary space and one internal harmonic $\phi=f(R,t)e^{iks}$ with $k=2\pi r/L$. Write $a=A_s$, $\Phi=A_0$, $D_t=\partial_t-ie\Phi$ and $p=D_t f$. Choose vanishing radial vector potential, regular at the origin, with $\Phi$ vanishing at infinity. The fields $a,\Phi$ are independent of $s$. This is an invariant sector because the current and magnitude of one harmonic are independent of $s$. The radial Maxwell equation follows from charge conservation, Gauss's law and regularity. The equations used are
$$
\begin{aligned}
D_t p &=\Delta_R f-[1+(k-ea)^2-\alpha\log |f|^2]f,\\
\ddot a &=\Delta_R a+e(k-ea)|f|^2-m^2\sin(eLa)/(eL),\\
-\Delta_R\Phi&=e\,\mathrm{Im}(f^*p),\qquad
\Delta_R=R^{-2}\partial_R(R^2\partial_R).
\end{aligned}
$$
Use the continuous limit at $e=0$. At launch $f=\exp(-\alpha R^2/2)$, $\alpha=0.1$, $p=i\omega f$, $\omega=\sqrt{1+3\alpha+k^2}$ and $a=\dot a=0$. The electric potential already solves Gauss's law. Switching on the interaction this way prepares a transient, so these results do not measure an equilibrium frequency.

## What the detector actually receives

For a displacement $L/12$, multiply the complex phase difference by the inverse electromagnetic parallel transport along the same arc. Average with intensity weight over ordinary space. The result is gauge invariant,
$$
Z(t)=\frac{\int R^2 |f|^2 \exp[i(k-ea)L/12]\,dR}{\int R^2 |f|^2\,dR}.
$$
The detector picks the nearest of twelve equally spaced phases. Error above $\pi/12$ means a wrong label relative to the prepared branch $a(0)=0$. Large gauge transformations can shift the integer together with the initial branch, so there is no gauge-independent absolute integer.

We ran all integers 0 through 11 separately for charges 0.05, 0.1 and 0.2 with masses 0 and 1. Each run covered $0\le t\le32$ sampled every 0.2. At both lower charges no label failed. At 0.2 with zero mass, labels 5 through 11 each failed at least once. At mass 1 only label 11 failed. Its largest phase error was 0.328 radians compared with 0.761 for zero mass. The raw failures numbered 36 and 146 respectively. These counts summarize correlated samples of deterministic trajectories.

A second detector measures $\exp(ieLa)$ at each radius. Taking its principal phase and dividing by twelve is ambiguous because there are twelve possible roots. For winding 11, charge 0.2 and mass 1 this snapshot correction still failed 33 times. Instead, initialize the phase at zero, unwrap consecutive readings by the nearest branch, then multiply each local signal by $\exp(i\,\mathrm{unwrap}(eLa)/12)$ before averaging. When the true phase changes by less than $\pi$ between samples this correction is exact algebraically. The largest change in the main sweep was 1.913 radians. Every corrected label was recovered to within $1.3\times10^{-15}$ radians.

The time record matters. At winding 11 and charge 0.2, increasing the sample spacing to 1.6 caused 18 corrected errors in 21 samples for zero mass. For mass 1, the same cadence still worked at the label level, but spacing 6.4 produced three errors in six samples. These additional rates were exploratory. The procedure assumes noiseless access to the full radial loop profile and its initial branch. This is a spatially distributed measurement. No local moving detector or second charged reference was simulated.

## The clock rate and the label are distinct

We integrate the innermost cell's covariant phase change $\Delta\arg f-e\int\Phi\,dt$ and subtract $\omega T$. For winding 1 and charge 0.1 the residuals were −0.689 radians at mass zero and −0.485 radians at mass one, despite perfect raw labels. The uncoupled error was −0.00045 radians. Reversing the winding at mass one preserved the drift and reversed the scalar response.

At winding 11 and charge 0.2, raising the mass from 1 to 2 removed the raw errors and decreased the absolute phase drift from 13.63 to 0.59 radians. Meanwhile the minimum central amplitude fell from 0.617 to 0.117. This is a warning about signal loss. A normalized winding measurement can succeed while the matter field at the central detector becomes much weaker.

## Dynamics and numerical checks

After dividing out $4\pi L$, the conserved energy is
$$
E=\frac12\int R^2 dR\,\left[
 |p|^2+|f_R|^2+(1+\alpha-\alpha\log|f|^2+(k-ea)^2)|f|^2
 +\dot a^2+a_R^2+\Phi_R^2+
 m^2\left(\frac{2\sin(eLa/2)}{eL}\right)^2
\right].
$$
We use exact shell volumes, face areas and centered radial differences. The solver alternates a half drift of $f,a$, a full potential kick and electrostatic phase rotation, then another half drift. The kick preserves the local charge $\mathrm{Im}(f^*p)$, so the electrostatic rotation commutes with it. Only the drifts contribute to the covariant phase. Integrating charge outwards gives the electric flux. Integrating back from the Coulomb exterior gives $\Phi$. The exterior energy is included. A zero ghost value terminates $f,a$ outside radius 48. The logarithm uses a density floor of $10^{-300}$.

On the main grid $h=0.1$, $\Delta t=0.008$, the maximum sampled relative energy and charge errors were $2.97\times10^{-5}$ and $4.33\times10^{-15}$ or less, including 12 uncoupled controls. The maximum shell flux residual divided by one plus absolute total electric charge in the same units was below $8\times10^{-14}$. At winding 11, charge 0.2 and mass 1, doubling spatial and temporal resolution from $(0.2,0.02)$ through $(0.1,0.01)$ to $(0.05,0.005)$ gave peak phase errors 0.33004, 0.32770 and 0.32707 radians. All three runs missed the same count of 36 samples. The zero-mass count stayed at 146. Extending the radius to 64 changed the mass-one peak error by less than $10^{-10}$ radians. These checks concern selected trajectories and observables.

Run `python3 run.py` with a C++17 compiler to regenerate `results.json`. The one-harmonic restriction guarantees that mode mixing cannot occur. This test probes the reliability of inferring a conserved label from interacting fields. It leaves the stability of winding under general perturbations open.
