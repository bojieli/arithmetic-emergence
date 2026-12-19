# Why the coarse lattice matters

This diagnostic was developed after seeing the original discrepancy. It is an exploratory comparison with no fitted coefficients. Agreement on this dataset needs testing at other speeds. It does not change the original pass criteria.

For a plane wave on the neutral linearized lattice a hop of length h and coefficient g contributes $2g(1-\cos kh)$ in the corresponding direction. Rest frequency calibrates the effective onsite term. A Gaussian envelope changes the projection of a shifted wave back onto its center. For the imposed shape $G(x)=\exp(-b x^2)$ its overlap with the translate by h, divided by the unshifted squared norm, is $\exp(-bh^2/2)$. This follows by completing the square inside the integral of $G(x)G(x+h)$. We treat the finite sums as continuous integrals.

Let $n=1$ for axial motion and $n=2$ for the equal diagonal. A step along an active axis has longitudinal component $h/\sqrt n$. Put $\tau=0.2$, $c^2=1.01$, $B=0.1/(4c^2)$ and $G_v=1/(1-v^2/c^2)$. Overlaps at rest, in motion and between temporal frames are respectively
$$
r_h=e^{-Bh^2},\quad
s_h=e^{-Bh^2(1+(G_v-1)/n)},\quad
r_t=e^{-BG_v(v\tau)^2}.
$$
We use the launch assumption of longitudinal contraction. This factor is explicitly supplied and cannot count as a derivation of relativity. A fixed-width control sets $G_v=1$ in these overlaps. The plane-wave control sets B to zero.

For each measured stationary slope $\omega_0$, approximate the moving angular frequency by the positive branch of
$$
r_t\cos(\omega\tau)=\cos(\omega_0\tau)
 - \tau^2 n\sum_{(h,g)}g[r_h-s_h\cos(kh/\sqrt n)] ,
$$
using $(h,g)=(1,1)$ and $(0.2,0.25)$. Uniform shifts along inactive directions cancel against rest. Holding these overlap factors fixed when differentiating with respect to k gives the group-velocity condition
$$
v=\frac{\tau\sqrt n\sum g h s_h\sin(kh/\sqrt n)}{r_t\sin(\omega\tau)}.
$$
The predicted central rate is $\omega-kv$ at the root in $[0,1]$. The model treats an anharmonic waveform as a single frequency and ignores internal-band changes in the twisted tag. Its only dynamical inputs are the stationary slope and the measured neutral speed. It predicts different corrections for different frequencies using the same speed.

The plane-wave approximation and then a [fixed-width Gaussian](dispersion.md) left sizable carrier errors on the coarse grid. Including the spatial contraction consistently alongside the temporal overlap gave carrier errors of about +0.0080% on W and X and +0.0117% on the diagonal. At radii six and eight both channels then lay within 0.1% for both signs and all three directions. The largest absolute tag error was about 0.077%. R4 remained unusable. This comparison used the stationary experiment with the original write time of 60. An optional modification in contraction.json also shifts rest frequency by the neutral energy sensitivity estimate. The quoted comparison uses no such shift.
