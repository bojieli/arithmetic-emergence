# Which energy advances the clock?

The scalar model has a positive semidefinite conserved energy involving only nearby sites. With the canonical phase-space convention below, a different quadratic generates the exact discrete update through a continuous Hamiltonian flow. They agree to leading order at low frequencies. The tick supplies a map. To assign physical energies one must also choose a clock, a symplectic normalization and a prescription for evolution between ticks.

## One operator ties together diffusion, waves and energy

Let \(L=4I-\mathrm{Adj}\) on the two-generator Heisenberg group with both inverse steps, or on a finite quotient with steps counted with multiplicity. For real fields use the counting inner product, and take a positive duration \(\Delta\) per tick. Define
\[
C=I-L/8,\qquad B=(I-C^2)/\Delta^2.
\]
The recurrence is \(u_{j+1}=2Cu_j-u_{j-1}\). The self-adjoint contraction \(C\) has spectrum in \([0,1]\). It is precisely the lazy walk that stays with probability one half and uses each directed generator with probability one eighth.

The initial conditions \(u_0=f, u_1=Cf\) give \(u_j=T_j(C)f\), where \(T_j(\cos\theta)=\cos(j\theta)\). If \(r_j=\langle\delta_e,T_j(C)\delta_e\rangle\) is the local displacement echo and \(p_n=\langle\delta_e,C^n\delta_e\rangle\) is the return probability, then
\[
p_n=2^{-n}\sum_{a=0}^n {n\choose a} r_{|n-2a|}.
\]
This follows by expanding \(\cos^n\theta\). The reverse relation follows from the polynomial \(T_n\). Thus ideal return probabilities at all times and ideal local echoes encode the same local spectral measure. Converting noisy moments to high-degree polynomials can be unstable. Global reconstruction of the group does not follow.

## Exact conservation and canonical phase space

Put \(q=u_j\) and \(p=(u_{j+1}-u_{j-1})/(2\Delta)=(Cq-u_{j-1})/\Delta\). Adopt the canonical form \(\Omega((q,p),(v,w))=\langle q,w\rangle-\langle p,v\rangle\). This choice fixes unit mass per site. The update is
\[
U=\begin{pmatrix}C&\Delta I\\-\Delta B&C\end{pmatrix}.
\]
The identities \(C^2+\Delta^2 B=I\), \(CB=BC\) and self-adjointness directly give \(U^T J U=J\), where \(J=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)\). The exact invariant is
\[
E=\frac12(\|p\|^2+\langle q,Bq\rangle)
=\frac{1}{\Delta^2}\left(\frac{\|u_j-u_{j-1}\|^2}{2}
+\frac{\langle u_{j-1},Lu_j\rangle}{8}\right).
\]
Expand the first expression using the centered momentum to obtain the second. Conservation follows by substituting \(U\). Positivity also has a local proof. Since \(C^2\) is symmetric stochastic,
\[
\tfrac12\langle q,Bq\rangle=\frac1{4\Delta^2}\sum_{x,y}C^2(x,y)(q_x-q_y)^2 .
\]
Only sites at most two steps apart occur. On a connected finite quotient only a constant displacement at rest has zero energy.

## The principal generator

At spectral value \(C=\cos\theta\), \(0\le\theta\le\pi/2\), write \(b=\sin\theta/\Delta\). For \(b>0\), in coordinates \((bq,p)\) the map rotates clockwise by \(\theta\). Hamilton's equations for \(E\) alone give \(\dot q=p,\ \dot p=-b^2 q\), a rotation by \(\sin\theta\) in one tick. For example, at \(\theta=\pi/2\), starting from \((q,p)=(1,0)\), the lattice gives \(q'=0\) while the flow of \(E\) gives \(q'=\cos 1\).

Set
\[
R(C)=\frac{\arccos C}{\sqrt{I-C^2}},\qquad R(1)=1,\qquad
\mathcal H_0=\tfrac12\big(\langle p,Rp\rangle+\langle q,RBq\rangle\big).
\]
Functional calculus uses the continuous extension at one. Hamilton's equations are \(\dot q=Rp,\ \dot p=-RBq\). Thus
\[
\Delta^{-1}\log_{\mathrm{principal}} U
=J\,\mathrm{Hess}\,\mathcal H_0
=\begin{pmatrix}0&R\\-RB&0\end{pmatrix}.
\]
Indeed the modal angular increment is \(Rb\Delta=\theta\) and the logarithm has imaginary parts in the principal range. At \(\theta=0\) the map is the shear \((q,p)\mapsto(q+\Delta p,p)\). Its nilpotent part squares to zero and its generator is free motion with energy \(p^2/2\). A constant velocity at zero frequency can give linear growth of displacement even while energy stays constant. On the infinite group a nonzero constant field is outside counting \(\ell^2\).

Every nonzero modal energy can be reweighted by a positive frequency-dependent factor without breaking conservation. The principal factor satisfies \(1\le R\le\pi/2\), with \(R=1+\theta^2/6+O(\theta^4)\). The two forms are uniformly comparable and approach each other in relative error on a shrinking low-frequency band. For the homogeneous scaling \(\Delta=h\), multiply both the symplectic form and the energy by the cell volume \(h^4\). On smooth compact sampled displacement and momentum, both energies then converge to
\[
\frac12\int\left(p^2+\frac{(Xq)^2+(Yq)^2}{4}\right)dx\,dy\,dz .
\]
Indeed \(B=L/(4h^2)-L^2/(64h^2)\), and \(Lq=O(h^2)\) in the weighted norm by the shift expansion. The same bound holds for \(Lp\). The continuous ratio \((R(C)-I)/(I-C)\) is bounded, so the extra position contribution is bounded by a constant times \(\|Lq\|_{2,h}^2/h^2\) and the momentum correction also vanishes.

## Locality and ambiguity between ticks

Although the tick and \(E\) have finite range, the principal generator has arbitrarily long couplings on the infinite group. To quantify them, put \(D=(I-C)/2\). Integrating an elementary rational function and expanding the geometric series yields
\[
R=\int_0^1 [I-D(1-s^2)]^{-1}\,ds
=\sum_{n\ge0} D^n\int_0^1(1-s^2)^n\,ds.
\]
Since \(\|D\|\le1/2\), truncation at degree \(N\) has range at most \(N\) and norm error at most \(2^{-N}\) for \(R\). On the infinite group this approximation cannot terminate exactly. In fact a stronger obstruction holds.

### No autonomous finite-range linear interpolation on the same two fields

Suppose a real time-independent linear generator \(A\) commutes with all left translations and has finite spatial range on the infinite group. Such an operator is a two-by-two matrix of finite convolution kernels. If \(e^{\Delta A}=U\), evaluating kernels on the characters \(X=z=e^{ik},Y=1\) would yield a two-by-two Laurent-polynomial matrix \(A(z)\) with
\[
e^{\Delta A(z)}=U(z),\qquad \det U(z)=1,\qquad
\tfrac12\operatorname{tr} U(z)=\frac34+\frac{z+z^{-1}}8.
\]
Evaluation passes through the exponential because its series converges in absolute convolution norm. Equality as operators implies equality of the kernels by testing on a point mass.

On the unit circle, \(\Delta\operatorname{tr} A(z)\) lies in \(2\pi i\mathbb Z\) by the determinant identity. It is continuous and real at one, hence zero throughout. By the Cayley–Hamilton identity \(A(z)^2=-\det A(z)I\). It follows that
\[
\cos\!\left(\Delta\sqrt{\det A(z)}\right)
=\frac34+\frac{z+z^{-1}}8.
\]
The left side is an entire power series in the determinant. Equality extends from the unit circle to the punctured complex plane. A constant determinant fails immediately. A nonconstant Laurent polynomial has a pole at zero or infinity. Approaching that pole along a ray where the leading term is negative real, the imaginary part of its square root grows like a positive power of inverse distance in a local coordinate. The cosine grows exponentially along that ray whereas the right side has only a simple pole. This contradiction excludes every such generator, including any alternative logarithm branch.

### A finite number of extra linear fields

The same obstruction persists under a specified hidden-state extension. Assume finitely many real components per site, an autonomous translation-invariant finite-range linear generator, and fixed linear initialization and readout respecting characters, for instance finite convolutions. Require agreement for every integer tick and every visible initial condition. On each character the resulting matrices must satisfy
\[
P(z)e^{n\Delta A(z)}Q(z)=U(z)^n\quad (n\ge 0).
\]
This is stronger than matching a single sample after each external reset.

Let \(\mu(z)\) be a root of \(\mu+\mu^{-1}=2C(z)\), where \(C(z)=3/4+(z+z^{-1})/8\). Cayley–Hamilton applied to \(e^{\Delta A(z)}\), followed by compression with \(P,Q\), gives an annihilating polynomial for \(U(z)\). Therefore \(\mu(z)\) is an eigenvalue of \(e^{\Delta A(z)}\). On a small complex disk around a generic point of the unit circle choose analytic branches of \(\mu\) and \(\log\mu\). For every point on the arc at least one integer \(k\) satisfies
\[
\det\!\left[(\log\mu(z)+2\pi i k)I-\Delta A(z)\right]=0.
\]
At least one fixed \(k\) makes this identity hold on the disk. Otherwise the countable union of discrete zero sets would fail to cover the arc.

Continue this identity along a path avoiding zero and the finite set of zeros of \(C(z)^2-1\), out to a sufficiently large circle. Neither root ever vanishes along the path. Near infinity the two roots are asymptotic to \(z/4\) and \(4/z\), so one turn around that circle returns each root to itself and changes its logarithm by \(\pm2\pi i\). Repeated turns force infinitely many distinct eigenvalues of the same fixed finite matrix at the starting point on the large circle. This is impossible. This argument also blocks a differentiable nonlinear extension **if** linearization at a common homogeneous equilibrium gives the stated assumptions. A running internal clock need not be such an equilibrium.

### What restores locality

A time-dependent, externally sequenced local Hamiltonian works exactly. With \(K=L/(4\Delta^2)\), apply the three shears in order
\[
p\gets p-\tfrac{\Delta}{2}Kq,\qquad
q\gets q+\Delta p,\qquad
p\gets p-\tfrac{\Delta}{2}Kq.
\]
The resulting matrix is \(U\) since \(C=I-\Delta^2 K/2\) and \(B=K(I-\Delta^2 K/4)\). Each shear is the flow of the potential or kinetic energy separately. To fit a duration \(\Delta\), double their respective Hamiltonians for durations \(\Delta/4,\Delta/2,\Delta/4\). The external order of these operations is extra structure. The obstruction assumes infinite space, finitely many components per site, translation symmetry, finite range and a continuous *autonomous* linear flow with the stated readout. It leaves the local discrete map intact.

### Branches and units

On any positive oscillator mode one can replace \(\theta\) by \(\theta+2\pi k\), \(k\) integer, in the numerator of the weight. This leaves each integer tick unchanged, even for \(k=1\) with positive energy, and reverses both coordinates relative to the principal trajectory at half a tick for odd \(k\). Such alternatives exist on finite quotients, or on spectral bands separated from zero. A common nonzero branch extending all the way down to zero would give an unbounded weight. Requiring a continuous spectral weight connected to free motion removes these extra windings on a connected angle interval containing zero.

Changing \(\Delta\) at fixed recurrence leaves the recorded sequence unchanged. Angular frequencies scale as \(\theta/\Delta\). For fixed consecutive displacements the centered momentum scales as \(1/\Delta\), and both quadratic energies as \(1/\Delta^2\). Multiplying the symplectic form and the Hamiltonian by the same mass factor also preserves the flow. The model supplies no absolute energy unit, quantum of action, gravitational coupling or explanation for the existence of a clock. Its classical generator specifies how chosen canonical fields change with an assumed continuous time parameter.

## Reproducible checks

Run `python3 energy.py` in this directory to write `energy.json`. Only the standard library is needed.

* On the full 125-site group of upper unitriangular triples modulo five, exact rational arithmetic preserved \(E=21111/8\) and a two-solution symplectic pairing of 1236 for 96 steps. Each step also agreed exactly with the three scheduled shears. This quotient reduces all three coordinates. It differs from imposing a period on the center alone.
* The walk and the independently iterated wave satisfied the return identity exactly at all 97 ticks from zero through 96.
* Across 257 angles at tick durations \(1/4,1,4\), including the free shear, the largest matrix-entry error for the principal and tested extra-turn flows at integer time was \(3.19\times10^{-13}\) or less. The largest error using the unweighted energy as generator exceeded 0.63. At half a tick the two branch choices differed by almost 2 in a diagonal entry.
* The degree-24 approximation to \(R\) had maximum sampled error \(1.03\times10^{-8}\) or less, consistent with the analytic uniform bound \(2^{-24}\).
