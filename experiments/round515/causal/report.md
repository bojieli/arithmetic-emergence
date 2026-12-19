# R515 • Local ordering for interacting waves

The R372 original nonlinear Hamiltonian and R349 periodically driven recurrence have different answers. A Verlet integration of R372 needs two ordered position slices and local queues, with no periodic phase to infer. The nonlinear R349 cubic example can require eight slices even with full-field observations. Neither calculation supplies an intrinsic physical time standard.

## Original nonlinear arithmetic

Use the unpinned seven-hop R372 force on the R404 microscopic lattice in the live reduction u=x+2y−w. This retains all 625 residue components at each of 20 staggered axial cells. Spacing h=1. The scale, dependency edges, ordered history and integration step are supplied. There is no projection removing counter-arithmetic vertices. In X=1+Q the acceleration is

    a(X) = −G X − X M(X²)/2 .

The position form of Verlet is X⁺=2X−X⁻+dt² a(X). The initial previous slice is X−dt P+dt² a(X)/2. Reversing P at fixed X changes the next field by 2dt P. Thus two ordered position slices are sufficient and one does not work in general. The continuous Hamiltonian instead takes one phase-space state (X,P), without a discrete update period.

Attach to each directed edge a capacity-two FIFO initialized with the source's current sample. A site whose inputs are all nonempty consumes their oldest values, performs Verlet, and appends its new position to every outgoing queue. The two queues of opposite directions jointly contain two samples. Every enabled update therefore has space to send. By induction, with nᵢ attempted-success counts recorded only for auditing, the queue j→i has length 1+nⱼ−nᵢ and its first sample, if present, belongs to the slice needed at i. A site of minimum count is always enabled. Since other firings can only add to its inputs, fairness gives unbounded progress. These are local, atomic actions. Simultaneously enabled adjacent sites can also execute serially in either order, as they consume the oldest values before seeing any new value.

Two initial fields, dt=.1, .05, .025 and two schedules each yielded **14,000,000 matching site steps with zero discrepancy** against matched synchronous arithmetic. One schedule randomly delays a subset of sites. The other uses descending three-color batches. Both use NumPy for sets of serializable actions. Maximum separation reached six local updates. Reading the latest neighbor instead at dt=.1 gave errors .09289 (mixed initial data) and .02931 (coherent k=2). The coherent start reached k=1 Fourier RMS .008610 at time 4 on the finest step, so this comparison includes nonlinear transfer.

| Initial state | dt | final RMS vs dt=.0125 | relative energy change |
|---|---:|---:|---:|
| mixed | .1 | 1.880×10⁻⁴ | −7.337×10⁻⁴ |
| mixed | .05 | 4.469×10⁻⁵ | −1.832×10⁻⁴ |
| mixed | .025 | 8.935×10⁻⁶ | −4.579×10⁻⁵ |
| k=2 | .1 | 4.876×10⁻⁵ | −6.472×10⁻⁵ |
| k=2 | .05 | 1.160×10⁻⁵ | −1.617×10⁻⁵ |
| k=2 | .025 | 2.319×10⁻⁶ | −4.041×10⁻⁶ |

Time reversal errors were below 8×10⁻¹⁵ RMS. This checks time convergence only. The synchronous comparison shares the force with the asynchronous implementation. Its role is to test ordering.

## Exact physical evolution has a different locality property

At X=1 the variational acceleration is −(G+M)δX. Start from a unit position perturbation, zero velocity and sum the response over the transverse coordinates and counter, leaving y. On a chain long enough to avoid wrapping, only a +16 primitive y hop can attain displacement 16 in one application. The spatial gradient only reaches 10. The Taylor series of the position response at y=16j first has a nonzero term

    (−231/625000)ʲ t^(2j) / (2j)! .

Exactly one sequence of maximal shifts contributes after the transverse sum. flow.py verifies the rational recurrence through j=12, including the zero coefficients at lower orders. The coefficient at distance 64 is already only 4.63×10⁻¹⁹. For each finite j the analytic response is nonzero for sufficiently small positive time. Because this derivative of the nonlinear flow is nonzero, a finite-radius one-shot exact map independent of remote data cannot generally reproduce the flow. At fixed mesh the continuous-time equations therefore have no exact compact support cone growing linearly from zero. The tail can be immeasurably small. This observation says nothing against finite-speed continuum propagation in the smooth limit. The finite hop count of a Verlet step belongs to the integrator.

## A separate theorem for periodically driven interactions

Consider a recurrence

    X(t+1) = g(t) X(t) + F(X(t)) − X(t−1)

where g repeats H,L,L,H with H≠L. Assume F is autonomous, odd, finite range and vanishes at zero. This includes the R349 axial cubic example. It also covers a *modified* arithmetic rule that inserts periodic driving into the Verlet recurrence. R372 itself has constant g=2.

**Eight consecutive ordered slices suffice at spatial radius four in F-dependency hops.** To predict site i at t+1 take the centers t−2, t−4, t−6. If any has a nonzero component at a site j within radius three, its recurrence residual divided by that component determines the coefficient there. Since g is shared across sites, g(t) is that same value for t−4 and the opposite value for t−2 or t−6. This needs the local F evaluation at j. If no witness exists, the three center fields vanish throughout radius three. The equation at t−4 implies X(t−3)=−X(t−5) throughout radius two. At t−5 and t−3 the sum of adjacent slices is zero. Adding these two equations at radius one cancels F by oddness, leaving (g(t−5)−g(t−3))X(t−5)=0. Hence X(t−5) and X(t−3) vanish on radius one. The equation at t−2 now gives X(t−1)=0 there, so X(t)=0 at i. Its unknown coefficient is irrelevant. No time index need be transmitted. A phase-free actor can store the last eight entries in order and exchange such histories through the same handshake on the expanded neighborhood.

**Seven can fail globally.** In R349/flux use a constant real wave. The spatial convolution has zero sum in exact arithmetic and F is −.01 X³. Choose v=√(H/.01), so Hv+F(v)=0. Write B(g)u=gu+F(u). With offsets 0 and 1 the seven slices

    −B(L)v, −v, 0, v, 0, −v, −B(L)v

are identical. The two next values differ by (H−L)²v ≈ .000699748. phase.py verifies the construction by exact rational arithmetic after dividing by v. The rounded axial kernel sums to −1.07×10⁻¹⁷, which can also be absorbed into H and L in this example. This worst case uses a large field, outside a small-oscillation claim. In contrast to R498's linear patch obstruction, it works even for an observer of the entire finite field.

**Tests.** Across four offsets on 521-site R349 cubic waves the autonomous history predictor made 54,184 held-out forecasts with maximum error 2.49×10⁻¹⁶. Across four offsets of the separately driven seven-hop model, 1,300,000 forecasts had error below 9×10⁻¹⁶. The random cases used a witness at the site itself. A distinct compact pulse on a 1,041-site chain had all three central witnesses zero. A witness at offset 192 recovered the necessary coefficient. Its magnitude was only 6.1×10⁻¹², illustrating the lack of a noise robustness guarantee. The history predictor was checked against synchronized histories. The FIFO scheduling tests above were on autonomous R372.

Run `sh replay.sh` in this folder. The scripts use the R408 NumPy environment and read the R349 flux and R404 cell definitions directly. Saved outputs are original.txt, flow.txt and phase.txt.
