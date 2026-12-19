# Which dimensions can a low-frequency observer detect?

For the single nonlinear lattice at period 12, the lowest angular frequency of a propagating linear wave with internal structure is about 1.10452524. Below it, all propagating linear waves are uniform across the twelve internal states. Their cumulative count grows as the cube of frequency near zero. This derives the low-frequency visibility of three directions given the graph. The choice to include X, Y and W remains an input.

## The linear problem

Write $\psi=1+u+iv$ with real u and v and $L=-\Delta$ the positive six-neighbor graph Laplacian. Linearizing $i\dot\psi=L\psi+(|\psi|^2-1)\psi$ gives $\dot u=Lv$ and $\dot v=-(L+2)u$. Each positive Laplacian eigenvalue λ gives one positive angular frequency $\omega=\sqrt{\lambda(\lambda+2)}$. Sector pairs k and −k can be combined to make real perturbations. The zero mode is a special uniform phase and density variation of measure zero in this counting.

## Minimum over all wavevectors

The graph has X incrementing x, Y incrementing y and adding x to z modulo 12, and W incrementing w. Fourier transform in y,w,z with angles b,c and $2\pi k/12$ respectively. Set $q=12/\gcd(12,k)$ and $a=2\pi k/12$. A Bloch wave along x gives a q-dimensional operator acting on f with twisted boundary $f_{j+q}=e^{i\beta} f_j$,

$$
(Lf)_j=(4-2\cos(b+aj)+2-2\cos c) f_j-f_{j-1}-f_{j+1}.
$$

The lowest energy has c = 0. For each b, replacing f by its pointwise magnitude and setting the twist to zero cannot increase the energy because each X edge contributes a squared difference. With this periodic boundary, use the discrete Fourier basis $e^{iajl}$ indexed by l from zero through q−1. These are all q Fourier modes since the fraction k/12 reduces to denominator q. The diagonal cosine in j becomes hopping in l carrying the phase b. The X hops become a real diagonal. Taking magnitudes again removes b without increasing energy. Thus b = c = β = 0 attains the global minimum. No sampling assumption about band minima enters the result.

At this minimum, $M=8I-L$ is a nonnegative symmetric matrix. For any positive vector v, its largest eigenvalue lies between the extreme component ratios $(Mv)_j/v_j$. To see this, take its positive eigenvector as a weight and sum the two componentwise inequalities. The program finds a test vector by power iteration then rounds it to positive integers. It recomputes the ratio bounds with integer arithmetic. The only irrational matrix entries involve $\sqrt{3}$. Integer square root gives its lower bound to $10^{-18}$, with one unit allowance for the opposite sign. Integer division in the hopping terms adds at most one more unit. The output field lambda_bracket_scaled_1e18 gives certified integer endpoints to divide by $10^{18}$. The separate floating estimates are diagnostic.

The first internal sectors are k = 1 and 11 with λ between 0.48995839153006 and 0.48995839153026. As a check, k = 6 has λ equal to $4-2\sqrt{2}$ by direct diagonalization of its two by two matrix. The threshold applies to freely propagating linear modes around the homogeneous unit state. It does not exclude evanescent responses or nonlinear mixing.

## Counting acoustic modes

The neutral sector has $\lambda=4\sum_j\sin^2(Q_j/2)$ for the three momenta Q. Hence $\omega=\sqrt{2}|Q|+O(|Q|^3)$. The volume of the low-frequency ball divided by $(2\pi)^3$ gives a cumulative count per base site

$$
D(\omega)=\omega^3/(6\pi^2\,2^{3/2})+O(\omega^5).
$$

Counts per full graph vertex have an extra factor 1/12. The ordinary density per unit frequency grows quadratically. On midpoint grids of sizes 1024 through 8192 per axis the program counts all momenta below each cutoff by symmetry and binary searches on the third coordinate. At the finest resolution, cutoffs 0.05 and 0.10 contained 410,184 and 3,271,312 points. The base-two logarithm of the count ratio is 2.99553. For 0.4 to 0.8 it falls to 2.82016 as dispersion becomes significant. All cutoffs stay below the first internal threshold. Grid size here controls quadrature accuracy while microscopic spacing stays fixed at one.

Run python3 run.py using only the standard library to regenerate results.json.
