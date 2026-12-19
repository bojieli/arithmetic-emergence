# Conditional finite-amplitude bound

This is a bound for the primary stationary-source experiment at $e=10$, unmodulated carriers, $100≤M≤400$ divisible by ten, L a multiple of 12, and the fixed R90 label encoding. It treats arithmetic as exact. The claim is conditional on the background at the contact having checker sign and magnitude in $[s_0,s_1]=[35.11,35.31]$. [signcuda.py](signcuda.py) reran all primary launches and recorded the extrema of S times the expected sign over all contact planes, W positions and input settings. Observed values were 35.11966 to 35.29997. This checks the premise numerically and gives no rounding-error bound on the simulator itself.

Let $M_n=\overline{v^n}$ for the first-contact deviation v, and put $c_n=0.2(-1)^n/[n(n-1)]$ for $n≥2$. Since $|v|≤0.8<s_0$, the logarithm series gives

$$
H=\frac{h^2}{V}\sum_{n≥2} \operatorname{sgn}(S)^{n-1}|S|^{2-n}d_n,\quad
d_n=c_nM_n-\frac52\sum_{j=2}^{n-2} c_j c_{n-j} M_jM_{n-j}.
$$

A single wave at the aperture arrives at most once from its source plane. A contact has $v=u\cos A+w\cos B$, writing u,w for nonnegative amplitudes and A,B for the two local phases including the counter. Either amplitude may vanish. Since the counter harmonics are 1 and 2, the discrete mean removes every term with net counter frequency nonzero modulo five.

* $d_2=(u^2+w^2)/20$. Opposite checker parities under X translation by five cancel exactly.
* $d_3=-(u^2w\cos(2A-B)+uw^2\cos(A+2B))/40$. The spatially constant gain $1/V$ gives the predicted two phases.
* $d_4=u^2w^2/80+[u^3w\cos(3A+B)+uw^3\cos(A-3B)]/120$. All solo quartics cancel. The constant part of $|S|^{-2}$ cancels from the transverse sum because the remaining power of the sign is odd.
* For a solo amplitude u, $d_5=-u^5\cos(5A)/1600$ and $d_6=u^6/1920$. With constant gain, the fifth term lies at frequency 4 or 3 over L, orthogonal to both target bins for every origin.

For $n≥5$ and $|v|≤x$, $|d_n|≤0.06x^n$ since $|c_n|≤0.01$, $\max|c_j|=0.1$ and $\sum_{j≥2}|c_j|=0.2$. Define

$$
g_j=\max_{s∈\{s_0,s_1\}} |(V/s)^j-1|,\qquad
T_j(x)=0.06 x^2(x/s_0)^{j-2}/(1-x/s_0).
$$

Ignoring the common $h^2/V$ and Fourier factor two for the moment, each solo site contributes at most

$$B_s=\frac{0.4^5g_3}{1600V^3}+\frac{0.4^6}{1920s_0^4}+T_7(0.4).$$

Each actual contact contributes at most the following discrepancy from the cubic prediction after accounting for the cancellations above,

$$B_m(u,w)=\frac{(u^2w+uw^2)g_1}{40V}
+\left[\frac{u^2w^2}{80}+\frac{u^3w+uw^3}{120}\right]\frac{g_2}{V^2}+T_5(u+w).$$

The two target coefficients have errors at most

$$B=\frac{2h^2}{V}\left[4MB_s+\frac M5\sum_r B_m(E_r,E_{d-r})\right].$$

The solo allowance deliberately counts all sites, including those already charged a mixed error. For omissions only the first summand remains. Against a nominal magnitude C, the complex disk bound gives an individual phase error at most $\arcsin(B/C)$ and a combined error at most three times that.

[bound.py](bound.py) finds a blank bound below $1.65×10^{-11}$, minimum active magnitude above $9.29×10^{-9}$ and maximum phase error below 0.097 radians. These suffice for the $10^{-10}$ threshold and $π/5$ tolerance. This argument does not require a mirror or source location. It does require the stated amplitude interval, checker sign, calibrated neutral residual, no unmodeled time variation and the discrete harmonic preparation.
