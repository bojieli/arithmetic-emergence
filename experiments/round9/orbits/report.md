# How far does the perihelion rotate in one radial cycle?

For the same exterior metrics as the ray test, the clock-only law gives one third of the leading Schwarzschild perihelion advance. Allowing exponential changes of spatial lengths recovers the first term. At eccentricity 0.4 the next coefficient is 14.66 against 13.62, an excess of 7.64 percent in that correction. At semilatus rectum 1000 in gravitational length units, the full advances for clock-only, both exponential factors and Schwarzschild are 0.00629263, 0.01894217 and 0.01893557 radians. The second and third differ by 0.0349 percent of the full Schwarzschild advance.

## Common observables

Set $GM=c=1$ with mass fixed by the far orbital law. We compare identical turning radii measured by circumference divided by $2\pi$. Equal isotropic coordinate radii would have different physical sizes in the three metrics. Write $u=1/R$, $F=N^{-2}$ and $B=\sqrt{g_{RR}}$ in these circumferential coordinates. The clock-only pair is $(e^{2u},1)$ and Schwarzschild gives $((1-2u)^{-1},(1-2u)^{-1/2})$. With both exponential factors, isotropic radius r gives $q=1/r$, $R=r e^q$, $q=u e^q$, and $(F,B)=(e^{2q},1/(1-q))$ on the exterior branch.

At eccentricity e and semilatus rectum p the inverse turning radii are $l=(1-e)/p$ and $h=(1+e)/p$. From timelike normalization with conserved energy E and angular momentum L, define $K=L^2/E^2=[F(h)-F(l)]/(h^2-l^2)$ and $C=E^{-2}=F(l)-Kl^2$. Write $u=(1+e\cos\chi)/p$. The angular rate per unit radial phase is

$$
\frac{d\phi}{d\chi}=B\sqrt{\frac{K(u-l)(h-u)}{F(u)-C-Ku^2}} .
$$

The perihelion advance is $2\pi$ times the mean excess of this rate over one for $\chi$ from zero to $\pi$. For Schwarzschild the rate simplifies to $(1-(6+2e\cos\chi)/p)^{-1/2}$, providing an independent numerical check.

## Analytic comparison

Write $F=1+2u+f_2u^2+f_3u^3+\cdots$, $B=1+b_1u+b_2u^2+\cdots$. With $m=1/p$, $K=1/m+f_2+(3+e^2)f_3m/2+O(m^2)$. The denominator divided by $(u-l)(h-u)$ is $1/m-f_3[u+(1-e^2)m/2]+O(m^2)$. Expanding the square root and averaging gives

$$
\frac{\Delta\phi}{2\pi}=(b_1+f_2/2)m+
[b_2(1+e^2/2)+3f_3/2-f_2^2/8+b_1 f_2/2]m^2+O(m^3).
$$

The two coefficients are 1 and 1.5 for clock-only, 3 and $14.5+e^2$ for both exponential factors, 3 and $13.5+0.75e^2$ for Schwarzschild. Thus timing, light bending and bound motion jointly constrain the spatial response.

Run python3 run.py. Across 45 combinations of 3 metrics, 3 eccentricities and 5 orbital scales, 64 and 128 midpoint samples differ by under $10^{-14}$ in mean angular rate. The algebra uses 48 decimal digits with binary double precision for cosine and final averaging. At p = 100000 the inferred second coefficients differ from their limits by under 0.002. These are numerical consistency checks for geodesics of assumed static metrics. We have neither solved a dynamic gravity theory nor fit astronomical observations.
