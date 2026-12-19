# A lightlike stress signal without a linear spin-two mode

**The homogeneous logarithmic rotor has zero linear overlap with transverse-traceless stress.** Two crossing scalar waves nevertheless produce a transverse-traceless (TT) Fourier peak exactly on the light cone at quadratic order. This gives a control for searches based on frequencies alone.

## Field and linear spectrum

Use the classical equation $\phi_{tt}=\Delta_{\mathbf x}\phi+\partial_s^2\phi-(1-\alpha\log|\phi|^2)\phi$, with $\alpha=0.1$. In a single circular harmonic $e^{iks}$, $k=2\pi j/12$, set $\phi=R e^{i(\omega t+ks)}(1+a+ib)$ with $\omega^2=1+k^2-\alpha\log R^2$. This is a homogeneous external background. The earlier localized Gaussian's frequency includes a further $3\alpha$ and must not be used here. For discrete internal sites replace $k^2$ with the positive discrete Laplacian eigenvalue.

At external wavenumber p the co-rotating linear system is

$$
\ddot a-2\omega\dot b+(p^2-2\alpha)a=0,\qquad
\ddot b+2\omega\dot a+p^2b=0.
$$

The inverse linear response determinant for frequency z and its zeros are

$$
D=(p^2-z^2-2\alpha)(p^2-z^2)-4\omega^2 z^2,\qquad
z_\pm^2=p^2+C\pm\sqrt{C^2+4\omega^2p^2},\qquad C=2\omega^2-\alpha.
$$

These are external rotational scalars. For $\omega\ne0$, $D(z=\pm p)=-4\omega^2p^2$ excludes any nonzero lightlike pole in this sector. For $C>0$ the lower branch has $z_-^2=-\alpha p^2/C+O(p^4)$ at long wavelength. The interval $0<p^2<2\alpha$ is unstable, since the product of the two squared frequencies is negative. The homogeneous state therefore cannot serve as a stable infinite-volume medium. Poles here describe the linear initial-value problem. A stationary equilibrium spectrum would require further justification.

For $R=1,j=0$ we integrated the real system by fourth-order Runge–Kutta with step 0.005. A stable branch starts at $a=1,b=\dot a=0,\dot b=2z^2/(p^2-z^2)$, with frequency measured from the first interpolated zero of a. The unstable branch starts along the growing eigenvector and is measured by log gain over 20 time units. Eigenvector selection uses the predicted pole, so this checks the dispersion relation without a blind mode search.

| p | Lower measured | Upper measured |
|---:|---:|---:|
|0.3|0.04985865 growth rate|1.99561666|
|0.5|0.05393463|2.07294261|
|1|0.37600154|2.37878598|
|3|2.14624144|4.14652272|

Maximum absolute error against the roots was below $3.7\times10^{-7}$.

## Selection rule for a tensor probe

In flat space the spatial stress has form $T_{ij}=\mathrm{Re}(\partial_i\bar\phi\,\partial_j\phi)+\delta_{ij}\mathcal L$. For nonzero external wavevector q define $P_{ij}=\delta_{ij}-\hat q_i\hat q_j$. Its TT part is $PTP-P\,\mathrm{tr}(PT)/2$. The isotropic term drops out exactly. The external background gradient vanishes, so the derivative term starts at second order in any perturbation, including those with additional internal harmonics. Internal stresses have no external free tensor indices.

Equivalently an external TT metric perturbation with only spatial components has vanishing trace and no linear coupling to the homogeneous field equation under minimal coupling. The volume variation vanishes and every spatial derivative of the background vanishes. There is no induced scalar exchange pole in the linear TT response. The covariant stress components can acquire the local pressure term $\mathcal L_0 h_{ij}^{TT}$ from the metric itself. It has no frequency denominator and cancels in mixed spatial stress. No independent metric equation was introduced.

## Finite-amplitude counterexample

Take two traveling lower-branch perturbations in x,z space with $p^2=u^2+w^2$, positive frequency $\nu=z_-(p)$, and

$$
a+ib=\epsilon\sum_{\pm}(\cos\theta_\pm+i\beta\sin\theta_\pm),\quad
\theta_\pm=\pm ux+wz-\nu t,\quad
\beta=-2\omega\nu/(p^2-\nu^2).
$$

Set field and velocity from this formula at time zero, then evolve the **full** nonlinear field. The observable at wavevector $(0,0,2w)$ is twice the complex Fourier coefficient of the plus polarization,

$$
S(t)=2\left\langle\frac{T_{xx}-T_{yy}}{2}\,e^{-2iwz}\right\rangle
=\left\langle|\partial_x\phi|^2 e^{-2iwz}\right\rangle
=\epsilon^2\frac{u^2(1-\beta^2)}2 e^{-2i\nu t}+O(\epsilon^3)
$$

for unit R. Brackets average over one period in each direction. Substituting $\nu=w$ into D gives $u^2(u^2-2\alpha)=4\omega^2w^2$. Choosing $u=1,w=\sqrt{0.8}/2,\omega=1$ gives $2\nu=2w=0.894427191$ and $\beta^2=0.8$. Keeping w fixed while changing u preserves the observed wavevector and shifts the frequency. A single traveling wave gives zero S by its spatial dependence on one linear combination of x and z.

| Grid | Beams | u | ε | Mean amplitude | Fitted angular frequency |
|---:|---:|---:|---:|---:|---:|
|24²|2|1|0.001|9.99748e−8|0.89438357|
|48²|2|1|0.001|9.99983e−8|0.89442458|
|96²|2|1|0.001|9.99998e−8|0.89442716|
|48²|2|1|0.002|3.99992e−7|0.89442500|
|48²|2|1|0.004|1.59995e−6|0.89442666|
|48²|2|1|0.010|9.99902e−6|0.89443829|
|48²|1|1|0.001|4.05e−20|unresolved|
|48²|2|1.18|0.001|1.10589e−7|1.15472536|

The detuned prediction is 1.15472856. Doubling seed amplitude nearly quadruples the peak. This polarization is carried by products of waves with freely chosen transverse momenta. The matched peak alone therefore does not identify a tensor propagator.

Run Python 3 on run.py with a C++17 compiler available. The embedded solver uses periodic dimensions $2\pi/u,2\pi/w$, fourth-order centered differences, classical Runge–Kutta with step $0.5/n$, and 65 samples spaced by 0.25 through time 16. Frequency is minus the least-squares slope of unwrapped phase. Maximum sampled relative drift of mean $\mathrm{Im}(\bar\phi\dot\phi)$ was below $8.8\times10^{-10}$. The lattice changes both time and space resolution simultaneously. The near-match on the finest mesh has contributions from finite amplitude and discretization and need not improve monotonically.

The experiment addresses classical linearization about an externally homogeneous background, with a two-dimensional invariant sector used for the nonlinear example. It leaves open responses about inhomogeneous states and bound or collective excitations in other regimes. No quantum two-stress correlator was calculated. The universal tensor exchange assumed in round 24 has no derivation from this linearized model.
