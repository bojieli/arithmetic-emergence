# One long wave loses access to the three-wave resonance at refinement 32

**For a physical wave number of magnitude 1, a phase-matched three-wave interaction exists through refinement 31. At 32 and above, the three positive phases cannot add up to one turn.** This is a statement about one channel in the model. It excludes neither ordinary scattering nor higher-order resonances.

![An upper bound on phase excess and the measured low-frequency response](cutoff.png)

## Analytic threshold

Use the [neutral wave conventions](../../round247/resonance/theorem.md) with three active axes. Physical spacing is $.2/n$ and the diagonal soft wave has microscopic component $q=.2/(n\sqrt3)$. Seek high partners of components $\pi-\beta$ and $\pi+\beta-q$ along each axis. Their sum with the soft momentum is zero modulo $2\pi$. Select travelling modes with the same temporal sign.

For the four-tick matrix let $u=2+.04(f_0-\lambda)$ and $v=2+.04(f_1-\lambda)$. Its half trace gives

$$
\cos\theta(\lambda)=1+[(uv)^2-(u+v)^2]/2.
$$

The derivative is $-.04(u+v)(uv-2)$, strictly negative through the corner eigenvalue $C=12(1+K_0)$. Both spatial stencils have this same free dispersion. For a unit physical wave vector of any direction, $1-\cos x\le x^2/2$ implies

$$
\lambda_{\mathrm{soft}}\le(.2/n)^2(K+25H)\le (1+K_0)/n^2.
$$

For $n\ge32$ the smallest possible soft cosine thus exceeds $2\cos^2\theta(C)-1$ by at least $1.1349\times10^{-5}$. Since $\pi/2<\theta(C)<\pi$, this proves the soft phase plus twice the maximal high phase is strictly less than $2\pi$.

For each n from 1 through 31 the interval calculation brackets a root of the real-part equation $\cos\theta_3=\cos(\theta_1+\theta_2)$ in the stated diagonal geometry. The sine of the first two phases' sum is negative, so the solution has total phase $2\pi$. The temporal vertex and filter products exclude zero and both stencils give strictly positive spatial factors. The proof covers ideal tuning and the printed logarithmic constants. It uses directed 80-digit interval arithmetic. The cosine series includes terms through degree 40 at arguments of magnitude below 2, with the remainder bounded by $2^{42}/42!$. Floating approximations only locate candidate brackets.

## Independent time evolution

The GPU runs use exact closure in momentum on periodic rings, rounding the two independent indices. The field is real and depends on x+y+w, an exact subspace. The ring approximation to physical wave number 1 need not satisfy exact temporal phase matching. The forecast uses its actual momenta. Each of the three launched wave pairs carries the same initial free energy per site. Signed runs with opposite overall amplitudes isolate the leading cubic coefficient. The recorded uniform kinetic mode and remaining unoccupied modes are counted separately.

For three distinct wave vectors the cubic spatial coefficient is $-\gamma T_1T_2T_3(D_1+D_2+D_3)$. In the [free energy change formula](../../round247/resonance/theorem.md) multiply by the three-wave temporal overlap and by $i n^2(\theta_1+\theta_2+\theta_3)/4$. For each individual mode differentiate only its own phase, replacing the sum by that phase. Multiply by the initial amplitudes and accumulate the finite geometric sum with the actual detuning. The real signed response includes twice the real part.

Across 49 paired runs, 31 total responses and 17 slow-wave responses exceeded the prespecified resolution threshold. Each of the two high waves gave 30 resolved responses. All 108 resolved comparisons had the predicted sign and peak errors below .378% of their respective predicted peaks. The measured zero-coupling drift was below $6.44\times10^{-15}$ of launch energy, and the relative initial calibration error stayed below $9.21\times10^{-13}$.

Over 2,048 periods the resolved slow response fell from $6.80\times10^{-6}$ of its own energy at n=1 to $3.94\times10^{-7}$ at 4 and $7.24\times10^{-9}$ at 16. At 30, extension through 16,384 periods barely resolved a response of $1.10\times10^{-10}$. At 31 and 32 neither long run resolved the slow component. In the long n=32 case the uniform kinetic energy reached $8.59\times10^{-7}$ and other nonuniform modes $1.94\times10^{-6}$ of one initial wave energy, much larger than the selected signed signal. Opposite-sign subtraction matters. A deliberately detuned case at n=32 gave a measurable total transient of $6.66\times10^{-9}$ of one initial energy even though the exact all-positive phase match is excluded.

The phase cutoff follows from analysis. The measurements alone lack the resolution to establish its location. The threshold moves if the wave number or interaction order changes.

[Design](protocol.md) · Proof output (`certified.json`) · Measurements (`results.json`) · [Reproduction](replay.md) · Vector figure (`cutoff.svg`)
