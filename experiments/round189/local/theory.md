# Projecting the forced neutral equation before averaging

The directions in launch.json come unchanged from R186. A left sender in column a occupies only y=0. A right sender covers row b for counter harmonic m=1 or row 3b for m=2. Write the free real fields as the real parts of

$$
A_{xy}e^{im\delta z},\qquad B_{xy}e^{i(m\delta z+\delta w)},\qquad \delta=2\pi/5.
$$

A and B denote complex amplitudes for one pair. Omit common phases and divide by the common input amplitude h. Both initial positions and canonical momenta include the corresponding direction coefficients. Define $\lambda=2-2\cos\delta$ and
$$
(L_m A)_{xy}=4A_{xy}-A_{x+1,y}-A_{x-1,y}-e^{im\delta x}A_{x,y+1}-e^{-im\delta x}A_{x,y-1}.
$$
A evolves with $L_m$, B with $L_m+\lambda$. All coordinates cycle modulo five. The projected neutral variable is
$$
Z_{xy}=\frac{2}{25}\sum_{z,w}u_{xywz}e^{-i\delta w}.
$$

At leading order, counter averaging in the squared difference of an edge cancels cross terms between unequal m. On a transverse edge let $D$ be the oriented covariant difference. The $w=1$ coefficient from the squared edge difference weighted by one half is $\overline{DA}\,DB/2$. On axial edges $DA=0$. Summing the four incident transverse edges gives exactly the graph product identity
$$
J=\tfrac12\left(\overline{L_m A}\,B+\overline A\,L_m B-L_0(\overline A B)\right).
$$
The last term sums to zero globally and cannot in general be dropped locally. It is needed even when the sensor reads only one position.

Use $D_0=L_0+\lambda$, $T=1-K\epsilon^2 D_0/[12(1+K)]$, $\epsilon=1/8$, $K=.20890894205034952$. Define $V$ as the leading term of $Z/(\gamma h^2)$ for a single pair, with zero initial position and momentum. With $\Delta=.025$ and $\tau_n=\Delta K g_n^2$ halved at n=0, theory.cpp updates
$$
R_{n+1}=R_n+\tau_n[-D_0V_n+g_n T J_n],\qquad
V_{n+1}=V_n+\Delta R_{n+1}/(g_ng_{n+1}).
$$
The charged momenta use the same step with their respective negative Laplacians as the only force. The four periodic factors are $1,r,r,1$ from tile.inc. These are discrete perturbation equations at the simulated step size, with no continuous-time approximation. The leading prediction for two pairs is the sum of the individual projections, with the second multiplied by $e^{.181i}$. Neutral forcing starts at order $\gamma h^2$. Its response modifies the charged fields at order $\gamma^2 h^3$ through the modulated bond stiffness. The next interaction contribution to the normalized neutral response can thus scale as $\gamma^2 h^2$ on a fixed time interval.

## Constraint count and conditioning

The aperture is fixed and symmetric about zero under either reflection. At a fixed m the origin response for (−a,b) is the conjugate of (a,b), since x reflection conjugates the twisted links. The same is true of (a,−b) by y reflection. Both reflections together preserve the response. The real part consequently has at most nine independent rows (three unsigned choices of each operand), the imaginary part four (zero if either operand vanishes). The targets share those symmetries. The rank bound is 26 real constraints across the two pairs. It is attained for a single site at the longer windows.

The gauge shear $x'=x-a,\ z'=z-ay$ sends the left point to zero, and multiplies the right wave by $e^{im\delta a b'}$ with $b'=b$ or $3b$. Since $2\cdot3=1\bmod5$, this is $e^{i\delta ab}$ for both channels. A full x row average erases the remaining translation. Reflection then leaves just three real gain curves per pair. A three-site x average instead convolves the dephased traces over a with the kernel $(1,1,1)/3$. The eigenvalues $(1+2\cos(2\pi k/5))/3$ are nonzero and the constant target is fixed. Thus for an exact solution at leading order the feasible temporal weights are identical for a single site and three adjacent x sites. Numerical weights differ by less than $1.5\times10^{-12}$ at 200 samples. Nonlinear responses can differ after filtering because the actual input combines two distinct column locations and harmonics.

Stack all 50 complex response traces as 100 real rows, and likewise split the targets $e^{i\delta ab}$. Each truncated SVD solves for the shortest real temporal vector in the retained right singular subspace by dividing the projected target components by the singular values. Keep only singular values above $10^{-12}$ times the largest. The initial selection criterion from protocol.md adds $10^{-7}\lVert f\rVert_1$ to the worst individual complex residual. It is a stipulated penalty, not a bound on the physical dynamics. High temporal amplification can make exact linear fits unusable. The expansion also need not be uniformly accurate at long times.

## Error gates

For two products p and q the expected filtered coefficient is $e^{i\delta p}+e^{.181 i}e^{i\delta q}$. The minimum pair separation is .212488 and so is the minimum radius separation between differences. An acceptance radius .09 is therefore unambiguous. For both tests a missing reading is a failure on an active quadruple. In summary.txt and longsummary.txt the fields following the filter tag are ordered correct, wrong, silent, radial correct and wrong, four ordered false counts for missing A through D, ordered false with coupling off, and all radial false counts. The final fields are maximum normalized active error, maximum normalized departure from the single-survivor or zero prediction, ordered decision margin including omissions, and a sufficient scalar bound on additive error per measured complex coefficient. The last bound multiplies the positive margin by $\gamma h^2/\lVert f\rVert_1$. This is a deterministic observation tolerance conditional on the recorded trajectories.

