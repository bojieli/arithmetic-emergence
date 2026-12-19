# Does a common clock rate emerge with millions of sources?

With 16,384,000 active sites, a model that scales all squared clock gaps by one common factor misses the hidden-mode waveform by 7.34% over 24 ticks. A model using the average onsite restoring coefficient misses it by 0.082%. Increasing the population reduces the variation between placements. The difference between these predictions persists. Even when initial energy and the distribution of local initial energies match exactly, arranging the same number of excitations into blocks changes the hidden probe phase shift by 24%.

## What was simulated

The three base coordinates x, y and w have common period L and the hidden residue z has period five. The X and W edges advance their corresponding base coordinate. Y advances y while adding x to z. Include each edge's inverse. On all $5L^3$ sites evolve the real field U and three complex tangent fields v using
$$
U_{t+1}=2U_t-U_{t-1}+0.04(\Delta_G U_t-U_t+0.1U_t\log U_t^2),
$$
$$
v_{t+1}=2v_t-v_{t-1}+0.04(\Delta_G v_t-s_tv_t),
\quad s_t=0.8-0.1\log U_t^2 .
$$
The complex fields represent pairs of real quadratures. Interactions and scattering between spatial modes of each probe are retained. The tangent probes have infinitesimal amplitude and do not change the background. The derivative at U zero is undefined. All saved measurements were finite. Resolving a finite probe at the smallest amplitudes would need a separate test.

The main launch sets both starting slices to 0.5 and raises 10% of the sites to 2. We also kept the count at 500 while enlarging the volume, swept densities from 0.1% to 90% on side 240, and ran homogeneous controls. The largest single run used side 380, with 274,360,000 sites and 27,436,000 active. This changes the volume while retaining the local rule, spacing and time step.

## What counts as a common rate

Use negative graph-Laplacian eigenvectors S of eigenvalue K. The probes are the constant mode, a hidden-sensitive mode $V(x)\sin(2\pi z/5)$ with $K=1.0335520108566$, and $(-1)^x$ with K four. The five-periodic V comes from power iteration on the X adjacency plus $2\cos(2\pi x/5)$ from Y. Normalize S to unit spatial mean square. Hidden phase readout requires internal resolution.

Let r be the onsite coefficient of the freely evolving uniform 0.5 reference. Set $v_0=S$ and $v_{-1}=S\exp[-2i\arcsin(0.1\sqrt{r_0+K})]$. Observe the projected complex waveform $q=\langle Sv\rangle$ using spatial averages. The reported phase shifts compare the unwrapped phase of q to the corresponding reference launch. Relative waveform errors use the Euclidean norm over the observation window.

Two predictions use the same measured history $\bar s=\langle s\rangle$. In the recurrence $q_{t+1}=2q_t-q_{t-1}-0.04c_t q_t$, fixed clock gaps with a common rate change give $c_t=\bar s_t(r_t+K)/r_t$. The additive model gives $c_t=\bar s_t+K$. The two coincide for the uniform probe. The exact projection has the additive coefficient and the extra term $-0.04\langle S(s_t-\bar s_t)v_t\rangle$. This explains why correlations can spoil averaging. Both predictions condition on the background trajectory.

## Larger populations and longer histories

At side 320, across four placements, the hidden probe's phase shift after 24 ticks averaged −0.155491 radians with sample standard deviation 0.000008. The common rate forecast was −0.289403 and the additive forecast −0.153595. By tick 96 their waveform errors were 20.00% and 0.368%, respectively. Side 380 gave 20.00% and 0.368% at the same cutoff in one placement. At both sizes a 96-tick neighborhood cannot wrap around the base axes, since $2\cdot96<L$. The hidden cycle remains finite. Keeping only 500 active sites on side 320 reduces the 24-tick phase shift below $10^{-6}$ radians through dilution.

For side 160 we followed three placements to tick 512. The minimum fraction of tangent power in the original mode, $|q|^2/\langle|v|^2\rangle$, averaged 0.00855 for the uniform launch, 0.725 for the hidden probe and 0.832 for the alternating probe. Loss of coherence makes a single projected phase increasingly hard to interpret as a clock. These longer tests include base-axis recurrences.

## Matching initial energy

Clustering excited sites changes initial gradient energy in the main preparation. We therefore ran a second experiment with the old slice z uniform at 0.5 and current slice x raised from 0.5 to 0.65 on exactly 10% of sites. Here z denotes the old field. With adjacency A, the round 39 two-slice energy diagnostic is
$$
E=\tfrac12\sum_i[25(x_i-z_i)^2+x_i((7I-A)z)_i+V(x_i)+V(z_i)],\quad
V(x)=0.05x^2(1-\log x^2).
$$
Regularity gives $(7I-A)z=z$, so every summand depends solely on whether that site is excited. The histogram and sum coincide for every placement. This matches the diagnostic initially. The explicit time step does not conserve it exactly.

At side 240 we chose independent sites without replacement, complete five-residue fibers, or full $2\times2\times2$ base blocks including all five residues. In three realizations per preparation the hidden phase shifts at tick 24 averaged −0.0219012, −0.0218359 and −0.0166026 radians respectively. Sample standard deviations were 0.0000063, 0.0000199 and 0.0000401. The magnitude dropped 24.2% between individual sites and blocks. A side-320 replication gave −0.0219022 and −0.0165977. At tick 96 the side-240 shifts were −0.09705 and −0.08253. Equal initial energy and excitation count do not determine this collective response.

The main series uses the same pseudorandom modulo-index sampler as the smaller CPU test. Its modulo mapping has a small sampling bias. Additional site, fiber, block and matched-energy runs use rejection sampling before the index reduction. At side 240, 10% occupancy, the site-only hidden phase at tick 24 was −0.15550 under either sampler to five decimal places.

## Scope and reproduction

These data constrain one common scaling of preassigned clock gaps. If K is spatial momentum, an equal rescaling of lengths and time can give the same dispersion as a changing local mass term. No gravitational field equation, universal clock or thermodynamic limit follows. Spatial clustering can influence wave propagation through ordinary local interactions.

The files contain 76 GPU executions, including three extended trajectories whose first 96 steps exactly repeat shorter runs. The analysis checks agreement and counts those prefixes only once. CUDA uses double precision and a fixed reduction order. A separate C++ implementation checked sides 10 and 40 for four seeds each through 96 ticks. Maximum complex projection difference was $5.67\times10^{-12}$ or less. The maximum coherence difference was below $1.07\times10^{-11}$.

Run `python3 run.py` to analyze the saved traces, compile `cpu.cpp` temporarily and regenerate `results.json`. Repeated local analyses gave identical JSON. To repeat the GPU work on the assigned host, run `sh launch.sh`, `sh follow.sh`, `sh groups.sh`, and `sh kick.sh` in that order, followed by `python3 run.py`. Each script uses SSH alias cloudml, restricts CUDA to index 2, compiles `run.cu` in a unique temporary directory with CUDA 13.1 for sm_90, and writes its trace locally. The launch scripts replace the corresponding saved traces. The simulator checks free memory before each size. The largest case needs about 33 GB free.
