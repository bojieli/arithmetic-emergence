# A dynamical feedback test on the same generator graph

**Result.** A local Hamiltonian can make matter energy drive clock rates and let those rates feed back on propagating matter. A similar probe delay occurs even if the reciprocal term is removed. Energy accounting and the final matter state distinguish the two mechanisms. This experiment adds a scalar field and a coupling law to the group.

## Exact dynamics

Take the finite integer Heisenberg quotient modulo n. The two forward neighbors of a normal-form label $(x,y,z)$ are $(x+1,y,z)$ and $(x,y+1,z+x)$, supplemented by the inverse moves. At every vertex i use canonical pairs $(q_i,p_i)$ for matter and $(g_i,v_i)$ for a rate field. Set $N_i=\exp(-g_i)$ and

$$
E_i=(q_i^2+p_i^2)/2+(γ/4)\sum_{j\sim i}(q_i-q_j)^2,
$$
$$
H=\sum_i [(v_i^2+μ^2g_i^2)/2+N_i E_i]+(k/2)\sum_{\{i,j\}}(g_i-g_j)^2.
$$

The last sum counts each undirected edge once. In dimensionless units $(γ,μ,k)=(0.15,0.36,0.09)$. Hamilton's equations give

$$
\dot g_i=v_i,\quad
\dot v_i=-μ^2g_i+k\sum_{j\sim i}(g_j-g_i)+N_i E_i,
$$
$$
\dot q_i=N_i p_i,\quad
\dot p_i=-N_i q_i+(γ/2)\sum_{j\sim i}(N_i+N_j)(q_j-q_i).
$$

Total H is exactly conserved by the continuous equations. All fields start at zero except $p_e=\sqrt{2A}$ at the identity. Thus $\ddot g_e(0)=A$ and the other sites initially have zero acceleration. No spatial delay profile is prescribed.

## Readout and controls

An independent, negligible-energy harmonic clock of angular frequency 0.2 at the source evolves with rate N. Its final phase divided by 0.2 agrees with the integrated rate within $10^{-10}$. Test rays traverse four successive X edges from x=−2 to +2 with z=0 and y either 0 or 3. Within each edge the imposed speed is the time-dependent average of its two endpoint rates. A late launch starts at t=2. All entries below are durations. These are constrained paths, not inferred fastest geodesics.

|A at n=9|Near|Offset|Late near|Source clock over 10|
|---:|---:|---:|---:|---:|
|0|4|4|4|10|
|0.25|4.51104|4.00001|5.08474|7.28533|
|0.50|5.06872|4.00002|5.81256|5.65952|
|1|6.20808|4.00004|6.57263|3.94315|
|2|7.50490|4.00007|6.99539|3.04721|

For A=1 the peak field energy is 0.732483 and peak matter energy loss 0.732479. Removing N from the matter equations alone while retaining the field forcing (mode 2) yields near duration 6.25407, but field energy is created with no compensating matter loss. The sum of unweighted matter and field energies rises by 0.77509. The final source momentum equals the uncoupled value 0.59441 instead of 1.13828. With no coupling (mode 1) both paths take 4. A prescribed uniform rate 0.8 (mode 3) makes both take 5. These controls reuse the same initial momentum. Initial weighted energy is 0.8 in the uniform control.

A probe ignoring N always takes 4. A probe using the squared edge rate takes 9.25574 near A=1, and does not finish before t=10 for A=2 (null in JSON). The model must specify a common probe law to obtain universal response.

## Validation and limits

Run `python3 run.py` with Python 3 and a C++17 compiler named by CXX or clang++ by default. The script builds in a temporary directory. Mode 0 uses symmetric splitting into exact half drift of g, half local oscillator rotation with its associated v kick, full gradient and potential kick, then the reverse half steps. Probes use midpoint rates. At A=1, sampling energy every 1/8 time unit to t=10 gives maximum relative deviations of about 0.000159, 0.000040, 0.000010 and 0.0000025 at 16, 32, 64 and 128 steps per unit. Near travel changes by less than 0.00002 from 64 to 128. Increasing n from 9 to 13 changes the 64-step near duration by less than 0.00001. These finite checks do not establish the infinite-volume or late-time limit.

The graph, global evolution parameter, local energy decomposition, lapse coupling and ray law were chosen. The rate field changes measured signal times without changing adjacency. No tensor gravity, exact light cone for the oscillator equations, free-fall universality, or self-generation of the underlying laws has been established.
