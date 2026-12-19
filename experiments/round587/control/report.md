# R587 — Same 625 masses, different nonlinear mixing

The native arithmetic interaction has an exact isospectral comparator preserving all 10,000 known graph permutations, every sign vacuum, the original sign-even quartic form, and the entire linear response from a single site back to itself. **A mixed first × second band excitation sends one output to squared mass .301940 in the native theory and .581448 in the comparator.** Alternatively a displacement and detector at the same single label separate the two through a sixth time derivative. These tests identify this pair. They do not establish uniqueness among all scalar laws.

## Exact comparator

Use the right X,Y,W hops on H₅×Z₅, the central counter Z=[X,Y], and Δ_U=2I−U−Uᵀ. Let P be the average of the five Z powers. Compare

    8M = Δ_X + Δ_Y + Δ_W,
    8C = Δ_X + Δ_Y + P Δ_W + (I−P) Δ_(W²).

Use V(X)=⟨X²,KX²⟩/8 with K=M or C, canonical inertia and identical spatial transport. The counter-neutral sector is unchanged. On its orthogonal complement C replaces the W step by a double step. Let U act by evaluating at 2w. Q=P+(I−P)U is orthogonal, fixes constants, and CQ=QM. The code verifies these identities by integer arithmetic. Thus C is positive semidefinite with simple constant kernel. Both potentials are nonnegative and stationary at every sign vacuum. Left translations and the 16 signed axis symmetries of [R442](../../round442/review/report.md) preserve C. The square of the field does not commute with Q.

The comparator is a **signed coupling**. Each row of 40C has off-diagonal entries −5,−4,−1,+1 with counts 4,2,10,8. It cannot be related to M by site permutation. The comparator still uses the arithmetic group. It changes how characters couple to the W axis and need not refute any hypothesis specifically about the existence of that group. Homogeneity gives identical diagonal entries of every spectral projector by trace. Thus all single-label linear return kernels coincide. A resolved two-label linear experiment can already separate the matrices, as expected from [R443](../../round443/inverse/report.md).

### Why a positive comparator is difficult here

For a connected unweighted Cayley graph of the **same group**, cospectrality fixes degree six by the first trace. Even positive weights on at most six neighbors must be unit weights, since in units of 8M the row sum of weights is six and the sum of squares is six by the second trace. Equality in Cauchy–Schwarz is necessary. The generators come in three inverse pairs. Their images in the abelianization ℤ₅³ form a basis by connectivity. Closed four-step words must therefore balance every generator with its inverse. The 66 immediate-return walks per root are common to every six-regular graph. Each commuting pair of generator axes contributes eight additional ordered square walks. The native fourth adjacency moment is 82, forcing two commuting pairs. The generator commuting with the other two is central. The remaining pair has a nontrivial central commutator. Sending X,Y to that pair and W to the third generator defines a surjective endomorphism by the class-two exponent-five relations, hence an automorphism. This excludes a nonisomorphic comparator in this class. Denser weighted graphs and graphs without the same regular group action remain open.

## A basis-independent nonlinear readout

In the cell-average inner product let Eᵢ be a real orthonormal eigenbasis for band i. Define

    T(i,j,l)=Σ_{u∈Eᵢ,v∈Eⱼ,r∈Eₗ} |⟨uv,r⟩|².

The orig force Hessian at 1 projected onto r has coefficient (λᵢ+λⱼ+λₗ)⟨uv,r⟩. Thus this sum is recovered from the mean squared mixed response to independent random unit preparations in bands i,j, after multiplying by their dimensions and dividing by the known squared eigenvalue sum. It requires no basis alignment inside degeneracies.

The lightest positive band has λ₁=.129194, dimension 10, nonzero counter charge and zero W charge. Band two has λ₂=.172746, dimension 16, including the two real W first harmonics. The other fourteen vectors have no W dependence. Products of the first band with those two harmonics span the lightest charged states with W frequency ±1. Each product has unit norm by separation of factors. For M their eigenvalue is λ₁+(5−√5)/16. For C it is λ₁+(5+√5)/16. Each corresponding band has dimension 20 by the [R438 spectrum](../../round438/closedform/report.md), exhausting those bands with the matching W harmonic. The W-independent inputs contribute nothing to either output.

| Inputs | Output λ | T native | T comparator |
|---|---:|---:|---:|
| 1,2 | .30193975 | 20 | 0 |
| 1,2 | .58144825 | 0 | 20 |

The full spectral projector computation agrees within 2×10⁻¹³. All first × first outputs agree. Indeed both laws coincide on the full W-independent sector, so even nonlinear tests confined there cannot distinguish them.

## One fixed detector, one addressed label

Set X(0)=1+a e₀ and initial velocity zero. Write F=X K(X²)/2, d=2a+a², m=K e₀, D=diag(X(0)), g=d Dm/2 and J=d diag(m)/2 + D K D. For the acceleration −F,

    X″=−g,    X⁽⁴⁾=Jg,    X⁽⁶⁾=−3 D²F[g,g]−J²g.

Here D²F denotes the force Hessian, giving 2g·K(X·g)+X·K(g²) with pointwise dots. At the prepared site all terms in the first two expressions depend only on diagonal spectral moments. In the third expression the only additional contraction is the entrywise row cube Σⱼ K₀ⱼ³. Its coefficient is −(1+a)d², three quarters from the Hessian and one quarter from J²g. The other contractions reduce to diagonal moments through order three since D differs from I only at the prepared site.

The row cube increases by 120/64000=3/1600. Thus for a=1 the exact sixth derivative difference C minus M is −.03375. At time one the displacement difference from velocity Verlet is −2.39187, −2.39190, −2.39190 in units of 10⁻⁵ for steps 1/256, 1/512, 1/1024. This is a noiseless pairwise diagnostic. The [R453](../../round453/observer/report.md) and [R464](../../round464/ambiguity/report.md) adversarial quartics can still defeat single-site identification in their larger classes.

Run sh replay.sh here for [code](check.py) and checks (`results.txt`). The integer Taylor derivatives use factors 80, 80² and 80³. The numerical time evolutions use only internal fields at zero spatial momentum.
