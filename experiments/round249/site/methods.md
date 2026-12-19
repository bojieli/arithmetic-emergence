# R249 reproducibility and derivations

## Candidate family

The spatial lengths are (2A,W) in two dimensions, (2A,A,W) in three and (2A,A,W,A) in four. Set A=12 for the main tests and A=60 for enlarged controls. Let z be a counter of period r dividing A. Shift X by one, Y by one while adding x to z, and W by one while adding A b to x at the seam. In two dimensions omit Y and let W itself add x to z as well. The V shift in four dimensions is ordinary. The inverse W step is consistent because r divides A. W=14,16,20,24,28,30 and r=1,2,3,4,6,12. The two wrap values are b=0,1. The order-one case has a trivial counter. This is the reachable component of any cyclic counter with the same commutator order in the linear problem.

Use K=.20890894205034952, k=K/64, J=1+K−k, g=(1,B,B,1) repeated, B=1+.04[.2 log(84.79318771573914)−.8]. L=(3/d)(kL₁+JL₅), where each Lₛ is the sum of differences across all 2d signed s-steps. The weighted degree is 6(k+J) regardless of d. For the centered half-kick impulse, initialize u₋₁=u₀ at the source, then evolve

    uₙ₊₁ = uₙ + (gₙ₋₁/gₙ₊₁)(uₙ−uₙ₋₁) − hₙ(gₙ/gₙ₊₁) L uₙ,

with h₀=.02 and hₙ=.04 thereafter. Here u₋₁ is only an initialization variable for the first half kick. The physical model is the weak derivative of the [R227 update](../../round227/joint/tangent.cpp). No finite-amplitude stability claim follows.

## Generation and checks

[spatial.cpp](spatial.cpp) advances real arrays in coordinates through tick 120. It retains both the source trace and its half-period X translate for the pickup test. [acquire.py](acquire.py) generates all 2D and 3D observations directly, then obtains 4D observations by the following polynomial identity. Put x=.04λ with λ a 3D eigenvalue, Yₙ=gₙuₙ. For a mode of unit amplitude

    Y₀=1,  Y₁=B−x/2,  Yₙ₊₁=(aₙ−x)Yₙ−Yₙ₋₁,
    aₙ=1+gₙ₊₂/gₙ.

An independent V mode p adds ℓ(p)=2[k(1−cos p)+J(1−cos 5p)]. The new spectral argument is .75[x+.04ℓ(p)]. Expand the resulting Y-polynomials in the original Y basis using xY₀=2B Y₀−2Y₁ and xYₙ=aₙYₙ−Yₙ₋₁−Yₙ₊₁ for n≥1. Average over V modes. The resulting triangular map on the measured 3D signal has maximum row absolute sum 3.047 or less. Direct full 4D coordinate tests at (r,W,b)=(1,14,0),(3,24,1),(12,26,0) agreed for both traces within 9×10⁻¹⁶. These independent checks are recorded in direct.txt (`direct.txt`).

The template calculation uses a different method. The X shift by A commutes with all graph operators since r divides A. Split its eigenvalues as (−1)^s for s=0,1. At a single site both sectors have weight one half. At the translated site the odd contribution has the opposite sign. W momenta are 2π(j+bs/2)/W. Let φ=2πa/r be a counter character. In the X block of length A, choose pₓ=πs/A and a periodic basis. Each stride h with weight wₕ=k or J contributes on row l

    diagonal    2wₕ[2−cos(h(pᵧ+φl))]
    columns l±h    −wₕ exp(±i h pₓ).

Use pᵧ=2πj/A except in 2D, where pᵧ is the W momentum and no independent W term is added. We keep the X-origin eigenvector weights, since not every 2D graph is homogeneous in X. In 3D and 4D add ℓ of each ordinary remaining momentum. Scale by 3/d. For enlarged cases the relevant periods are multiples of r and the source measure equals the normalized spectral trace. Fold the magnetic unit cell to period r/gcd(a,r), preserving the seam parity. [basis.py](basis.py) computes these blocks through the system LAPACK wrapper [eig.py](../../round117/species/eig.py).

[spectral.cpp](spectral.cpp) accumulates a spectral grid with 2,048 intervals in ξ, λ=6(1+K)(1−cos ξ), using the 16-node interpolation method in [R213](../../round213/response/methods.md). It advances each scalar eigenvalue using momentum kicks with the initial half factor. Maximum discrepancy with separate acquisitions over all 121 source samples was below 7×10⁻¹⁵. All 72 stored R227 3D tangent traces agreed with the spectral calculation within 2.88×10⁻¹⁵. These tests use double precision without interval rounding.

## Two inference targets

The [main observer](infer.py) receives only the shuffled normalized record. It compares each full candidate tuple at once. The labels of the tested cases remain separate until [scoring](quality.py). This is programmatic separation. The data are generated in the forward-model family. It is not an externally blinded experiment. At a fixed sampling schedule the maximum normalized error η that allows an ambiguous observation for some pair equals half their maximum-norm separation at the threshold. The pair midpoint proves necessity. The triangle inequality proves sufficiency below threshold. Reported margins are estimates for the finite template family. The stride controls use only multiples of that stride in ticks 3 through the stated last tick, with known timing.

The first two source samples give independent local moments M₁,M₂ of L through

    M₁=(1−u₁)B/.02
    M₂=[u₂−u₁+.04(1+.5/B²)M₁] B/(.02·.04).

No directed links share a spatial endpoint in these periods. Therefore M₂−M₁²=18(k²+J²)/d. This exact axis estimate depends on the known equal-weight law. The tuple search does not use the first two samples.

[operational.py](operational.py) obtains cosine moments directly from the centered half-kick record using [R213's change of basis](../../round213/response/methods.md). Write T(x)=1+[((1+B−x)(1+1/B−x))²−(2+B+1/B−2x)²]/2. Build the polynomials C₀=1, C₁=T, Cⱼ₊₁=2TCⱼ−Cⱼ₋₁ in the measured Y basis. Integrating Cⱼ against the point measure requires only samples 0 through 4j. Compute R(t) as the weighted mean of these moments from j=−30 to 30, identifying C₋ⱼ=Cⱼ, with weights exp[−a j²/(4t)] and a=.64[(1+1/B)/2]²(1+B²)/2. Use D(t)=log₂[R(t)/R(4t)] for t=1,2. This is a finite temporal observable. It requires no separate diffusion dynamics. A gapped or partially mixed family need not have a volume exponent equal to D.

The mechanism check (`mechanism.txt`) varies r on the enlarged three-axis graph. At k=0 we put J=1+K to preserve total weight. The origin component has coordinates divisible by five. In units of five, Y⁵ adds 25 times the new X coordinate to the counter. Hence reducing the counter to its accessible order r/gcd(r,25) gives identical weighted graphs within each pair tested. Direct data confirmed this through tick 120 within 2×10⁻¹⁵. Adding short links breaks the equality.

## Detector and source controls

For a point response y and counter sum N, use y+β(N−y). In the linear equation N is exactly the order-one response by summing over z at every position. The spatial pickup is y+βH, where H is the response at x+A. Both mixtures start at one. At β=1 the counter mixture forgets r and the spatial mixture selects the even sector, whose W momenta do not depend on b. The observation model for each finite-aperture case supplies only the mixed signal, with no independent channel used for inference.

[aperture.py](aperture.py) represents each possible trace at β∈[0,.75] as a segment in the 78 retained samples. It fits by clipped least squares and accepts a unique candidate with Euclidean residual at most 10⁻¹⁰. The test of a specific mixture assumes the kind of pickup is known. To allow unknown type as well, minimize pairwise distances over all four ordered type combinations. Segment distance is obtained by solving a two-variable quadratic on the unit square and testing the interior and all boundary edges. Dividing by 2√78 gives a conservative lower bound for the maximum-norm half-gap. Near numerical degeneracies were not interval-certified. Complete pickup β=1 falls outside this fitted family and tests misspecification.

For two axes, the translation x→x+c accompanied by z→z+cw respects the seam if r divides cW. Reflection x→−x, z→−z also preserves the graph because ±A agree modulo 2A. Therefore root histories for x and x′ agree whenever r divides W(x±x′) for one sign. [offsets.py](offsets.py) checks all twelve source offsets per graph. There were 3,728 predicted equal pairs within a graph, with no additional equalities within 10⁻¹² on the measured window. Among 106 distinct 2D representatives, the smallest half-gap against any different tuple, including 3D and 4D competitors, was 8.19×10⁻⁵.

## Files

Run `./replay.sh` with Python 3, C++17 and LAPACK. It regenerates all inputs, the primary experiment and the [follow-up](followup.md). key.txt (`key.txt`) gives d,r,W,b,x per record. record.txt (`record.txt`) contains normalized scalar histories through 120. pickup.txt (`pickup.txt`) stores corresponding translated and summed channels used to synthesize the affected recordings. bank.txt (`bank.txt`) columns begin A,d,r,W,b,s, followed by the spectral response per parity. predictions.jsonl (`predictions.jsonl`) stores the pre-scoring results. quality.txt (`quality.txt`) reports validation errors, outside-set rejection and time sampling. slopes.json (`slopes.json`) includes all in-family primary estimates. The protocol hashes detect local changes and do not establish an external time stamp.
