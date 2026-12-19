# Does stability of a charged Gaussian select three dimensions?

The original totals admit a stationary Gaussian in three dimensions and a trapped breathing Gaussian in two. Fixing those totals and requiring a stationary solution favors three, but they were calculated from that very solution. A different choice of charge selects any desired single dimension from one through eight at the same energy-to-charge ratio. The equation has no mechanism for changing the number of spatial coordinates.

## Keep the equation fixed

Use the dimensionless logarithmic Klein–Gordon field of round8/stability in d spatial coordinates, with its original kinetic normalization,
$$
\phi_{tt}-\Delta\phi+(1-\log|\phi|^2)\phi=0,\qquad
E=\tfrac12\int [|\phi_t|^2+|\nabla\phi|^2+(2-\log|\phi|^2)|\phi|^2],\quad
Q=\operatorname{Im}\int\bar\phi\phi_t .
$$
The integrals are over all d coordinates. Use Q positive without loss of generality. For $\phi=z(t)\exp(-|x|^2/2)$ the equation reduces exactly to
$$
z''+(d+1-2\log|z|)z=0 .
$$
Write $z=e^{(d-3)/2}y$, $S_d=\pi^{d/2}e^{d-3}$ and $q=Q/S_d$. Then
$$
y''+(4-2\log|y|)y=0,\qquad
q=\operatorname{Im}(\bar y y'),\qquad
\frac{E}{S_d}=\frac{\dot R^2}{2}+\frac{q^2}{2R^2}+\frac{R^2}{2}(5-2\log R)
$$
where $R=|y|$. All dependence on dimension in this sector appears in the amplitude and the extensive normalization. Keeping the dimensionless amplitude unchanged would impose a different comparison.

The effective potential on the right also bounds the energy per $S_d$ for unrestricted shapes with $R^2=\|\phi\|_2^2/S_d$, under the usual finite-energy and finite-logarithmic-integral assumptions. To see this, factor out $e^{(d-3)/2}R e^{-|x|^2/2}$ from the field. The remaining function has unit squared norm in Gaussian probability measure of variance 1/2. The [Gaussian logarithmic Sobolev inequality](https://perso.math.u-pem.fr/samson.paul-marie/pdf/Deficit-LSI-revised4.pdf#page=1), rescaled to that variance, bounds the entropy of its squared modulus by its integrated squared gradient. Integration by parts gives the stated potential term. Projecting the velocity on the field and on i times the field gives the two kinetic terms. A strict local minimum at fixed charge is therefore meaningful even against shape changes. Confinement below the barrier requires continuous norm and conserved energy and charge. The calculation gives no global existence theorem and no guarantee of sustained coherence for general initial data.

## Exact stationary and trapping tests

At a stationary rotor of positive angular frequency ω,
$$
R^2=e^{4-\omega^2},\qquad q=\omega e^{4-\omega^2},\qquad a=E/Q=\omega+\frac{1}{2\omega}.
$$
The second derivative of the potential in R is $4\omega^2-2$. Thus every d admits a local minimum when $\omega>1/\sqrt2$. For example fixing ω at 2 gives identical radial frequency $\sqrt{14}$ in all eight dimensions. The total charges then differ by the factor $S_d$. At critical charge $q=e^{7/2}/\sqrt2$ the minimum merges with the barrier. At larger charge there is no well.

For fixed $a>\sqrt2$ let $\omega_\pm=(a\pm\sqrt{a^2-2})/2$. The potential is minimized at the larger-frequency rotor for a given q and has a local maximum at the smaller-frequency one. Energy at or above the minimum but strictly below the barrier requires
$$
\omega_+e^{4-\omega_+^2}\le q < \omega_-e^{4-\omega_-^2}.
$$
This follows by following each branch from the critical charge down to zero, where the two stationary energy-to-charge ratios both increase. The upper endpoint excludes an unstable equilibrium and its separatrix. The test concerns existence of data **inside** a bounded well at the given totals. Exterior runaway data at the same totals can also exist. Energies above the barrier do not exclude a localized core accompanied by distant radiation.

At $E/Q=2.25$ this interval is $2\le Q/S_d<12.82255384$. Fixing the earlier totals $Q=2\pi^{3/2}$ and $E=4.5\pi^{3/2}$ gives the following outcomes.

* In dimension one the scaled charge is 46.43, above the critical value 23.42.
* In dimension two the scaled charge is 9.6361. The minimum and escape ratios are 1.79605 and 2.92271. The specified energy lies in between.
* In dimension three the scaled charge is 2, exactly at the stationary minimum.
* In dimensions four through eight the energy is below the minimum inside the well. The minimum ratio rises from 2.60723 to 3.66726.

## Counterexamples and numerical checks

Since $S_{d+1}/S_d=e^1\sqrt\pi=4.81803\ldots$, choose $Q=3S_D$ and $E=2.25Q$ for any target integer D. The scaled charge is 3 at D, at least 14.454 one dimension below and at most 0.623 one dimension above. Exactly D admits the specified trapping window. This is an engineered parameter choice. Multiplying the entire field action by a positive constant also rescales both conserved quantities without changing its Euler–Lagrange equation. A cross-dimensional physical comparison would need independent justification of units, coupling normalization and any quantization of charge.

The program checks all 64 target and candidate combinations. It integrates the unscaled complex equation for z using fourth-order Runge–Kutta through time 12. Launch at the local minimum with $z'/z=b+i\omega$, where $b^2=2\omega[2.25-\omega-1/(2\omega)]$. At the reference totals the dimension-two amplitude divided by its initial value ranges from 0.66192 to 1.65949. In dimension three it remains within $2\times10^{-13}$ of one on the finest grid. At scaled charge 3, all eight normalized trajectories agree within $4\times10^{-14}$ at saved times. Their radius ratios range from 0.83866 to 1.20085. Doubling resolution from 400 to 800 steps per unit time changed the saved normalized components by less than $10^{-8}$. These are exact-sector time integrations with no perturbations outside the Gaussian family.

Run python3 run.py to regenerate results.json using only the standard library.
