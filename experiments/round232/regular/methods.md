# Graph and field verification

## Graph construction

The [enumerator](enumerate_graphs.py) uses the lexicographic order on two-element subsets of {0,…,7}. It forms the intersection graph A and its switched counterpart as given in the report. It checks every vertex pair, undirected symmetry, connectedness of both the graph and complement, and enumerates cliques recursively by adding a common neighbor exactly once. Including the empty clique, the two count sequences are

    I    1  28  168  336  280  168  56  8
    II   1  28  168  336  248   72   8  0.

No graph classification or external catalogue is needed. The names T(8) and matching-switched graph specify the constructions. The calculations use their explicit adjacency matrices.

Take a spatial position (x,y,w,h) and an internal arithmetic label z. Let X advance x and let Y advance y with z→z+x modulo five. Their commutator increments z. All ordinary periods are 20 and h has 28 values. Write P=A/12 for either adjacency A. For a signed W link of length s the destination w is w±s, and its h-transition probabilities are the row of P^s. Both signs give the same h law. The signed moves in X and Y are deterministic powers. This is an extension from deterministic W permutations to symmetric weighted transport. It does not assert that P is an invertible translation. The graph is connected. Two opposite W steps connect any hidden pair via a common neighbor, and unit X,Y loops reach the five counters. The sign alternation uses only x+y+w.

## Nonlinear update

Use the scalar coefficients of [R217](../../round217/nine/field.cpp). For each stride s let Lₛ be the sum of the six signed differences, each endpoint weighted as above. In particular Lₛ1=0. Set e=1/8, Δ=.025, k=K/64, J=1+K−k, K=.20890894205034952, L=kL₁+JL₅, C=12(1+K) and T=I−L/C. The alternating coefficients are g=(1,b,b,1) repeated with b=1+.04[.2 log(84.79318771573914)−.8]. The checker eigenvalue stays C since all odd links reverse the sign.

Write R for the five-counter mean repeated to its five slots. Define v=u−LRu/C, S=gₙTRu, a=S/√(1+S²) and a′=gₙ/(1+S²)^(3/2). For every incident bond ij sum over all its endpoint probabilities, with weight dᵢⱼ equal to the probability times .8k for the unit stride or .2k for the fourth. The nonlinear force is computed as

    Fᵢ = Σⱼ dᵢⱼ (aᵢ+aⱼ)(vᵢ−vⱼ)
    Dᵢ = Σⱼ dᵢⱼ (vᵢ−vⱼ)²
    f = T[γ R(F+a′D/2) − e⁴ S⁵/gₙ] − γ RF
    p ← p + Δ gₙ² (−Lu + γ F + f)/e²
    u ← u + Δ p/(gₙ gₙ₊₁).

The first kick has half weight. We use γ=.032 unless otherwise specified. Averaging the endpoint displacement before squaring would change this model. The [simulation](field.cpp) explicitly iterates weighted endpoints without quotienting h. Its two observers use different hidden labels. At every tick the external displacement injection is a fixed trigonometric function of tick and z plus .07 times that graph's measured displacement. A separate momentum injection also varies by tick and z. It checks normalized amplitudes in the regime |e gₙ u|<1.

## Rooted equivalence

Let E be the 28×3 indicator matrix for the three classes of a chosen h root and let B be the integer quotient in the report. The checked relation AE=EB implies P^sE=E(B/12)^s for all s. Because all vertices in any one class receive the same values for every input at fixed (x,y,w,z), this also handles an arbitrary weighted sum of identical endpoint functions of the pair of local states. Thus F,D, the linear terms, all counter averages and the pointwise functions agree after replacing the h index by its class. The full and quotient evolutions commute exactly. Each graph may use a different root. The quotient dynamics are identical under the obvious class correspondence. The proof covers arbitrary external controls supported on the singleton class in both systems with corresponding values, even controls over the whole ordinary grid at that one hidden index.

## Unmarked non-isomorphism

Consider the simple unweighted support of the primitive field links at strides {1}, {1,5} or {1,4,5}. The claim concerns these spatial connections, not the larger dependency set obtained after composing nonlinear filters. A²=8I+2A+4𝟙𝟙ᵀ by enumeration. Both A⁴ and A⁵ are strictly positive, so for every stride greater than one the W destinations fill the entire displaced hidden layer. For two vertices in the same fibre (identical x,y,w,z and distinct h) there are no common horizontal neighbors. The two unit W moves contribute 12 common neighbors for hidden adjacency and 8 for hidden nonadjacency. Each extra stride contributes 56.

For every possible starting h the enumerator forms the entire two-step distribution, whose value at a destination is its common-neighbor count with the start. Translation symmetry reduces the test to x=y=w=z=0. An x shift by c is accompanied by z→z+cy, which respects the twist since periods are divisible by five. Independent y,w,z translations also act. The exact checks give

    strides       degree     hidden nonedge     maximum outside fibre
    1               28             8                     12
    1,5             88            64                     56
    1,4,5          148           120                     56.

In the first row the off-fibre maximum exceeds eight. The computation explicitly checks that no off-fibre vertex has exactly eight. In all rows the indicated count is equivalent to same-fibre hidden nonadjacency. The entire check is repeated on positions alone with z suppressed. The relation's connected components are the hidden complements, which were checked to be connected. The clique counts therefore distinguish the primitive graphs even after all vertex names, directions and weights have been forgotten.

To implement a reconstruction with separately addressable positions, launch (1,−1,0,0,0) at one position with zero initial momentum. Its counter mean vanishes, so S and F vanish at launch. The remaining nonlinear source has equal counter components. Projecting the first displacement onto the zero-mean subspace removes it exactly. At another position the norm relative to the initial contrast is .02/b times the bare coupling, since the sole possible link carries a permutation of counters. Unit links have coupling k or k/12. Fifth links have J or J(A⁵)ᵢⱼ/12⁵, disjoint from both unit values. Hence a calibrated one-tick scan recovers the unweighted unit graph on positions without matching individual counter names across them. This uses many sites. The single fixed observer is not given access to that scan.

Run `./replay.sh` with Python 3 and a C++17 compiler. The implementation uses the constants from the R217 header. The protocol hashes preserve local design records and are not an independent registration.
