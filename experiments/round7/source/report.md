# Can positive energy hold the proposed clock well open?

**Answer.** The required local source is positive everywhere. The freely propagating source from the preceding integrated model cannot sustain it on the continuum line. A different sector consisting of trapped local oscillators can sustain it and has a stable rate profile at fixed actions. The construction does not explain the origin of the required trapped energy.

## Static inversion

Write $c=0.35$, $m=0.45$, $u=\tfrac14\operatorname{sech}^2(x/6)$, $N=1-u$, $g=-\log N$. The rate equation is

$$
g_{tt}=c^2g_{xx}-m^2g+NE.
$$

The static weighted source must be $ρ=m^2g-c^2g''$, so the bare energy density must be $E_*=ρ/N$. This is a unique pointwise inversion for the specified profile. Indeed $|u'|\le u/3$, $u''\le u/9$, and

$$
g''=u''/N+(u')^2/N^2\le u/(9N^2).
$$

As $g\ge u$ and $N\ge0.75$, $ρ\ge (0.2025-0.1225/(9\times0.75^2))u>0$. Both densities decay exponentially. The central bare density is approximately 0.080699.

## Obstruction for the free massless field

For the original continuum source, $E=(p^2+s_x^2)/2$, $s_t=Np$, $p_t=(Ns_x)_x$. Assume smooth global evolution and static positive N as above. Let $dy/dx=1/N$ and $f_\pm=N(p\pm s_x)$. Then $\partial_t f_\pm=\pm\partial_y f_\pm$. Hence stationarity requires

$$
F(y+t)+G(y-t)=4Nρ,
$$

where F and G are the squared initial characteristic profiles. Differentiation in time shows $F'(y+t)=G'(y-t)$ for every y,t. Even with only nonnegative times this forces both derivatives to be constant. Nonnegative affine functions on the whole line are constant, and finite total energy makes both constants zero. This contradicts the required profile. On a periodic continuum the same argument allows only constant $Nρ$. The proof concerns this matter law and a static metric. It does not exclude a time-averaged well or lattice-specific standing modes.

## Positive control and stability

Replace the free field by a local harmonic mode at each point, with action I and angle θ. Its Hamiltonian density is $NI$, giving $I_t=0$, $θ_t=N$ and force $+NI$ on g. Choosing $I=E_*$ holds the required profile exactly, with clocks still running. At fixed actions the reduced energy is

$$
H_I=\int [(g_t^2+c^2g_x^2+m^2 g^2)/2+I e^{-g}]\,dx .
$$

At the equilibrium $g_*$ the first variation vanishes. For $w=g-g_*$ the exact conserved excess is

$$
\int [(w_t^2+c^2w_x^2+m^2w^2)/2+I e^{-g_*}(e^{-w}-1+w)]\,dx.
$$

The last term is nonnegative. Thus the equilibrium is unique at fixed actions and stable in the energy norm for regular solutions, with the same proof for the lattice. This does not protect the oscillator phases against dephasing. A nonzero conserved excess excludes convergence of the entire finite lattice to equilibrium. No damping or self-assembly is assumed.

## Reproduction and interventions

Run `python3 run.py` with a C++17 compiler. The period is 128. To avoid a derivative seam the target g includes the two nearest translated images. Compute $E_*$ by inverting the centered lattice difference operator for each mesh. Directly truncating the unperiodized g would introduce an artificial cusp at the edge. The free field uses the endpoint-averaged gradient Hamiltonian from round 6. Time step is h/6 with symmetric split potential and matter kinetic kicks around the rate drift. For trapped matter the action is invariant, and its angle integrates N by trapezoids. Errors and energies are sampled every time unit. Initial rate momentum is zero.

|Mode at h=0.05|N at center, t=0|6|12|18|24|Integrated central time|
|---|---:|---:|---:|---:|---:|---:|
|0 Free, $p=\sqrt{2E_*}$, s=0|0.75000|0.80061|1.03608|0.96425|1.01877|22.03494|
|1 Trapped, exact initialization|0.75000|0.75000|0.75000|0.75000|0.75000|18.00000|
|2 Trapped, add $0.01e^{-(x/2)^2}$ to g|0.74254|0.75677|0.74457|0.75452|0.74611|17.99782|
|3 Same trapped actions, start from g=0|1.00000|0.56108|0.98788|0.57400|0.95965|18.21118|

The free field has zero initial acceleration of g by construction. Nevertheless its central rate at t=24 changes from 1.018761 to 1.018770 to 1.018772 as h decreases from 0.2 to 0.1 to 0.05, while sampled relative energy drift falls from about $10^{-6}$ to below $10^{-7}$. The trapped control stays within $10^{-10}$ of the prescribed g on all three grids. A positive density at a single instant is therefore insufficient evidence for a dynamically sustained well. The added trapping law and its spatial action profile are explicit inputs.
