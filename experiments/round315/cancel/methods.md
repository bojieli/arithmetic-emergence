# Solving for destructive interference before launching the waves

The projection and moving-mean phases come from the [R311 derivation](../../round311/pairs/methods.md). Two real-field input products can supply the same initially empty positive-frequency component at spatial wave number $2q$. Let a multiply the long input amplitude, and b multiply both short input amplitudes. The second short input can also be rotated by a unit complex number z. Use the same relative phase on its current and predecessor slices.

At a prescribed endpoint, the leading summed excess phase D depends on the mean force through a positive quadratic form in the amplitudes. For the original law the dispersion derivatives give

$$
D=d_s a^2+d_h b^2,
$$

where both coefficients are negative and come from the original inputs. Choose D first. The ratio of excess phase changes across different modes then follows from the free-period derivatives alone. This fixes the complex contributions S and H calculated with nominal launch amplitudes in their source factors and the selected D in their propagation phases. Their combination is

$$
Z=a^2 S+b^2\overline z H.
$$

A destructive endpoint requires equal amplitude magnitudes and opposite phase. Set

$$
r=|S/H|,\qquad a^2=\frac{D}{d_s+r d_h},\qquad b^2=r a^2,
\qquad z=\overline{-S/(rH)}.
$$

The code computes the denominator by evaluating the mean shift directly at squared multipliers 1 and r. No trajectories or measured endpoint phases are used to solve these equations.

## Matched controls

Rotations $z,-z,iz$ of the second high input predict outputs $0,2a^2S,(1+i)a^2S$ respectively. The fourth launch uses the phase selected by the force-free propagation approximation, keeping a and b fixed. It sets $z_0=\overline{-S(0)/H(0)}/|S(0)/H(0)|$. This phase comparison isolates the practical benefit of predicting the moving mean.

For the two global force interventions the launch settings remain unchanged. The predictor uses D replaced by zero for cancellation or −D for reversal. The coupling null suppresses both quadratic sources. The sixth-power potential remains active.

## Energy matching

All rotations preserve the free quadratic exactly in real arithmetic, since they leave the magnitude of each incoming Fourier coefficient unchanged on both time slices and preserve the relative phase between slices. The initial solver readout checks this on the full spectrum. It also computes the instantaneous nonlinear potential per site U using the filtered field and direct ring differences. We record $n^2|\Delta U|/Q$ across each control group as an additional mismatch bound. Q and this scaled U are diagnostics. No claim of an exact conserved sum is made.
