# Does one light speed predict massive modes in every direction?

A single massless wave calibrated the dispersion relation for 23 other waves. In the shared-coupling model, the largest relative discrepancy dropped from 2.6644% at spacing 1/2 to 0.002564% at 1/64. Changing only the mass-two field's spatial coupling left an 8.0013% discrepancy on the finest grid. Shared connectivity alone leaves the relative propagation speeds free.

## Protocol and prediction

Take three independent real scalar fields of mass parameter 0, 1 and 2 on an infinite cubic grid. For each field, evolve

$$
u_{n+1}=2u_n-u_{n-1}+\delta^2(c_m^2\Delta_h u_n-m^2u_n),
\qquad \delta=0.4h .
$$

The six-neighbor Laplacian sums the adjacent values minus six times the center and divides by $h^2$. In one model $c_m=1$ for all fields. In the other $c_2=0.92$ and the remaining coefficients stay unchanged. For both models the maximum squared discrete frequency times $\delta^2$ is bounded by $\delta^2(m^2+12 c_m^2/h^2)<4$. The constant massless launch stays constant.

A spatial cosine remains a cosine by translation symmetry. We evolved its amplitude using the values at its six neighbors for 12 time units. The two initial frames are identical. Least squares on the time record gives the discrete oscillator stiffness, from which we recover the frequency on the principal branch. For each mass we measure the rest frequency separately and form

$$
C_m(\mathbf{k})=\frac{\sqrt{\omega_m(\mathbf{k})^2-\omega_m(0)^2}}{|\mathbf{k}|}.
$$

This is the speed parameter in relativistic dispersion. A massive packet's group velocity generally differs from it. Calibrate on the massless axis with wavenumber one. Compare the other 23 values at wavenumbers 1 and 2 along normalized directions (1,0,0), (1,1,0), (1,1,1) and (1,2,3) to that one number. All error percentages above use the largest absolute difference divided by the calibration.

## Why it works at long wavelength

Substituting a plane wave gives

$$
\frac{4}{\delta^2}\sin^2(\omega\delta/2)
=m^2+\frac{4c_m^2}{h^2}\sum_j\sin^2(k_jh/2).
$$

The measured frequencies agreed with this formula within $6\times10^{-13}$ in the fixed-wavenumber scan. Expansion gives $\omega^2=m^2+c_m^2|\mathbf{k}|^2+[\delta^2(m^2+c_m^2|\mathbf{k}|^2)^2-c_m^2 h^2\sum_j k_j^4]/12+O(h^4)$ at fixed mass and wavevector. Directional dependence thus decays quadratically. The final two shared-coupling grids gave error order 2.00007. At wavenumber two, the absolute massless speed difference between axis and body diagonal fell from 0.02785 to 0.00002713.

A separate control keeps the wavelength at about 3.14 grid cells by fixing $|\mathbf{k}|h=2$. The massless axis and diagonal values remain 0.85823 and 0.96948 on all six grids. Refining a grid removes the anisotropy only for sufficiently resolved waves. The common limiting speed is an input through the spatial coefficients. The study tests free-field dispersion and supplies no account of Lorentz symmetry for interacting fields, charged sectors or gravity.

Run `python3 run.py` to regenerate results.json using the Python standard library.
