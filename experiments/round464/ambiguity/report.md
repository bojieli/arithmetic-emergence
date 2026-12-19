# R464 | Exact minimum for a local observer

**Three independently addressable component labels per reset are necessary in the worst case and sufficient in general.** This holds both for instantaneous preparations and for finite constant forcing with an ideal time-resolved detector. I found an exact pair of nonnegative, graph-invariant quartic laws indistinguishable for all time by arbitrary drives supported on any two labels. The pair shares the full linear operator with orig.

## Scope

One 625-component cell, real fields X, canonical kinetic coefficients, smooth spatial gradients zero, vacuum X=1 at rest. The unknown is a homogeneous quartic V invariant under all 10,000 vertex permutations of the R442 graph. The labels and their transitive group action are known, the Hessian at the vacuum is M=(6I−adjacency)/8, and no independent sign symmetry is assumed. One fixed scalar detector reads a component. Any label can be addressed, but the union of driven labels over an entire trial between resets has size at most k. Actuation at the detector counts as a source. A single actuator moving among many sites without reset can exceed this information budget. Sources are additive external forces or prescribed initial displacements. Arbitrary precision, time resolution and unlimited independent repetitions are idealizations.

The lower bound concerns the entire class, not identification of orig among particular candidates. It permits nonlocal quartics on the internal graph. With component sign symmetry, R443 already gives uniqueness from M. Thus microscopic sign symmetry, locality and access to multiple channels have distinct roles.

## Why three suffice

Write V=T(X,X,X,X) for its symmetric tensor T. Immediate acceleration at detector o after displacing sites by vector f is −4T(e_o,1+f,1+f,1+f). Isolate the cubic-in-f term by scaling f or mixed finite differences. Each coefficient T(e_o,e_i,e_j,e_l) is accessible by superposing at most three basis sources including coincident labels. Transitivity gives every other first index by a known relabeling.

One can also start at rest, switch on a finite constant force f at t=0 and measure displacement alone. Let X=1+a t²+b t⁴+c t⁶+d t⁸+…. The equation X''=f−∇V gives a=f/2, b linear and c at most quadratic in f. Therefore the only degree-three forcing contribution to 56 d_o comes from −4T(e_o,a,a,a). The cubic part of d_o is

    −T(e_o,f,f,f)/112.

Again polarization suffices. Taking the right-hand Taylor coefficient is an exact identifiability argument. It can be very poorly conditioned for finite timing precision. It does not imply that a finite number of noisy samples resolve every interaction.

## Exact dynamic lower bound

Let E be the 64-dimensional eigenspace of M at 5/8, Π its orthogonal projector, Y=X−mean(X)1. Normalize an invariant nonzero symmetric fourth tensor S on E to Frobenius norm one. The certificate below establishes

    S(e_i,e_i,u,v)=0 for every site i and all u,v.
    S(a,b,c,d)=S(Πa,Πb,Πc,Πd).

Use the two potentials

    V₀ = mean(X)² (XᵀMX)/2 + ||Y||⁴
    V₁ = V₀ + S(X,X,X,X)/2.

Both are graph-invariant homogeneous quartics with the required Hessian. Cauchy–Schwarz bounds the added term by ||ΠX||⁴/2 ≤ ||Y||⁴/2, so both are nonnegative. Neither is presented as the original model. The coefficient 1/2 is chosen for an explicit positivity margin.

Under V₀ the projected equation is

    (ΠX)'' = Πf(t) − [ (5/8) mean(X)² + 4||Y||² ] ΠX.

Consequently every drive on i,j leaves ΠX in span{Πe_i,Πe_j} when starting from uniform vacuum. The same holds after displacing or kicking only those sites. Any triple from this span repeats at least one projected label after expansion. The certificate implies ∇S(X,X,X,X)=0 there, where the gradient acts on all four copies of X. Uniqueness of the ordinary differential equation makes the two trajectories identical, even if every component is observed continuously. This also covers feedback drives using the same two labels, for which a unique solution exists.

**A concrete separating test.** Use the first certified tensor, coordinate order (x,y,z,w) flattened in base 5. Displace sites 381,237,311 by the same amount a. At detector 585, |S(e₅₈₅,e₃₈₁,e₂₃₇,e₃₁₁)| after normalization is 1.164440351998797×10⁻⁵. Thus |Δacceleration|=1.39732842239856×10⁻⁴ |a|³. With additive constant forces of amplitude a instead, |ΔX| starts with 3.11904×10⁻⁷ |a|³ t⁸. These figures include the 1/2 coefficient in V₁. The gains printed by norm.py use a unit coefficient. Any desired detector can be reached by translating all four labels.

## Symbolic certificate and verification

1. dynamic.py builds adjacency using the actual x, twisted y and w steps. Discover Π by floating eigendecomposition, then round 2500Π to integer P. exact.py and norm.py verify P=Pᵀ, P²=2500P, adjacency P=P and trace P=64×2500 exactly. The rank of adjacency−I modulo 10007 is 561, so the eigenspace has at most 64 dimensions over the reals. Together these checks certify the projector. Numerical diagonalization only proposes the integer object.
2. The character of the action g on E is tr(gP)/2500. Averaging (χ₁⁴+6χ₁²χ₂+3χ₂²+8χ₁χ₃+6χ₄)/24 with χ_j=tr(gʲΠ) gives exactly **144** invariant quartics on E. norm.py checks this by integer arithmetic.
3. For a four-label set C, let v_C=P Σ_{i∈C}e_i. Form G_C=Σ_g (g v_C)^{⊗4} over graph permutations. D evaluates G_C on 200 tuples of four coordinate vectors. Of 155 trial columns 144 are independent modulo prime 10007, proving independence over the rationals. Thus they span the whole 144-dimensional space.
4. H evaluates G_C(e₀,e₀,e_j,e_l) for 2080 unordered pairs with repetition among 64 selected projected basis vectors. Their Gram matrix has rank 64 exactly. Transitivity means these constraints suffice for every site. H has rank at least 142 by modular elimination. Two independent integer combinations Z of the columns are verified to obey HZ=0 on **all** 2080 rows and rank(DZ)=2. Thus the kernel dimension is exactly 2. The two tensors are the columns of GZ. Neither vanishes.
5. certificate.npz archives the coordinate choices, tuples, seed sets C, integer H,D and decimal representations of the integer Z. The matrix products generating H,D use float64 with integral operands bounded in absolute value by 484. Even the sum of absolute values of 10,000 fourfold products is below 2⁵³. Subsequent nullspace and rank checks use FLINT exact arithmetic. norm.py computes Frobenius inner products by collapsing the double group sum to 10,000 times the relative group sum and using P²=2500P. Normalized ratios alone use final floating conversion.

## Instantaneous ambiguity for the whole cell

The following counts concern initial acceleration only. Dynamic data can distinguish many of the invisible coefficients. rank.py computes invariant dimensions by Burnside averaging over the graph group. Monomial multiplicities 4,31,22,211,1111 contribute respectively 1,59,53,12956,640630. Squarefree cubic orbits number 4457.

| Known data | Linear rank including known Hessian | Remaining quartic dimensions |
|---|---:|---:|
| M only | 54 | 653645 |
| M and all one-site displacement tests | 172 | 653527 |
| M and all two-site displacement tests | 17526 | 636173 |
| M and all three-site displacement tests | 653699 | 0 |

For M alone, diagonal and off-diagonal orbits are independently attainable via monomials of patterns 4 and 22. Stationarity is already implied by the specified zero-row-sum Hessian by homogeneity. With one source, the cubic force response exactly sees patterns 4 and 31. The quadratic force sees in addition the 59 ordered off-diagonal contractions T(e_i,e_j,e_j,1). They are freely assignable via pattern 211 with doubled index j, because edge sums on the complete graph excluding j span all vertex weights. The diagonal second derivative is now fixed by 4 and 31. The remaining 53 off-diagonal second derivatives can be set via squarefree quartics.

With two sources every repeated-index tensor component is known. The remaining squarefree quartics contribute only through their contraction to squarefree triples, determining all lower contractions. This gives 4457 independent constraints. To justify surjectivity, on the space of squarefree r-sets define U by inclusion into (r+1)-sets with coefficient one and D=Uᵀ. Direct counting gives DU−UD=(n−2r)I, so U is injective for r<n/2 by the squared norm identity. Hence D is onto, including after averaging over the symmetry group. validate.py independently checks all four ranks for cyclic and dihedral examples on 7,8,9 sites by exact rational elimination.

The first witness in witness.py sums products of four disjoint w differences over the group. It vanishes in initial force tests with ≤2 displaced labels. Unlike the later eigenspace construction, it becomes visible as waves spread. At t=2 for two sources the detector discrepancy was 1.37191,1.37182,1.37180 times 10⁻⁷ under two successive time step halvings. That exploratory perturbation added to orig was not certified globally nonnegative. The dynamic pair above supplies the positivity guarantee.

## Replay

Run `uv run --with numpy --with python-flint sh run.sh` here. The first exploratory trajectory check imports the base force from R443. The exact dynamic construction is self-contained. Full outputs are in the corresponding .txt files. No GPU was used.
