# A four-tick counterexample for three candidate energies

The free Floquet energy is exactly conserved by the linear stroboscopic map. The nonlinear rule couples angular waves to an ordinary field. Does adding the potential energy of that interaction extend the free invariant? The following finite calculation rejects three specific formulas, including a time-centered one with much smaller drift. It makes no claim about other possible invariants.

## A closed subsystem

The [full slab rule](../../round133/packet/methods.md) is preserved by restricting the X field to period five and making the visible y and W fields constant. Use only the ordinary real mean m and a real amplitude z in counter harmonic 1. This is a closed subsystem since the angular force preserves harmonic and reality in this sector. The two spatial density choices have identical action here, since four steps equal a reversed single step and five steps return to the same cell.

Write $k=0.20890894205034952/n^2$, $h=0.2/n$ and $r_i=2-2\cos(2\pi i/5)$. The spatial operator on the angular sector is

$$
(L_1z)_i=k[(2+r_i)z_i-z_{i-1}-z_{i+1}].
$$

For the mean $L_0$ use $r_i=0$. Define $C=12(1+0.20890894205034952)$, $s=(I-L_0/C)m$, $b(s)=s/\sqrt{1+s^2}$ and

$$
M_i=\frac{k}{2}\left[r_i z_i^2+
\sum_{j=i\pm1}((s_i-s_j)^2+(z_i-z_j)^2/2)\right],
\quad
U(m,z)=\sum_i[-\gamma b(s_i)M_i+s_i^6/(6n^4)] .
$$

Use inner product $\sum_i(m_i m'_i+z_i z'_i/2)$ inherited from the real counter average. With that convention the nonlinear force is $-\nabla U$. The update on the pair $x=(m,z)$ is

$$
x_{t+1}=2x_t-x_{t-1}+0.04[f_t x_t-L x_t-\nabla U(x_t)] .
$$

Here $f_0=0.2\ln(84.79318771573914)-0.8$, $f_1=-f_0/(1+0.04f_0)$ and the sequence repeats $f_0,f_1,f_1,f_0$. This imposes exact neutral tuning in the mathematical model. It removes roundoff in the usual second logarithmic constant. Its neutral periodic solution is $e=(a,2-a,2-a,a)$ with $a=2/(2+0.04f_0)$.

Start at $t=0$ with $m_0=m_{-1}=0$, $z_{i,0}=0.22+0.03i$, $z_{i,-1}=z_{i,0}-0.09h(-1)^i$, for $i=0,\ldots,4$. Advance four ticks. Energies below use site sums with no spatial volume multiplier. Multiplying by a fixed positive volume cannot change whether the difference vanishes.

## Computing the exact linear energy

For a spatial eigenvalue $\lambda$ let $a_0,b_0,c_0,d_0$ be the entries in row order of the free transfer over four ticks. Its trace is $2\cos\theta$. For a pair of real modal values $x,p=x_{t-1}$, the positive energy of [both temporal signs](../../round165/quadrature/identity.md) is

$$
Q(x,p)=\frac{\theta}{8h^2\sin\theta}
[c_0x^2+(d_0-a_0)xp-b_0p^2].
$$

To derive this formula substitute the previous-slice ratio $\zeta=(e^{-i\theta}-a_0)/b_0$ into the two-branch action energy. The transfer has determinant one, giving $|\zeta|^2=-c_0/b_0$ and $\mathrm{Im}\,\zeta=-\sin\theta/b_0$. The displayed expression has a regular zero-frequency limit. The zero mode contributes $-b_0(x-p)^2/(8h^2)$, including the energy of a uniform drifting mean.

No eigenvectors are required for the five-cell calculation. The entries of the transfer are polynomials in L. Set $Y=(2I-\mathrm{tr}\,T(L))/4$ with trace over temporal indices alone. The scalar multiplier is

$$
\frac{\theta}{\sin\theta}=\frac{\arcsin\sqrt Y}{\sqrt{Y(1-Y)}}=
\sum_{j\geq0}\frac{4^j(j!)^2}{(2j+1)!}Y^j.
$$

The constant term of Y is exactly zero by tuning. Both spatial matrices have operator norm bounded by $8k$ from their row sums. Substitution into the absolute-value polynomial coefficients gives $\|Y\|<0.31$ in every tested case. Since successive series coefficients decrease, truncation after degree 230 contributes at most $0.31^{231}/0.69$ times a bound on the remaining quadratic prefactor. The program verifies a prefactor below $10^{12}$ for each sector and time. For the difference of two totals the combined bound is less than $1.86\times10^{-105}$.

## Results and certification

Write $E_F$ for the sum of Q over the two sectors with the counter weights above. On a strobe define $u=(x_t+x_{t-1})/(2a)$ and $\bar U(u)=\frac14\sum_{j=0}^3 U(e_j u)$. Over four ticks at $n=4,\gamma=0.032$ the changes are

- $E_F$ increases by $5.20044305858\times10^{-8}$.
- $E_F+n^2U(x_t)$ decreases by $1.22012622992\times10^{-8}$.
- $E_F+n^2\bar U(u)$ increases by $8.45822816886\times10^{-11}$.

For a separate averaged Hamiltonian use $p_c=a(x_t-x_{t-1})/h$, kinetic term $\overline{1/(e_j e_{j-1})}\|p_c\|^2/2$ and spatial term $n^2\overline{e_j^2}\langle u,Lu\rangle/2$ together with $n^2\bar U(u)$. Its change is $5.78737960580\times10^{-7}$. Even without coupling it changes by $5.78652544056\times10^{-7}$, so most of that residual already occurs without transfer to the ordinary field.

At zero coupling the first three candidates coincide on these initial conditions. Their four-tick changes are enclosed within $9\times10^{-76}$ of zero. The interacting changes above all exclude zero. The last retained digit shown is rounded. Full interval endpoints are in certified.json (`certified.json`).

[exact.py](exact.py) evaluates the formulas at 60 and 100 decimal digits and resolutions 1 through 32. [certify.py](certify.py) separately applies 80-digit interval arithmetic to the same operations at $n=4$. Products, sums and reciprocals use outward decimal rounding. Correctly rounded square roots and natural logarithms are expanded by one representable step on each side. The tail bound above is included. This is a numerical interval certificate subject to the implementation and the standard decimal arithmetic assumptions.

Run python3 exact.py and python3 certify.py in this folder. See the [initial protocol](exact-protocol.md). Interval certification was added after the two-precision run. A four-tick interval shortens as n increases, so its shrinking residual alone does not establish finite-time convergence.
