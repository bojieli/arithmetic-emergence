# The clock can travel along W. Can it move equally well along X and Y?

No. Under the refinement that retains a finite rest frequency, the lowest band in each fixed nonzero internal harmonic loses transverse group velocity exponentially. At period 192, spacing 1/4, the bound on each transverse velocity component is below $8\times10^{-8}$ for each of the six harmonics tested, at **all** Bloch momenta. For the first harmonic at that spacing, a W velocity of 0.91 is attainable. This rules out interpreting the successful W clock experiment as free relativistic motion in three directions.

## Geometry and dispersion

Keep $\phi_{tt}=\Delta_{\mathrm{graph}}\phi/h^2$ and $p=12/h^2$ from round 13. In character $r=1,\dots,6$, write $B=2\pi r/p$ and $n=p/\gcd(p,r)$. For dimensionless momenta x,y,w, the XY operator is a nearest-neighbor cycle of n sites with hopping −1, twist $nx$ and diagonal
$$
d_j=4-2\cos(y+Bj).
$$
The lowest eigenvalue λ gives $h\omega=E=\sqrt{\lambda+4\sin^2(w/2)}$. Physical momentum is the dimensionless angle divided by h. Thus $v_X=\partial E/\partial x$ and likewise for Y and W. The n-site discrete Fourier transform in the basis $\exp(iB\ell j)$ exchanges shift and phase multiplication, since $r/\gcd(p,r)$ is coprime to n. With the twist distributed equally among the edges this interchanges x and y up to a sign. Hence an X bound uniform in the two angles also bounds Y.

## A bound independent of tiny eigenvalue differences

The commutator argument of round 13 also works with both phase offsets. For the unitary twisted shift S and phase multiplication T, the ground-state energy is $\|(S-I)f\|^2+\|(T-I)f\|^2$ for normalized f. Expanding their commutator gives $|\langle f,[S,T]f\rangle|\le\lambda$. Since $ST=e^{\pm i B}TS$ and $\|(TS-I)f\|^2\le2\lambda$, one obtains $\lambda\ge L=b/(1+b)$ for $b=2\sin(B/2)$.

For an upper bound choose a site whose angle is within $\pi/n\le B/2$ of zero. Take the trial vector $\cos(aj)$ at offsets $-l,\ldots,l$ around this site, zero elsewhere, with $a=\pi/(2l+2)$ and $2l+1<n$. A gauge transformation places the twist outside the support. The Rayleigh quotient obeys
$$
\lambda\le U_l=4\sin^2(a/2)+B^2(\langle j^2\rangle+1/4),
$$
where the mean uses normalized squared trial weights. This follows from $2-2\cos t\le t^2$ and reflection symmetry of the weights. The script takes the best tested U. Taking l of order $1/\sqrt B$ makes $U=O(B)$.

The current $J=2\,\mathrm{Im}(\bar f_j f_{j+1})$ is constant along the cycle with the boundary twist included. This follows from the eigenvalue equation with real diagonal. Differentiating the eigenvalue with respect to x gives $|\partial_x\lambda|=n|J|$, by placing the entire twist on one bond. At a degeneracy the same bound applies to the directional slopes by diagonalizing the derivative within the degenerate space.

In the half-circle where the cosine is nonpositive, at least $m=\lfloor p/(2r)\rfloor$ consecutive sites have $d_j\ge4$ for every y. Consider those m sites between two distinct endpoint amplitudes $f_0,f_{m+1}$. Gauge the twist away from that segment. If $U<2$, the open tridiagonal matrix on the interior has diagonal at least $4-U>2$ after subtracting λ. Its determinant D obeys
$$
D\ge\frac{\sinh((m+1)\kappa)}{\sinh\kappa},
\qquad \cosh\kappa=(4-U)/2.
$$
Indeed lowering all diagonal entries to $4-U$ preserves positivity and decreases the determinant. The constant-diagonal determinant satisfies the second-order continuant recurrence. The inverse between the first and last interior sites equals $1/D$ by cofactors, so eliminating the interior gives $|J|=2|\mathrm{Im}(\bar f_0 f_{m+1})|/D\le1/D$. Consequently
$$
|v_X|,\ |v_Y|\le \frac{n}{2\sqrt L}
\frac{\sinh\kappa}{\sinh((m+1)\kappa)}.
$$
The code uses the trivial bound one when sharper assumptions fail. To see this bound, distribute x on every bond and apply Cauchy–Schwarz to the shift term to get $|\partial_x\lambda|\le2\sqrt{\lambda}$. For fixed positive r, the exponential in p dominates the polynomial prefactor. The same argument applies to any band whose eigenvalue remains uniformly below 2 by a fixed margin. Here the trial upper bound was tested only for the lowest band.

The bound is analytical. Its printed values use ordinary floating point with ample rounding margins, without interval certification. For the first harmonic the component bounds at p = 12, 48 and 192 are below 0.0123, $3.63\times10^{-12}$ and $1.77\times10^{-52}$ respectively. Over all six harmonics the p = 12 bound is uninformative. At p = 768 every component is below $2\times10^{-34}$.

## Representative nonzero velocities

For $r\mid p$ and $n\ge4$, sample $nx=\pi/2$, y = w = 0. This twist avoids the symmetry point with zero group velocity. Delete site zero, call the remaining tridiagonal matrix after subtracting λ A and put $a=(A^{-1})_{11}$. Reflection gives equal inverse diagonal entries at both ends. The scalar Schur equation for the eigenvalue is $2-\lambda-2a-2\cos(nx)/\det A=0$. At the chosen twist, implicit differentiation gives
$$
|v_X|=\frac{n}{\sqrt\lambda\,\det A\,(1+2a')}.
$$
The script evaluates the logarithm via positive elimination pivots and a differentiated continued fraction. No subtraction of neighboring band energies occurs. At p = 12 and 48 the r = 1 sample speeds are about $2.98\times10^{-5}$ and $7.34\times10^{-23}$. At p = 192 the base-ten logarithm is approximately −94.46. These samples are not claimed to be maxima. Holding the transverse momenta fixed and maximizing over w gives $v_{W,\max}=2/(\sqrt{\lambda+4}+\sqrt\lambda)$, increasing from 0.70949 to 0.83655 to 0.91380, reaching 0.98876 at p = 12,288. W and transverse maxima concern different wave preparations.

Run python3 run.py. For small n the script independently differentiates the transfer matrix trace. For the first harmonic it checks the logarithms against a 50-digit decimal determinant recurrence with the same double-precision input λ and diagonals. The largest discrepancy in these decimal checks is below $10^{-8}$ in log base ten. This checks the calculation of tiny velocities without claiming high precision in the inputs.

The result concerns asymptotic group transport in a homogeneous low band. It leaves open motion due to external fields, coherent mixtures of bands, nonlinear excitations and the neutral sector. In particular it does not preclude local transient motion within a magnetic orbit.
