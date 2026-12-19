# R977 | Sharp energy cones with transverse variation

**A common sharp speed is compatible with genuine transverse variation. With the original one-offset bonds and the original speed .712768190, that variation has to become sparse.** I get a positive mismatch penalty, a sharp construction attaining the original speed with different words on neighboring lines, and a dense example at .974422906 under a modified rule allowing parallel contributions.

| Model | Transverse variation | Sharp limiting linear energy speed |
|---|---|---:|
| Original one offset, balanced table, isolated reversals on every line | Neighboring lines differ, changed fraction tends to zero | .712768190 |
| Parallel offsets, transverse parity | Every neighbor can differ | .974422906 |
| Parallel offsets, arbitrary transverse motif choices | At least half of neighboring strips differ | .974422906 |

The second and third constructions use the native 125-label arithmetic, original onboard graph, scalar kinetic term and positive table. They **change the spatial bond rule** by averaging several primitive routes. They do not solve the dense one-offset problem at another speed. The first construction keeps one offset but prescribes a common background tour and an increasingly dilute set of departures. These are designed media. No claim is made that the scalar fields generate them autonomously.

Throughout use d=2 or 3 spatial dimensions, b the squared stiffness-table speeds, A=mean b=.9495 and H=1/mean(1/b)=.50803849. The limiting cone statement means the [R949](../../round949/oblique/report.md) bound on energy norm, for every ε>0 and sufficiently small spacing h,

    exterior norm ≤ K exp(−κ[R−(c+ε)t]/h) initial norm

for a half-space launch and distance R in any unit direction. K,κ are uniform in h and time. It does not assert strict support or a nonlinear limiting cone.

## Why dense changes cannot keep the original harmonic speed

Let the original i-bond carry offset pᵢ(x), so its stiffness for label g is b(pᵢ(x)g). Fix a transverse direction j. Let ρ be the fraction of i-bonds whose offset differs one step in direction j, on a periodic cell or under a stationary law. Average the cell energy for unit i load over all labels, with the usual gradient correctors allowed separately on every label. Since right multiplication permutes group elements, completing squares gives

    mean stiffness = H + min mean Σₖ bₖ |Dₖφ − δₖᵢ F|²,
    F = H/bᵢ − 1.

A graph penalty for the neutral mode only increases this minimum. The ij curl annihilates a gradient and has squared norm at most eight. Thus the excess is at least min b times mean |Dⱼ F|² divided by eight. [sparse.py](sparse.py) evaluates all 7750 unequal pairs of offsets with rational arithmetic. The smallest mean squared difference over labels is 1.05165061. Consequently

    neutral directional stiffness ≥ H + .0266199 ρ.

This requires no independence. It also excludes hiding a positive density of offset changes in equal-stiffness ties because the *whole* translated table matters. In a fixed periodic family with a well-defined neutral acoustic slope, or a common effective tensor measured by these cell energies, an exact common speed √H requires vanishing transverse mismatch in every direction. This strengthens the iid-line obstruction in [R974](../../round974/lines/report.md). It does not require the medium to equal one fixed tour globally. Long domains may differ.

## One offset and different words on every adjacent line

Start with the exact R953 balanced production tour q of length 125 on each axis. The code rebuilds it by primitive left steps and compares its table to the stored production file. Let k→∞, m=kᵈ+1 and mh→0, for example h=m⁻². At every site in

    S = { x : Σᵢ kⁱ xᵢ = 0 mod m },       i=0,…,d−1,

replace the next 125 outgoing offsets in each axial direction by the tour read backward from its original first symbol. Thus at phase s the altered sequence reads q(s),q(s−1),…,q(s−124), followed by the original q(s). All joins are signed primitive steps. Each route retains the identical count of every offset. The integer replay checks all phases and labels. Between 78 and 120 of the 125 stiffness values change for each label.

Each line meets S once per m sites because k is coprime to m. Adjacent transverse lines have different cut residues. Distinct sites in S are at least k apart in supremum distance. Indeed, if the coordinate differences all have magnitude below k then the absolute integer sum is ≤kᵈ−1<m. Equality to zero forces successive digits to vanish by reduction modulo k. Thus the modifications occupy a fraction at most 125/m of each axial family. Their physical spacing on a line tends to zero. They are present on every line while becoming locally isolated in lattice coordinates. In particular this is a sparse example, not a densely decorrelated medium.

### Why defect modes cannot beat the speed

Use the skew first-order generator Aₕ of [R949](../../round949/oblique/report.md) in scaled time, storing site velocity, weighted edge gradients and internal differences. Its velocity Vξ is the commutator [ξ·x,Aₕ] in lattice coordinates with edge midpoints. It is uniformly bounded. It suffices to control its expectation on every normalized sequence with residual η=‖(Aₕ+iΩ)z‖→0. This is the sufficient criterion preceding the Plancherel argument of R949. No Bloch hypothesis is needed.

Choose increasingly many disjoint dyadic annuli about all centers of S. Radii R grow to infinity, satisfy R≪k and Rη→0, and annuli at any one radius are disjoint between centers. For example take every fourth dyadic scale between √L and L where L=min(√k,1/√η), treating zero η by omission. Include a unit buffer for operator range. By pigeonhole some scale has total annulus norm o(1). Use a smooth partition χ²+ψ²=1, χ supported inside the unions of balls of radius 2R and equal to one inside radius R. Both have differences O(1/R). Each commutator error on z is o(1/R) because it uses only the chosen annuli. The expectation of Vξ splits into those on χz and ψz up to o(1).

The far component ψz has vanishing residual in the unmodified production medium, so its expectation is at most √H‖ψz‖²+o(1) by R949 and [R953](../../round953/audit/report.md). For the near component use the coordinate ξ·(x−center) separately on each ball, bounded by O(R), assigning it also on a one-step buffer. Its commutator equals Vξ on the component since the balls are disjoint. The absolute expectation is bounded by O(R)(η+o(1/R))=o(1). This excludes a hidden aggregate current even for states concentrated entirely at the altered sites. It covers static edge modes and all directions. The resulting uniform approximate-eigenstate bound implies the stated exponential estimate by the time-average and weighted iteration in R949.

For a matching lower test use a smooth compact neutral continuum pulse u at speed √H as in [R962](../../round962/rotor/report.md). Use the unmodified tour's bounded displacement corrector hΣχᵢ∂ᵢu and its time derivative. Use auxiliary edge flux H∂ᵢu at the bond midpoint divided by the **actual** √bᵢ to form the energy variable. The divergence retains the smooth coefficient everywhere. Edge mismatch and its time derivative are O(h) pointwise away from defects and O(1) on them. On every fixed support their physical norm is O(h+√(125/m+125h)) by counting altered intervals on each line. The graph term is O(h) on the corrected neutral displacement. Hence exact compatible initial gradients differ from the auxiliary ones by o(1), and residual energy integration gives o(1) error for fixed time. A broad transverse cutoff gives a positive energy fraction at any speed below √H in the desired direction. Therefore the uniform cap is sharp.

## Dense construction using parallel contributions

Here each link has 125m equal-weight positive contributions comparing the same label, with each assigned a native offset. This is equivalent to using their mean stiffness. First take m copies of every offset. On a transverse slice of sign +, add one copy of the five X-orbit offsets starting at identity, removing one copy of each member of the X orbit starting at the central element (0,0,1). On a negative slice swap the roles. Along each line every route takes a primitive left X step at every position. Both orbit multiplicities are invariant under X. Thus the effective stiffness for each axis and label is

    bᵢ(x,g) = A + α_g σᵢ(x),    σᵢ independent of xᵢ,
    .00166/m ≤ |α_g| ≤ .03578/m.

The code verifies both numbers and all route multiplicities. The onboard M is unchanged. Signs are balanced transversely, so the total route histogram remains native. In the parity example take m=1 and σᵢ=(-1) to the power Σⱼ≠ᵢ xⱼ. In the disordered version take m=2 in 2D or m=3 in 3D. Choose j=i+1 cyclically. Partition coordinate j into groups of four. In each group use either (+,−,−,+) or its negative for σᵢ. The choice may vary arbitrarily with the group and all coordinates other than i,j. No common transverse sequence is required. One may randomize these choices independently. Along coordinate i the net coefficient is constant even though each constituent offset moves. Thus longitudinal variation of the *net* coefficient has been traded for an exactly divergence-free constant-gradient flux.

### Proof of the all-frequency bound

Write Lᵢ=Dᵢ*Dᵢ for the unweighted positive lattice Laplacian, L₀=Σ Lᵢ, and β=max |α_g|. Since each coefficient is independent of its own coordinate, the spatial operator is L=Σ bᵢ Lᵢ. The Lᵢ commute, hence Σ‖Lᵢu‖²≤‖L₀u‖². In particular

    (A−2β) ‖L₀u‖ ≤ ‖Lu‖,
    (A−β) ⟨u,L₀u⟩ ≤ ⟨u,Lu⟩.

At positive scaled frequency bounded away from zero an approximate eigenstate gives ‖u‖→1, (L−Ω²)u=o(1), and directional energies Eᵢ=⟨u,bᵢ Lᵢu⟩/Ω² summing to 1+o(1), by the first-order reduction of R949. The onboard term in scaled time is O(h). Cauchy applied to the imaginary current using the endpoint average and difference gives

    |⟨Vᵢ⟩|² ≤ Eᵢ ( A + ⟨u,α σᵢu⟩ − Ω² Eᵢ/4 ) + o(1).

Indeed the squared weighted endpoint average is the average of the two squared endpoint norms minus one quarter of the squared weighted difference. The first term simplifies exactly because bᵢ is constant along the link direction. The negative term supplies a usable all-frequency margin.

For parity, multiplication by σᵢ conjugates Lⱼ into 4I−Lⱼ for any transverse j. Hence the absolute contrast term is at most β‖u‖‖Lⱼu‖/2 ≤ β Ω²/[2(A−2β)] + o(1). This coefficient is .02038 or less.

For the arbitrary four-site choices, σᵢ=Lⱼφᵢ with ‖φᵢ‖∞≤1. Use (0,−1,−1,0) or its negative group by group. Summation by parts twice and the product identity for Lⱼ|u|² give

    |⟨u,α σᵢu⟩| ≤ 2β (‖u‖‖L₀u‖ + ⟨u,L₀u⟩)
                   ≤ 2β [1/(A−2β)+1/(A−β)] Ω² + o(1).

The coefficients are at most .07757 in 2D and .05122 in 3D. All cases are strictly below 1/(4d). Summing the squared current bounds and using Σ Eᵢ²≥(Σ Eᵢ)²/d leaves at most A+o(1).

At Ω→0, velocity gradients tend to zero even for arbitrary edge data. All contrast terms on the velocity vanish by the bounded second-difference representation, or by the parity identity. In the first-order current one can use twice the velocity instead of the endpoint sum, with o(1) error. Therefore Σ |⟨Vᵢ⟩|² ≤ 4A‖v‖² Σ‖eᵢ‖²+o(1) ≤ A+o(1). This avoids dividing by Ω. Again the R949 weighted iteration proves the uniform cap.

### Why the arithmetic speed is attained

For periodic choices the affine gradient already produces divergence-free flux and hence the exact stiffness A in every direction on every label. For nonperiodic choices one can verify a wave directly. Put U=u identically across labels, with u a smooth neutral continuum pulse at speed √A. For each i choose a bounded primitive pᵢ of σᵢ in transverse direction j with backward difference σᵢ. Such a primitive exists by the four-site zero sum or parity, and is independent of xᵢ. Add to smooth flux A∇u a discrete curl with components

    i : Dⱼ⁻(h α pᵢ ∂ᵢu),     j : −Dᵢ⁻(h α pᵢ ∂ᵢu),

where D⁻ is a backward difference divided by h. Summing these curls over i leaves the divergence unchanged. The i component adds α σᵢ∂ᵢu+O(h), and the j component is O(h) because pᵢ is independent of i. Thus the auxiliary flux divided by √b differs from the true weighted gradient by O(h), also after a time derivative. Energy integration gives the matching smooth-pulse lower bound uniformly over sign choices. The same proof covers independent label components of the continuum linear system with onboard M retained, by including their continuum graph equation.

## Replay

Run `sh replay.sh` with the local R408 Python environment. [sparse.py](sparse.py) checks the original production input, all altered phases and the rational obstruction. [dense.py](dense.py) checks multiplicities and rational inequalities, then diagonalizes example disordered cells of side eight. The largest sampled speed at phases (.125,.25) in 2D is .97432 and at (.08333,.16667,.25) in 3D it is .97433. These checks set h²M=0 in the scaled operator and use the largest contrast label. They do not substitute for the all-state proof. Sparse output (`sparse.txt`) and dense output (`dense.txt`).
