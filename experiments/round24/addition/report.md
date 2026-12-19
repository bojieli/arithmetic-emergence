# Does adding two windings add their return phases?

Two discrete wave equations have the same continuum limit and very different finite-grid behavior. Only one has an exact phase addition rule at every tested resolution. The exact rule belongs to the hopping operator. Measured phases from extended moving pulses differ slightly from it.

## Two microscopic steps

Use the single-harmonic reduction of the logarithmic clock equation from the circuit study. The ordinary spacing is $1/n$, the internal spacing $1/n^2$ and the period $p=12n^2$. Denote the internal translation by S. Its eigenvalue on mode r is $\exp(2πir/p)$. Let $B=2πr/12$ and $C=4n^4\sin^2(B/(2n^2))$. We use even n and freeze the other two transverse profiles to Gaussians.

* In the earlier mixed derivative model the complex forward coefficient is $1+i(n/2)\sin(B/n^2)$. Its phase is $θ=\arctan[(n/2)\sin(B/n^2)]$. The constant frequency term before completing the square is $1+C$.
* Instead, each step along the axis now includes exactly $n/2$ steps of S. The forward coefficient is $\exp(iB/(2n))$. The axial energy is an ordinary positive squared difference across this diagonal hop. Give the internal Laplacian weight 3/4. In the code, the diagonal term $2n^2(1-\cos θ)$ compensates for the spatial routine subtracting twice the real part of the hopping coefficient. The squared dispersion before the logarithmic interaction is $1+3C/4+4n^2\sin^2((k/n+θ)/2)$.

Both converge at fixed k and r to $1+3B^2/4+(k+B/2)^2$. The second choice requires a growing internal step count, although its physical length shrinks. Neither choice follows uniquely from the arithmetic commutator.

## Exact prediction and field measurement

One circuit accumulates a link phase of magnitude $nLθ$. Opposite directions give a signed phase difference $P_r=-2nLθ$ modulo $2π$. For the diagonal hop this is $-L B$. Therefore $P_{i+j}=P_i+P_j$ and $P_{ij}=jP_i$ modulo a full turn. A single cyclic translation acts by a character. In the mixed derivative model, the arctangent is nonlinear and introduces a leading phase error $LB^3/(12n^2)$ at fixed B. The product test is repeated addition of an externally supplied label. It does not demonstrate a device that multiplies or a collision that produces the sum winding.

We launched opposite pulses separately at nominal speed 0.5, with the same compact launch procedure as the circuit test. Compare the phase differences at the common nominal return time and at separate measured center returns. Test all 30 unordered positive pairs with sum at most 11 and all eight ordered pairs of factors at least two with product at most 11. Report root mean squares of wrapped residuals in radians. Pairs reuse the same underlying data.

For length 35 and n of 16, the common-time addition residual was 0.72169 for the mixed derivative and 0.000541 for the diagonal hop. The product residuals were 0.87862 and 0.000503. Halving the time step changed the addition residuals to 0.72162 and 0.000241 respectively. The predicted link residuals are 0.72158 and zero. Using separate center returns on the original time step gave 0.72390 and 0.00725. The common-time comparison avoids time shifts becoming extra phases.

Across 240 pulse evolutions the fraction within five units of the center stayed above 98.66 percent. Relative energy drift was below 0.000050. We prepare each mode separately, restrict the field to that mode, and know the nominal arrival time. The mixed derivative asymptote is nonuniform over increasing winding. An exact transport law in the diagonal model is partly a result of choosing an integer translation as the microscopic step.
