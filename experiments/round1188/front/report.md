# A faster packet in the compensated model

The [edge square](../../round1183/response/report.md) cancels the change of relaxed stiffness exactly. This does not force every signal to obey the relaxed speed at fixed exchange rate relative to lattice crossing. In the constant-coefficient principal system at Ωh=.1, a wave packet on the upper branch traveled at 1.06019, beyond the relaxed .97468. This is a different model and limit from the sharp weak-wave result in R1178.

## Linear principal system

Linearize about equal affine strain s=.5, equilibrium edge variables, mean B=.95. Work in lattice time, r=Ωh and consider a singular mode of the internal incidence matrix with squared singular value μ. Write a=s²μ. Rescaling the edge coordinate by h/r to unit kinetic mass in lattice energy units gives the quadratic energy per spatial cell

    (u′² + y′² + B(Δu)² + (r y + √a Δu)²)/2.

Here Δ is the unscaled forward difference. We drop the lower-order on-site curvature. In lattice time that contribution is h² times the background-dependent internal Hessian. We isolate it by taking h to zero at fixed r, fixed lattice observation time and bounded physical background on the observed patch. We make no uniform approximation over infinite distances on an unbounded affine profile. The result is for the homogeneous principal problem.

For d=2sin(k/2), 0≤k≤π, the stiffness matrix has trace r²+(B+a)d² and determinant B r² d². The two nonnegative frequencies are

    ω± = (√((cd+r)²+a d²) ± √((cd−r)²+a d²))/2,    c=√B.

At k=0 the acoustic slope is c and the upper slope zero. For a>0 the half-difference of the two norms as a function of d has nonincreasing derivative from c to zero, by comparing second derivatives a r² divided by the respective cubed norms. Thus the acoustic speed is at most c. For the upper branch, put x=d/r and let F(x) be the half-sum of the two norms with r replaced by 1 and d by x. The group speed is F′(x)√(1−r²x²/4). Since F′ increases from zero to √(B+a), the maximal speed decreases with r. The exact dividing rate is

    r* = sup over F′(x)>c of (2/x) √(1−B/F′(x)²).

The upper branch exceeds c precisely for r<r*. Numerical optimization across the 13 positive eigenvalues gives the largest threshold .37828 for μ=.9045085. These estimates are numerical, with no interval certification.

## Packet check

The [protocol](protocol.md) fixed the packet parameters before computing the branches. [Fourier evolution](packet.py) diagonalized the two-coordinate energy matrix independently at every wave number, using the real right-moving upper packet and its conjugate. The initial energy within 180 sites was 99.9979%. After 1500 lattice time units 99.859% was to the right of c times elapsed time and 80.30% was at least 90 sites farther. The mean speed was 1.060195 against maximum 1.060282. The initial Gaussian already had 1.67% of its energy beyond 90 sites. This comparison measures packet transport. It is distinct from a bound excluding arbitrarily early tails.

Run the R408 Python environment on bands.py and packet.py. Dispersion (`bands.log`) and thresholds and energies (`packet.log`) are archived here.
