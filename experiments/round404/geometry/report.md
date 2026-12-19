# The complete smooth cell admits a nonlinear scalar gravity description

## What is assumed

Use continuous time and the periodic R372 Hamiltonian with the fifth-step gradient scaled by 1/h², fixed seven primitive coefficients, positive kinetic energy and no added screening mass. Take spatial periods divisible by five. Work at fixed physical lengths and times with smooth envelopes in each residue class. We do not assume that a random microscopic initial state becomes smooth or that the grid selects its own dimension.

Write X=1+Q. Each residue is (x mod 5,y mod 5,w mod 5,z). At fixed macroscopic coordinates collect the interpolated fields in a 625-vector. Brackets denote a uniform cell average. M₀ is the three-axis twisted cell Laplacian divided by eight. Its north step changes z by the column x. The identity F=(X²−1)/2 and the annihilation of constants give the potential V(X)=〈X² M₀ X²〉/8, with elementwise squares. Its gradient in the averaged inner product is X M₀(X²)/2. The twisted cell affects the potential, while homogeneity is independent of the twist.

## Limiting equations

Reverse primitive link orientations as needed to make every displacement equal to one modulo five. The signed lengths are 1,−4,6,−9,11,−14,16. The integer weights have sum 78125 and moments one through six vanish. Thus M_h on smooth envelopes gives M₀+O(h⁷), including the twisted links. The fifth-step gradient is −Δ+O(h⁴) on every component. The result uses the actual spatial locations of samples before interpolation.

With η=diag(−1,1,1,1), □=−∂²_t+Δ, the limiting equations and action density are

    □X = grad V(X)
    L = −〈∂X·∂X〉/2 − V(X).

For smooth continuum solutions with uniformly bounded derivatives through order seven on a fixed periodic box and finite time interval, consistency gives a conditional stability argument. Use the error energy norm squared ||ė||²+〈e,G_h e〉+||e||² in physical volume weights. The primitive operator has bounded row and column sums in absolute value uniformly in h. On bounded field amplitudes, X M_h(X²)/2 is uniformly Lipschitz in this weighted ℓ² norm. The skew cancellation of the G_h terms gives d||error||/dt ≤ C||error||+C h⁴. With exact sampling initially the integrated bound is O(h⁴). In three dimensions the ℓ² to maximum-norm loss is O(h^−3/2), leaving O(h^2.5), which closes the bounded-amplitude bootstrap for small h. This is for continuous time. It provides no uniform-in-time estimate or bound near a singularity.

A symmetric stress tensor for the limiting X fields is 〈∂_μ X ∂_ν X〉+η_μν L. Its divergence vanishes by the field equations. This explains the continuum current balance in R403 without making it exact on the original lattice.

## Exact change of variables in the limit

Where ρ=√〈X²〉 is positive set n=X/ρ and K=〈∂n·∂n〉. Since 〈n²〉=1, the radial and tangential kinetic terms have no cross term.

    L = −(∂ρ)²/2 − ρ² K/2 − ρ⁴ V(n).

For g=ρ²η, the angular terms are exactly √(−g)[−〈g^μν ∂_μ n ∂_ν n〉/2 − V(n)]. This is a constrained matter field moving in one conformal metric. The radial equation and the trace of that matter stress give

    □ρ = ρK+4ρ³V(n)
    T = −K/ρ²−4V(n)
    R(g) = −6ρ^−3 □ρ = 6T.

The coefficient is in the chosen units and stress normalization. The curvature convention fixes its sign. The trace excludes the radial variable, which plays the role of the gravitational field. The angular equation is Proj_n □_g n=Proj_n grad V(n). Projection removes the component parallel to n. The radial variable is an RMS, generally distinct from 1 plus the cell mean of Q. The two coincide to first order about X=1.

This is the conformally flat Einstein–Fokker formulation of Nordström-type scalar gravity. See [Deruelle](https://arxiv.org/abs/1104.4608) and the close precedent of [Girelli, Liberati and Sindoni](https://arxiv.org/abs/0806.4239) for an emergent metric and constrained fields. Our calculation specializes the mechanism to a nonzero quartic cell potential. We make no priority claim. The interpretation leaves the flat causal structure intact and does not produce Einstein gravity. Clocks realized by arbitrary interacting packets still require preparation and stability tests.

## How dimension enters

For D spacetime dimensions a single conformal metric Ω²η absorbing the entire angular action with no explicit radial couplings must have Ω^(D−2)=ρ² and Ω^D=ρ⁴. Their ratio implies Ω=ρ and hence D=4 for varying positive ρ and nonzero potential. This depends on the canonical kinetic term and the quartic interaction. A homogeneous degree b would require b=2D/(D−2), for example b=6 at D=3. Thus this test selects a compatible metric interpretation under extra requirements. It does not select the graph, explain the exponent independently, or require multiplication. Nor are the alternative volume weights simulations of other dimensional worlds.

## Checks and limits

Run check.py and live.py with Python and NumPy. results.txt contains 42 rows with amplitude, nearest-step flag, spacing, relative RMS curvature error, angular force errors for D=3,4,5 divided by the D=4 reference norm, and full force residual divided by Laplacian norm. check.py uses 32 random local smooth profiles per amplitude, sharing the normalized random draws, with six unspecialized Fourier directions and independently varying cell components. These virtual co-located evaluations check the stencil only. At h=1/64, the seven-term curvature errors were below 1.2×10⁻⁹ and angular errors below 5.6×10⁻¹⁰. Nearest-step errors decrease more slowly.

live.py evolves a realizable lattice history. For each combination of h in 1,.5,.25,.125,.0625 and dt in .025,.0125 run python3 live.py h dt. The envelopes depend on u=x+2y−w. Advancing one site along a physical axis changes u, the residue and, when appropriate, the counter. The 625 fields are staggered in u. Each has 100/(5h) actual samples. Velocity Verlet uses no metric or continuum potential. Fourier interpolation aligns the samples at observation only. At t=4 for dt=.0125 the curvature residuals were 0.001777, 0.0001867, 0.00001314, 8.441×10⁻⁷ and 5.312×10⁻⁸. At the finest spacing the angular error was 1.59×10⁻⁷. The alternate metric weights gave 0.175 and 0.0661. Ignoring offsets raised the curvature residual to 0.000434. Doubling dt changed the finest curvature residual by under 0.003% relative. live.txt records h, dt, time, alignment flag, min and max ρ, relative curvature error and the three angular errors.

Both tests use acceleration computed from the microscopic force, so they check a local equation along the sampled states. They do not measure accumulated trajectory error, independently infer a metric from clock readings, or show that a given isolated particle sources exactly its total energy.

## Independent evolution in geometric variables

pair.py integrates the scalar curvature equation and the constrained angular equation directly in the continuum. Write b=n_t, v=ρ_t, u=x+2y−w. The two accelerations are

    v_t = 6ρ_uu − ρK − 4ρ³V(n)
    b_t = Proj_n [6n_uu + 2(6ρ_u n_u − v b)/ρ − ρ² grad V(n)] − n〈b²〉.

Use Fourier spatial differentiation and fourth-order Runge–Kutta in these variables, with the same initial analytic random profile as live.py. The continuum integration never calls the finite-h force. Compare reconstructed ρ n at time 4 to the interpolated microscopic solution on 128 common points. pair.txt records the unit-norm errors, continuum refinement difference and rows with h, time step, raw RMS differences at that step and its half, RMS after removing the leading Verlet time error by (4X_half−X_full)/3 and the latter normalized by RMS(ρn−1).

For the .00625/.003125 time-step pair the normalized errors as h decreases from 1 to 1/16 were 0.002910, 0.0002365, 0.00001630, 0.000001047 and 0.0000000659. The finest unextrapolated RMS difference was 2.41×10⁻⁷ in absolute field units, compared with 1.47×10⁻⁸ extrapolated. At h=1/16 the previous time-step pair gives 1.470×10⁻⁸ as well. These are endpoint comparisons for one physical duration, not an orbit stability test. replay.sh reproduces the calculations in a working directory on a compute host.

The RMS change from 64 to 128 continuum samples was 2.23×10⁻⁹ and from 128 to 256 was 1.38×10⁻¹⁰, halving the time step each time. See fine.txt.
