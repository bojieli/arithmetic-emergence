# Does the complex arithmetic signal converge?

**Yes on the fixed 625-state affine tile at finite macroscopic time.** At T = .8 the smallest active magnitude in the averaged equations is about 4.81606 × 10⁻¹⁰ in normalized units. The error in the original single-slice readout is first order in ε. Adjacent-slice averaging removes its leading time offset and gives second-order convergence. This distinction matters even when both measurements decode the same product.

## Scalar law and temporal transformation

Use [R121's experiment](../../round121/slow/protocol.md). Each of x, y, W and the counter z takes five values. From each node the three short forward moves increment x, increment y while adding qx to z, and increment W. The reverse moves undo these steps. Let L be the positive unit-weight short Laplacian, K = .20890894205034952, C = 12(1+K), γ = .001, P the counter mean and Q = I−P. All fifth powers act trivially on the deviation tile. The alternating carrier itself lives on an even cover. Its on-site force increment is exactly affine throughout the unit neighborhood.

The current and preceding deviations equal ε times the same launch. A contributes .1 cos(2πz/5) at x = a, y = 0 and B contributes .1 cos(2π(z+W)/5) at y = b. Their contributions add on contact. The launch has controlled orientation and phases. The detector for a normalized field u is

    Z(u) = (2/625) Σ_i u_i exp(−2πi W_i/5).

For the tuned orbit write r = 1 + .04 f′(A), A = 84.79318771573914, f′(A) = .2 log A − .8, g = (1,r,r,1), and D = mean[1/(g_n g_(n+1))] = (1+1/r)²/4. The shape g solves the spatially constant temporal tangent equation. Its first value is one. Other normalizations give different numerical launch amplitudes and detector factors.

Factor the physical deviation as ε g_n u_n and write δ = .2 ε. Define the discrete momentum

    p_n = g_n g_(n−1) (u_n−u_(n−1))/δ.

For a short-link argument v define M_i(v) = ½ Σ_j(v_i−v_j)² and B_i(β,v) = Σ_j(β_i+β_j)(v_i−v_j) on incident short neighbors. Write T_ε = I−Kε² L/C, J_ε = Q+T_ε P, s = T_ε P u, v = J_ε u and b(x) = x/√(1+x²). The exact transformed updates are

    p_(n+1) = p_n + δ F_ε(g_n,u_n)
    u_(n+1) = u_n + δ p_(n+1)/(g_n g_(n+1))
    F_ε(g,u) = K g² { −Lu + γ [g T_ε P(b′(gs) M(v)) + J_ε B(b(gs),v)] }.

The previous slice equals the current one, giving p₀ = 0. The transformation removes the large carrier oscillations analytically. It assumes exact critical tuning. Using the printed rounded coefficients directly can accumulate detuning and roundoff at very fine resolution.

## Averaged equation and accuracy

The finite-dimensional limit is

    u″ = D [F₀(1,u)+F₀(r,u)]/2,    u(0) = launch,    u′(0) = 0.

Thus s = Pu and v = u in the limit. The RK4 implementation retains the saturated function and its full derivative. It uses the same normalization as the [independent coefficient and interval calculation](../../round121/audit/protocol.md).

At n divisible by four let Y_n = (u_n+u_(n−1))/2. Starting from (Y_n,p_n) the exact four-tick sequence first drifts by half a tick, then has four force updates with coefficients 1,r,r,1 separated by drifts with multipliers 1/r, 1/r², 1/r, and finishes with another half drift. Its reversal is the same sequence with negative δ. The forces depend on ε only through ε². The leading increment is exactly four times δ times the averaged first-order vector field (Dp, mean F₀). Symmetry cancels the second-order local defect, leaving O(δ³) per four ticks on bounded sets.

The averaged potential is the time average of

    K g² [ ½ (u,Lu) − γ Σ_i b(g(Pu)_i) M_i(u) ].

It is nonnegative for |γ| < ½ because Σ M = (u,Lu) and |b| ≤ 1. Adding kinetic energy ‖u′‖²/(2D) gives a conserved quantity. Bounded speed controls the whole solution on finite intervals even along spatial constants. Smoothness on a neighborhood of this compact trajectory and the finite-time Lipschitz estimate for the four-tick map therefore give O(ε²) global error for (Y,p). For sufficiently small ε the factor ε in the physical displacement keeps the solution inside the affine tube. This reasoning is for a fixed tile and finite macro time, without uniformity in increasing system size or observation time.

At a registered four-tick sample, g_n = g_(n−1) = 1 exactly. Consequently

    Z(u_n) = Z(u(T)) + (.1 ε/D) Z(u′(T)) + O(ε²).

The coefficient of ε comes from the registration of the current slice relative to the symmetric launch. The doubled phase product decoder is unchanged by a real amplitude correction except near a zero. The physical unnormalized signal still shrinks as ε.

## Numerical check

solve.cpp evaluates each undirected edge once and accumulates forces of opposite sign on its endpoints. It contains an RK4 solver for the averaged equation and a separate momentum recurrence for the discrete one. Direct RK4 cases include all five b at a = 0, both q = 0 and q = 1, both nonzero twist orientations at (2,2), omitted inputs and γ = 0. The reference shear relation Z(a,b,q) = exp(2πi qab/5) Z(0,b,|q|) extends the comparisons to all archived R121 records. The complex cases at (2,2) test that phase relation directly.

* At T = .8 the smallest active magnitude is 4.81605669 × 10⁻¹⁰. For (2,2) the complex values are approximately (−1.48824336 ± 4.58034210 i) × 10⁻¹⁰, with positive imaginary part at q = 1. The reference q = 1, b = 2 value is negative real and agrees with the independent interval enclosure. The largest change on halving the RK4 step from .005 to .0025 is 8.42 × 10⁻¹⁸. This comparison is a numerical check, not an interval bound.
* At ε = 1/8 the maximum relative complex error |Z_discrete−Z_ODE|/|Z_ODE| is .05756 for the single slice and .001248 for the adjacent mean. At 1/128 the two values are .003674 and 4.87 × 10⁻⁶. At 1/1024 they are .0004598 and 8.63 × 10⁻⁸. Subtracting the predicted first-order term at 1/128 leaves 4.88 × 10⁻⁶. These maxima use the independently evolved nonblank representatives and complex holdouts. The smallest corrected errors approach floating-point sensitivity.
* At 1/8 the archived R121 records include 75 active and 69 null trials. The maximum phase discrepancy from the averaged signal over active cases is 2.96 × 10⁻⁹ radians, despite the larger amplitude error. At 1/128 only 15 active and 33 null trials were registered. Their maximum complex discrepancy from the independent discrete recurrence is 1.78 × 10⁻¹⁵ and the largest archived blank is below 9.55 × 10⁻¹⁶.
* Minimum active RK4 magnitudes at T = .2, .4, 1.6 and 3.2 respectively are 2.30 × 10⁻¹², 3.54 × 10⁻¹¹, 3.70 × 10⁻⁹ and 9.25 × 10⁻⁹. The first two observations can fail a 10⁻¹⁰ magnitude threshold even in the limit. These are separate times. No selection of a best frame was used.

The result concerns an arithmetic observable on a prepared invariant subspace. It supplies neither a physical mechanism that prepares these inputs nor evidence that a general wave equation computes products without this geometry and measurement.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The script uses the Python standard library and C++17, and reads the existing R121 archive (`../../round121/slow/results.json`). The discrete and averaged evolutions are independent of that archive. raw.txt contains blocks in the order of the tests list in run.py. Each row holds the time index in units of .2, the complex state readout and the complex velocity or discrete momentum readout. results.json stores the comparisons, including errors at each archived resolution. Its time keys 1, 2, 4, 8 and 16 correspond to the same units.
