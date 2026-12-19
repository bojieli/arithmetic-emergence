# What exchanges momentum with a winding clock?

Even at rest, the winding-one clock has circulating current. A fixed connection pushes that current inward. Equal and opposite forces at opposite points cancel in the total momentum, yet the matter stress fails local conservation. Consequently the clock alone cannot consistently source a four-dimensional Einstein equation in this weak-field limit. The contracted Bianchi identity requires a locally conserved total source.

## Mechanical stress of the reduced field

Take the continuum limit of round 33's single internal harmonic. In symmetric gauge, with spatial coordinates $(x,y,w)$, use
$$
B=\pi r/6,\quad C=1+B^2,\quad A=B(-y,x,0)/2,\quad D=\nabla+iA,
\qquad u_{tt}=D^2 u-(C-\alpha\log|u|^2)u.
$$
Here $\alpha=0.1$, temporal gauge gives $E=-\dot A$, and $\mathbf B=\nabla\times A$. Define $U=(C+\alpha-\alpha\log |u|^2)|u|^2$,
$L=(|u_t|^2-|Du|^2-U)/2$, and
$$
q=\Im(u^*u_t),\quad j=-\Im(u^*Du),\quad
e=|u_t|^2-L,\quad P=-\Re(u_t^*Du),\quad
T_{ij}=\Re[(D_i u)^*D_j u]+\delta_{ij}L .
$$
Differentiation, using $\partial_t D_i u=D_i u_t-iE_i u$ and $[D_x,D_y]=iB$, gives
$$
\dot e+\nabla\cdot P=j\cdot E,\qquad
\dot P+\nabla\cdot T=qE+j\times\mathbf B .
$$
The prescribed static connection conserves matter energy. Its spatial force remains.

At rest $u=f e^{i\omega t}$, with $f^2=\exp[-\beta(x^2+y^2)-\alpha w^2]$,
$\beta=(\alpha+\sqrt{\alpha^2+B^2})/2$, $\omega^2=C+2\beta+\alpha$.
Then $j=-Af^2$ and $F=-B^2(x,y,0)f^2/2$. Integrating $x_i\partial_j T_{ji}$ by parts gives
$$
\frac{\int\sum_i T_{ii}}{\int e}
=\frac{-\int \mathbf x\cdot F}{\int e}
=\frac{B^2}{2\beta(\omega^2+\alpha/2)} .
$$
This spatial stress trace is 21.05% of the rest energy at winding one and 27.86% at winding three. Its contribution would contaminate a naive integrated energy-plus-pressure source estimate. It does not measure a physical discrepancy between gravitational and inertial mass.

For an axial boost or an initial transverse launch at speed $v$, contract the envelope along coordinate $s$ by $\Gamma=(1-v^2)^{-1/2}$, set the initial phase to $-\Gamma\omega v s$, and use $u_t=(-v\partial_s\log f+i\Gamma\omega)u$ with contracted $f$. Axial motion respects the fixed field symmetry. Transverse launch only specifies initial data. Integrating the current gives $\dot P_y^{\rm total}/Q=-Bv$ for launch along X, with $Q=\int q$. At $v=0.4$ reversing winding from +1 to −1 reverses the rate from −0.20944 to +0.20944. Axial launch gives zero integrated force while retaining the local imbalance.

## Adding dynamics to the connection

One possible completion adds a Maxwell action with coupling $g^2=0.1$ for the effective connection, taking unit charge separately in each experiment. Even the zero-winding control has this new coupling in the dynamical run. A theory of many harmonics coupled to one common gauge field would need their relative charges specified.

Write $f^2=e^{-t_*}$ with $t_*$ the contracted quadratic form. Choose
$$
E=g^2\Gamma\omega\,\mathbf x\int_0^1 s^2 e^{-s^2 t_*}ds .
$$
Taking the divergence integrates $d(s^3e^{-s^2t_*})/ds$, giving $\nabla\cdot E=g^2q$. Thus a charged clock requires modified initial fields. Advance the time derivatives by $\dot E=\nabla\times\mathbf B-g^2j$ and $\dot{\mathbf B}=-\nabla\times E$. The field energy, momentum and stress are
$$
e_F=(E^2+\mathbf B^2)/(2g^2),\qquad P_F=E\times\mathbf B/g^2,\qquad
T_F=e_F I-(EE^T+\mathbf B\mathbf B^T)/g^2 .
$$
Their divergences cancel the matter exchange terms. Adding a constant magnetic stress alone gives zero divergence and leaves the problem intact.

## Numerical checks and limits

Run `python3 run.py` to regenerate `results.json`. For each launch, 128 fixed samples drawn from normalized intensity with seed 4095 probe local residuals. Centered spatial differences at spacings 1/8 through 1/128 evaluate flux divergences. Time derivatives use the initial equations of motion. The finest RMS momentum residual at winding one drops from 0.05859 for the external connection to 0.00000119 for the combined system at rest. For transverse launch at 0.4 it drops from 0.14371 to 0.00000284. The matter force itself remains substantial in the dynamical run, with respective RMS values 0.04820 and 0.13997. These RMS values describe sampled local densities in model units. Integrated force uses the analytic symmetry calculation above.

Across six tests the last spacing halving reduces the combined momentum residual by factors 3.99975 to 3.99997. The finest Gauss residual is below 0.000016. Simpson integration of Gaussian stress moments checks the rest trace per integrated intensity to within $10^{-12}$. Repeated runs gave identical JSON.

This checks an initial-time conservation law. The modified electric field changes the clock dynamics. A persistent charged equilibrium, the dynamics of the original graph connection and gravity itself remain unproved. A uniform field extending to infinity has infinite energy. Computing isolated total mass would require finite field data and accounting for any apparatus sustaining the field. A higher-dimensional geometric theory could also transfer momentum into other degrees of freedom. The four-dimensional matter-only test does not exclude that possibility.
