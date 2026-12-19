# Can a return record determine dimension in the shared nonlinear experiment?

At the launch site, 80 noisy observations of the unit pulse identified the correct finite graph in 463 of 500 trials at 1% noise and all 500 trials at 0.1% noise. The inferred graph has 287 sites within four moves and 2,863 within eight, giving a volume exponent of 3.3184. At fourteen moves the entire graph has been visited. Its finite-scale exponent cannot determine whether a large-system continuation would have two or three extended directions.

## One dynamical rule and one detector

The graph uses x,y modulo m, central z modulo p dividing m, and w modulo q. An X move increments x. A Y move increments y and adds x to z. A W move increments w. Include each inverse. The target is $(m,p,q)=(10,5,9)$, with 4,500 vertices and six neighbors per vertex. Shuffle vertex identifiers and the local neighbor orders. Excite one vertex o with $u_0(o)=A$, all other sites zero, and $u_{-1}=0$ throughout. At spacing 1 and step 0.2 the rule is
$$
u_{j+1}(i)=2u_j(i)-u_{j-1}(i)+0.04\left(\sum_{v\sim i}u_j(v)-7u_j(i)+0.1u_j(i)\log |u_j(i)|^2\right),
$$
with zero logarithmic term at zero amplitude. Observe only $u_j(o)/A$ and add independent centered Gaussian errors of standard deviation σ. This treats the initial amplitude as a reference for the readout. In the amplitude-blind test the normalized series is supplied without its conversion to physical field units.

The observer knows the rule and searches the 48 products of $m\in\{5,10,15\}$, $p\in\{1,5\}$, $q\in\{5,7,9,11,13,17,25,65\}$. All have the same degree. The templates evolve unlabeled candidate data from the same kick, implemented using an unshuffled enumeration. Fit by minimizing squared error on consecutive ticks beginning at 1. Compare graph parameters and estimated ball counts against the hidden target, then use the winning template to predict exact normalized returns on ticks 81 through 96. Only the target graph is used as ground truth. Percentages estimate conditional success on this target, without tests on unrelated graph families.

The nonlinear recurrence has no assumed linear heat-trace interpretation. The route to dimension is through candidate graph identification and independent volume computation. It does not measure the spectral dimension by fitting a power law to a nonlinear oscillation.

## How much of the signal is informative?

For identical XY factors with W periods 9 and 65, no difference can reach the origin before tick 9. On the shorter ring, the two fronts at distance four first pass through the extra edge at tick five. The difference then needs four more steps to return. At the first affected event each incoming difference uses only the spatial coefficient 0.04, since both prior local states still agree. The first normalized difference is $2(0.04)^9=5.24288\times10^{-13}$. All four amplitudes agreed with this within $10^{-15}$ in absolute value. Correct identification at later times relies on much larger signals.

With A = 1 and σ = 0.001, using 16, 32, 48, 64 and 80 readings gave 21, 241, 290, 498 and 500 successes respectively out of 500 trials each. At σ = 0.01, 80 readings gave 463 successes. The normalized RMS discrepancy on the 16 later noiseless readings was 0.00692 for that last test. Its mean absolute error in the estimated four-to-eight-step exponent was 0.01610. These results average over independent trial noise. The 80-sample closest alternative was $(15,5,9)$ at Euclidean record distance 0.03152. Since this sensor receives densely spaced samples, its assumed independent per-tick errors matter.

The normalized first reading is $1.72+0.008\log A$. Multiplying the field by a constant changes later normalized dynamics as well. For A equal to 0.01, 0.1, 1 and 10 the correctly calibrated 80-sample test at σ = 0.01 gave 393, 403, 463 and 497 successes. Against the three non-unit launches, forcing A = 1 in every template failed in all 1,500 trials even at σ = 0.001. A separate fit searching all four launch scales and all 48 graphs recovered the amplitude in all 2,000 trials at σ = 0.01. Corresponding graph successes were 392, 406, 473 and 499, using fresh noise. The amplitude grid contains each true amplitude exactly.

## Exact counts and the choice of large-system limit

First find the number $S(j)$ of sites at XY-subsystem distance j by breadth-first enumeration including z. The W factor is independent, so the exact product ball is
$$
V(r)=\sum_{j=0}^r S(j)\min(q,2(r-j)+1).
$$
Independent full-graph enumeration on the target gave the same counts. From radius zero through fourteen they are

    1, 7, 29, 99, 287, 677, 1291, 2059, 2863, 3563, 4044, 4310, 4440, 4490, 4500.

The local doubling exponent $\log_2[V(2r)/V(r)]$ equals 2.0506, 3.3069, 3.3184 and 0.6524 at r = 1, 2, 4 and 8. It becomes zero after saturation. The finite graph has no asymptotic power-law growth.

Compare two sequences containing exactly this target at m = 10. Both keep p = 5 and use m = 20, 40, 80, 160 and 320, with the same local edges and equation. One keeps q = 9, the other uses q = m−1. Measure volume growth at radii $r=m/5$ and $2r$. Both radii are below half the base circumference. All five residues are obtainable at bounded extra cost by repeated unit commutator loops. Thus for fixed q the ball has leading term $2pq r^2$. With q = m−1 and the chosen radii it has leading term $4p r^3/3$. These follow by sandwiching the count between the projected Manhattan balls at r and at r minus the bounded residue overhead, multiplied by p.

At m = 320, radii 64 to 128 gave exponents 2.03997 and 2.98546 respectively. These are exact graph counts, without simulations of the large dynamics. Even noiseless readings of the original finite system for arbitrary duration agree under both extrapolations since the starting graph and equation coincide. Resolving the large-scale distinction requires access to a larger system or a separate assumption about how the direction lengths scale.

Run python3 run.py with a C++17 compiler. The script includes the solver, seeded tests, direct graph enumeration, normalized traces, model indices and prediction errors. A second run reproduced results.json byte for byte.
