# Does a finite-binding clock keep its internal mass differences as the period grows?

The finite-binding mechanism by itself loses its mass splitting in the refinement $ph^2=12$. A single extra positive term, the squared difference in the relative internal coordinate, preserves a finite splitting and allows all tested sectors to approach the same three-dimensional relativistic timing law. The extra term supplies the limiting spectrum. Its strength is a new physical assumption.

## Operator and calibration

Use the two-body Hamiltonian H on the three-dimensional base from round 17. Each constituent hops with unit amplitude, carries a central label modulo p and feels a contact attraction of strength $U=8/h$ when the base sites coincide. We restrict to opposite internal characters $r,-r$, with r held fixed on refinement. Write $B=2\pi r/p$, $p=12/h^2$ and $K=hk$ for the dimensionless center momentum. As in round 17, the exact relative-coordinate Hamiltonian at separation d acts by opposite nearest-neighbor hops with coefficients
$$
-2\cos[(K_x-Bd_y)/2],\qquad
-2\cos[(K_y+Bd_x)/2],\qquad
-2\cos(K_w/2)
$$
and a diagonal potential $-U\delta_{d0}$. Let $E_r(K)$ be the lowest bound energy and $E_*=E_0(0)$. At U above 12 the contact trial state lies strictly below the free band and the rank-one attraction permits only one such bound state. Replacing each trial vector by its modulus and all hopping amplitudes by two lowers or preserves the expectation, so $H\ge E_*I$ in every sector.

Let S advance the first central label by one unit and leave the second fixed. On fields depending on their difference this is one step of the relative coordinate. Advancing one and retreating the other would instead give two steps. The new wave equation is
$$
\Phi_{tt}+\left[I+\frac{U}{2h^2}(H-E_*I)+\frac{2I-S-S^\dagger}{h^4}\right]\Phi=0 .
$$
The reference is shared by all harmonics at each U. It varies with U. The bracket is bounded below by I because the new term is a positive square. The convention gives unit neutral rest frequency. It differs from the massless neutral calibration of the constrained pair in round 15. The new term contributes $4\sin^2(B/2)/h^4$ to the squared frequency, as verified on 100 label stencils. Its scaling treats an internal step as an area of order $h^2$. This interpretation and the independent interaction were imposed.

## Two mechanisms separated

Write $\alpha=2\pi r/12$, so $B=\alpha h^2$. The fourth-order closed-walk expansion for the contact level at rest is
$$
E_r(0)=-U-24/U-[288-128(1-\cos B)]/U^3+O(U^{-5}).
$$
The sector difference in the remainder is $O(B^2/U^5)$. At rest the coefficients are even in B. A length-j walk from contact reaches distances at most j and its second B derivative is bounded by a polynomial in j times the bound on the absolute walk weights. The resolvent series for large U still converges with this polynomial factor. Expanding its isolated simple contact root therefore gives the same small-angle bound termwise for the remainder.

With the common normalization, the two contributions to the squared rest frequency obey
$$
\frac{U}{2h^2}(E_r(0)-E_*)=\tfrac12\alpha^2 h^4+O(h^6),\qquad
\frac{4\sin^2(B/2)}{h^4}=\alpha^2-\frac{\alpha^4 h^4}{12}+O(h^8).
$$
The finite-binding splitting vanishes. The added relative Laplacian contributes all of the finite limit. At fixed physical momentum, two-hop translation supplies the term $4\sum_i\sin^2(hk_i/2)/h^2$ in the squared frequency. Corrections from longer walks at fixed k are $O(h^2)$ including their momentum derivatives. Thus
$$
\omega^2=1+\alpha^2+|k|^2+O(h^2),\qquad
R=\frac{\omega-k\cdot v}{\omega_r(0)}
=\sqrt{1-|v|^2}+O(h^2),\quad v=\nabla_k\omega .
$$
These are limits for bounded k and fixed harmonic r. The expression for R measures phase at the center of a narrow moving envelope.

## Full spectral calculation

The numerical operator retains the finite attraction and all orders of constituent hopping. We used six spacings from 1/4 to 1/128, seven sectors r = 0 through 6, and one rest plus eight moving configurations in each case. At target speed β = 0.6 or 0.8, momentum was set using the predicted limiting rest frequency $\sqrt{1+\alpha^2}$ times $\beta/\sqrt{1-\beta^2}$ along X, Y, W or (1,2,2)/3. The exact group velocity uses the derivative of the hopping matrix in the computed eigenstate. The launch error compares that velocity to the target vector. The clock error compares R to the relativistic prediction at the actual velocity.

* At target speed 0.8, the maximum vector velocity error fell from 0.11811 to 0.00011964. The maximum clock errors over the 28 preparations were 0.013852, 0.008203, 0.002435, 0.0006346, 0.0001603 and 0.00004018. At the finest spacing the actual rates ranged from 0.60000024 to 0.60011931.
* At 0.6, the final rates were 0.79999740 through 0.80001518 and the largest clock error was 0.00000489.
* At the finest spacing the measured rest frequencies were 1.000000, 1.128785, 1.447972, 1.862096, 2.320881, 2.802480 and 3.296908. Their largest relative discrepancy against $\sqrt{1+\alpha^2}$ was $5.46\times10^{-10}$ or less.

## Controls

Deleting the relative Laplacian leaves the r = 6 squared mass excess at 0.0211623 for h = 1/4 and $1.8385\times10^{-8}$ for h = 1/128. Dividing the latter by $h^4$ gives 4.93525 against the prediction $\pi^2/2=4.93480$. Replacing its stiffness by $h^{-2}$ yields squared mass 1.0006024 at h = 1/128. Replacing it by $h^{-6}$ yields 161704.60. The chosen exponent is essential to a nonzero finite internal contribution in this family.

The rotor term vanishes for r = 0. Keeping only $U+24/U$ in place of the full subtraction $-E_*$ gives a negative neutral squared frequency approaching −1.25. Including the common fourth-order correction $288/U^3$ yields positive values from 0.93396 to 0.99994. The exact reference avoids that calibration error.

## Numerical checks and limitations

For the tiny sector splittings we avoid subtracting nearly equal energies. If f and g are the reference and test eigenstates, then
$$
E_r(K)-E_*=\langle f,(H_r(K)-H_0(0))g\rangle/\langle f,g\rangle .
$$
Each changed hop is evaluated as $4\sin^2(q/4)$ where its hopping coefficient is $-2\cos(q/2)$. The computed normalized squared-frequency differences also agree with direct differences of binding shifts within $5\times10^{-9}$ in absolute terms. We iterate the isolated contact eigenstate on relative cubes of radius 11, 9 or 7 according to U. Interior and first-exterior-shell residuals give estimated velocity-component errors from imperfect eigenvectors below $3\times10^{-11}$, using twice the hopping derivative norm times the residual divided by the spectral gap and converting to physical units. This estimate excludes rounding and the frequency prefactor. X and Y exchange checks agree within $10^{-8}$. The 378 solves reproduce with python3 run.py and a C++17 compiler.

The pair is a field in two-body configuration space. The relative eigenfunction becomes concentrated on coincident sites as h decreases. The calculation establishes the low-energy dispersion and comoving phase of this branch. It does not produce a self-assembled clock, a gravitational coupling, or a principle selecting the extra operator.
