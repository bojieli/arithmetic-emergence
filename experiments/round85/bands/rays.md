# A local test with matched ray velocities

The finite-packet forecasts rely on an extended-probe weighting. One can ask a separate question within the leading local ray approximation. Could its trajectories at a fixed event with fixed coordinate velocity arise from one momentum-independent metric?

For the launch symmetry used here, the local isolated-band Hamiltonian has expansion

$$
 \omega(\mathbf k,\mathbf x)=\omega_0(\mathbf k)+\beta(\mathbf k)\Phi(\mathbf x)^2+\cdots .
$$

At $k_X=k_Y=0$, transverse reflection symmetry of the uniform dispersion sets the transverse velocity and its mixed momentum derivatives with $k_W$ to zero. At leading order in a weak, slowly varying bias the ray equation gives

$$
 \ddot X=-D_x(q)\beta(q)\partial_X(\Phi^2).
$$

The group speed $h\,\partial_q\omega_0$ is nonmonotonic. For target 0.68 in the first harmonic, two solutions are $q=0.0897001310$ and $0.3175172255$. The corresponding coefficients $D_x\beta$ are $8.60464\times10^{-5}$ and $1.60414\times10^{-5}$, a ratio of **5.36402**. In the second harmonic the ratio is **3.94561**. These use equal group velocities for monochromatic rays. The fitted velocities in the separate finite-packet tests require slightly different carrier wave numbers because a finite width contains a range of momenta.

Both roots are away from a turning point of the group speed. For small nonzero bias one can adjust each wave number by order $\Phi^2$ to match the two local velocities again. This changes the leading acceleration coefficient only at higher order. For nonzero transverse gradient of the squared field, the leading local ray description assigns two different accelerations at one event and velocity. A common smooth metric with universal geodesic propagation in those coordinates assigns one. This is a conditional incompatibility within the local single-band and geometric-optics approximations. It does not prove convergence of the microscopic dynamics to those rays. Higher spatial derivatives, band transitions and nongeodesic forces are outside this argument.

## Independent numerical derivation

The auxiliary rays.py script uses only decimal arithmetic. It solves for the checkerboard samples $A,B$ and the tuned Laplacian endpoint $C$ by Newton iteration on

$$
 D(B-A)+CA-F(A)=0,\qquad
 D(A-3B)+CB-F(B)=0,\qquad
 (D+F'(A))(D+F'(B))=D^2.
$$

Here $D=25$ and $\kappa=C/12-1$. At transverse cell momentum zero, factor the characteristic polynomial into even and odd parts under reversal of the five-site cell. With $a,b$ the matrix diagonals at positions 1 and 2, these are

$$
 (z-6)[(z-a)(z-b-1)-1]-2(z-b-1),\qquad
 (z-a)(z-b+1)-1.
$$

The top root is even. A physical transverse momentum $p$ puts phases $e^{\pm ihp}$ on the cycle links. Only the two permutations around the full cycle change the determinant, adding $2-2\cos(5hp)$. The top root's curvature is therefore $-2/\chi'(z)$ for $5h=1$. This determines the transverse curvature of the spatial eigenvalue without momentum differencing.

For time transfer, put $a_t=2+(F'(A)-\lambda)/D$ and $b_t=2+(F'(B)-\lambda)/D$. The four-step trace of the carrier is

$$
 y=a_t^2 b_t^2-(a_t+b_t)^2+2=2\cos(4\Delta t\omega).
$$

Differentiate analytically to find the group speed, then bisect on each branch. To derive $\beta$, propagate the paired four-dimensional transfer matrix $M$ as a polynomial through second order in the uniform bias. Reverse the checkerboard coordinates for half-period closure. The matrix is symplectic. Its reciprocal eigenvalue pairs satisfy

$$
 y^2-Ty+Q-2=0,\quad T=\operatorname{tr} M,\quad
 Q=(T^2-\operatorname{tr}(M^2))/2.
$$

If a subscript 2 denotes the coefficient of $\Phi^2$, then $y_2=(T_2y-Q_2)/(2y-T_0)$ and $\beta=-y_2/[8\Delta t\sin(4\Delta t\omega)]$. The nonzero denominator separates the partner band. The script calculates all quantities at 42 and 72 decimal digits and checks relative agreement below $10^{-33}$. The higher-precision speed residuals are below $10^{-65}$. This is a repeat-precision numerical check, without interval-certified error bounds. These values are supplementary and do not enter the primary forecasts.
