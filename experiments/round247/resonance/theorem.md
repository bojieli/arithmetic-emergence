# Why a better long-wavelength energy estimate still cannot give a smooth exact energy at all wavelengths

## Claim and its scope

Fix an integer resolution $n$. Use the unforced R129 deviation law with period-four coefficients, either nonzero interaction strength sign, and either the full or the one/four interaction. On increasingly large periodic boxes, there is **no family of exact four-tick invariants** with all the following properties.

* The origin is a stationary point of each invariant. There is a Taylor expansion through degree three there, including a remainder of order $o(\|u\|^3)$ for each finite box.
* Per site, the quadratic part gives uniformly positive energy to the two travelling neutral waves specified below, including modes approaching their frequencies as the box grows.
* After spatial averaging, the cubic coefficient on the three participating unit-amplitude waves stays bounded as box size grows.

A smooth translation-invariant fixed-range density, or one with uniformly absolutely summable third derivatives per site, satisfies the third condition. The exact free Floquet energy satisfies the quadratic requirement. The argument allows different positive weights and any higher-order terms. It applies in the full three-dimensional model for every integer $n\ge1$ and in the y-invariant slab for $n\ge2$. It also applies if the energy has a four-phase dependence, since at a fixed phase this implies a four-step invariant.

This leaves open a special invariant on a single finite torus, singular coefficients, loss of positivity at short wavelengths, invariants involving extra dynamical drive variables, and effective conservation when only the long-wavelength sector is resolved. No assumption of instability or irreversible energy growth is needed.

## Exact subspace and three-wave coupling

Set all internal-counter values equal, and use $u_{x,y,w}=m_{x+y+w}$ or $u_{x,y,w}=m_{x+w}$. Periodic coordinates have a common length $N$ divisible by five. Each operation of the original law preserves these conditions, including the counter shifts. The reduced ring is exact in either case. Let $d=3$ or $2$ be the number of active axes, $h=.2/n$, $K_0=.20890894205034952$, $K=K_0/n^2$, $H=1+K_0-K$. The symbols on a ring mode of phase $q$ are

$$
L_j(q)=2d(1-\cos jq),\quad
L=K L_1+H L_5,\quad T=1-L/[12(1+K_0)],\quad
D=L\text{ or }K(.8 L_1+.2 L_4).
$$

The equation uses $f=(f_0,f_1,f_1,f_0)$ repeated, with $f_0=.2\log(84.79318771573914)-.8$. Both $f_1=-f_0/(1+.04 f_0)$ and the printed $.2\log(35.209983648649875)-.8$ are covered by the proof. For $s=Tm$ and the positive directed edge weights of D, define $M_i=\frac12\sum_j D^{edge}_{ij}(s_i-s_j)^2$. Use the per-site potential and its gradient in the site-average inner product,

$$
U=\left\langle -\gamma\frac{s}{\sqrt{1+s^2}}M+\frac{s^6}{6n^4}\right\rangle,\qquad
m_{j+1}+m_{j-1}=[2+.04(f_j-L)]m_j-.04\nabla U(m_j).
$$

For two modes $p,r$, the ordered coefficient of $M$ in variables s is $(D(p)+D(r)-D(p+r))/2$. This follows by expanding $(1-e^{ipj})(1-e^{irj})$ in the directed-edge sum. Set $\ell=-2q$. For $m=A e^{iqx}+B e^{i\ell x}+\text{complex conjugates}$, the coefficient of $A^2 B$ in $U_3$ is the sum of three ordered terms,

$$
V=-\gamma T(q)^2 T(\ell) [D(q)+D(\ell)/2].
$$

No term of degree four or higher in the potential enters the test.

## Free modes and first nonlinear term

Write $R_j(k)=2+.04[f_j-L(k)]$, and let $P(k)$ be the product of the four matrices with rows $(R_j,-1),(1,0)$, earliest factor on the right. Denote its entries by $a,b,c,e$. For $\cos\theta=(a+e)/2$, $0<\theta<\pi$, $b<0$, choose the travelling solution

$$
X_{-1}=(e^{-i\theta}-a)/b,\quad X_0=1,\quad X_{j+1}=R_jX_j-X_{j-1}.
$$

Both waves use the same sign of temporal frequency. For variables $(x,p)$ equal to current and preceding field, the symplectic form is $-dx\wedge dp/h$, summed with the site-average weights. The free quadratic generator per Fourier coefficient is

$$
Q(k)=\frac{\theta}{8h^2\sin\theta}
[c|x|^2+(e-a)\operatorname{Re}(\bar x p)-b|p|^2].
$$

Its Hamiltonian flow multiplies the chosen wave by $e^{-i\Omega t}$ where $\Omega=\theta/(4h)$. Indeed the generator matrix is $[P-\cos\theta\,I]\theta/(4h\sin\theta)$. The same calculation gives a nonnegative quadratic for every elliptic mode with negative b.

The nonlinear part at one tick changes p by $+.04\nabla U(x)$ just before the linear step. Its Hamiltonian kick generator is $hn^2U$, since $h^2 n^2=.04$. Transport the four kicks back to the initial coordinates by the intervening linear symplectic maps. Their cubic generators add to this order, because commutators of two cubic generators have degree four. In the resulting map, the kick precedes the free period map. Its cubic generator has coefficient

$$
G_{AAB}=hn^2 V S,\qquad S=\sum_{j=0}^3 X_j(q)^2 X_j(\ell).
$$

The four-step defect of Q at degree three is minus the derivative of this generator along the Hamiltonian flow of Q. Its coefficient is therefore

$$
C=i[2\Omega(q)+\Omega(\ell)]hn^2 V S .
$$

An independent real-space recurrence differentiation is implemented in direct.py. It propagates both first-degree and second-degree displacements and contracts their cross term with the free quadratic. The formal phase variable only needs 17 samples because no degree greater than four in its Fourier index occurs in the second-degree displacements.

For a general invariant, first average its restriction over translations of the ring. Translation invariance of the reduced dynamics preserves invariance under this average. Quadratic invariance under P forces a diagonal form in travelling amplitudes on each of the relevant mode pairs. Spatial averaging excludes different momenta, and the opposite temporal branches at the same momentum have distinct multipliers. The quadratic form is thus a weighted sum of the positive branch quadratic energies, with separate weights allowed for opposite directions. Replacing the two frequencies in C by the corresponding positively weighted frequencies keeps their sum bounded away from zero. This conclusion uses that the chosen waves both have the same positive symplectic sign.

## Obstruction

Let $J$ be the cubic coefficient of a putative invariant on $A^2B$. Since its linear part vanishes, the cubic equation for invariance is

$$
(e^{-i[2\theta(q)+\theta(\ell)]}-1)J=-C.
$$

The certificate below proves there is a real $q_*$ with $2\theta(q_*)+\theta(-2q_*)=2\pi$ and $VS\ne0$. The finite ring need never hit this frequency exactly. Choose $q_N=2\pi\operatorname{round}(N q_*/(2\pi))/N$. The factor multiplying J tends to zero while the magnitude of the right hand side stays bounded below. If an exact hit occurs, the equation already fails on that ring. Otherwise $|J|$ diverges, contradicting a bounded cubic coefficient per site. Smooth dispersion at the resonant pair gives at least linear growth in N of this lower bound for sufficiently large N.

## Reproducible interval certificate

Use $x=\cos q$, $\cos\ell=2x^2-1$, and Chebyshev recurrences to avoid numerical trigonometric evaluations in the proof. For both cosines of the temporal phases in $(-1,0)$, the sign change of

$$
\cos\theta(\ell)-2\cos^2\theta(q)+1
$$

gives the required sum of $2\pi$ by continuity. Compute the positive sine by square root and enclose both components of S over the entire sign-changing bracket. Check $b<0$, both filters positive and the full and one/four coupling factors positive. For the latter stencil its common positive factor K is divided out before bounding the remaining expression.

The executable certificate.py uses base-ten interval arithmetic in interval.py with 80-digit directed rounding. Correctly rounded logarithms and square roots are widened one representable step outward. A floating estimate locates a candidate bracket only. All assertions use interval operations or exact decimal endpoints. Each integer up to 256 is checked separately. A final enclosure includes every K between zero and $K_0/256^2$. For finite n the factored-out K stays strictly positive. The result file certified.json stores global bounds, representative intervals and tail cases. Here a negative n labels the tail starting at its absolute value.

As an independent null, set both drive coefficients to zero and recompute the resonant q. At the indicated low single-tick branches $X_j=e^{-ij\theta/4}$. The four summands in S become $1,-i,-1,i$ and cancel. The temporal modulation permits the cubic exchange at the four-step resonance.
