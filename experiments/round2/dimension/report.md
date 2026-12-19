# Does dimension three survive a change in memory?

**Result.** In the three-lamp example every fixed finite winding memory and finite positive seam cost preserves asymptotic volume dimension three. Making a rotation leave an unbounded distinguishable record changes it to four. Large costs can hide the difference on every preselected finite length range. This is a test of the metric and the equivalence of histories. It does not determine physical space or a spectral dimension.

## Two operations and one altered relation

Let a state be $(v,j)$ with three signed integer lamp values v, and j an integer rotor position, optionally reduced modulo $3P$. Edit A increments lamp $j\bmod3$ at cost 1. Rotation R advances j at cost 1 except from residue 2 to 0, where it costs L. Inverse actions undo each step at its forward cost. Start at the zero state. This is a weighted action graph, not a homogeneous word metric when L differs from one. The examples use integer $L\ge1$.

The action of R on the edit labels always has period three. In the full state, $R^3$ is central with order P or infinite. P = 1 recovers the original state identification. Changing P changes what counts as the same state. No new elementary action is added. Changing L is a separate kinetic intervention.

## Exact counting method

Let c(S,j) be the cheapest rotor route from 0 to j visiting all residues of the lamp support S. Word cost is precisely $\|v\|_1+c(S,j)$, since every edit must occur on a visited site and all required edits can be made on first visits. For $s=|S|$ the contribution to the radius r ball is

$$
2^s {r-c(S,j)\choose s},
$$

interpreted as zero if $r-c<s$. This follows from choosing signs and positive magnitudes with bounded sum. Sum over supports and endpoints.

Put $D=L+2$. For $j=3n+h$ with $h\in\{0,1,2\}$, the cost from zero on the lifted line is $|nD+h|$. On the finite cycle with $0\le j<3P$ minimize over j and $j-3P$. Except at 0 and the two neighbors of 0, every simple route visits all three residues. Thus for ordinary endpoints at distance d sum over all supports at once using

$$
B_3(r-d)=(4u^3+6u^2+8u+3)/3,\qquad u=r-d\ge0,
$$

and zero otherwise. For the three exceptional endpoints compute shortest routes via a rotor and visited-residue bit mask, then minimize over supersets. A complete circuit and one extra step, or an excursion on one side, suffices for these short endpoints. On the lifted line a route visiting all residues from 0 and ending at −1 costs at most L+2 via 1. For endpoint 0 visit 1 and 2 and return, cost 4. The search cutoff L+3 covers all three cases. The direct check independently runs weighted shortest paths on all actual lamp states through radius 11 for four costs and four periods. All 192 small-ball counts matched.

## Asymptotic proof

At fixed finite P and L, every endpoint has bounded additional travel cost, so all $3P$ endpoints contribute the same leading term $4r^3/3$. Hence $V(r)=4Pr^3+O_{P,L}(r^2)$. More generally, bounding every edge weight above and below by positive constants sandwiches volume between constant rescalings of the unweighted counts, preserving the logarithmic growth exponent. This comparison alone does not guarantee convergence of a local doubling exponent for arbitrary weights.

For infinite P, sum the three residue classes at positions $nD+h$ on the line. Replacing each grid sum by its integral divided by D costs $O_L(r^3)$ by monotonicity on both half-lines. Lower-order lamp terms summed over $O_L(r)$ endpoints cost the same or less. Thus

$$
V(r)=\frac{3}{D}\int_{-r}^r\frac43(r-|x|)^3dx+O_L(r^3)
=\frac{2r^4}{L+2}+O_L(r^3).
$$

Finite periods approximate the infinite lift exactly when $2r<PD$, since paths to two distinct lifts of one endpoint would otherwise give a winding of cost at least PD. For $r<L$ no route crosses the seam at all, so *every* period gives the same ball. This also clarifies why the asymptotic limit at fixed P differs from taking P to infinity first.

## Resolution experiment

Each column tests $\log_2(V(2r)/V(r))$ for the indicated radius. All volumes are exact integers. The displayed exponents are rounded.

|L|P|32|512|1,024|4,096|65,536|
|---:|---:|---:|---:|---:|---:|---:|
|1|1|3.1223|3.0077|3.0039|3.0010|3.0001|
|63|1|3.1703|3.0106|3.0053|3.0013|3.0001|
|63|64|3.1703|3.9854|3.9957|3.5517|3.0345|
|63|∞|3.1703|3.9854|3.9957|3.9995|4.0000|
|1,023|∞|3.1703|3.0106|3.3276|3.9357|3.9997|

For L = 1,023 the doubled radius at 512 already crosses the seam. Its exponent still rounds to 3.0106. The exact equality guarantee applies only below the seam threshold. A full period of P = 64 at L = 63 has cost 4,160, explaining why the finite and unbounded exponents agree through the window from 1,024 to 2,048. The finite system returns toward three at longer scales. These are sensitivity examples, not fitted scaling laws.

**Decisive intervention.** Hold all lamp values fixed, rotate three times, and ask whether the new state is distinguishable. Repeat to search for an independent winding period. A recurrence at P rules out the infinite lift if exact state identification is available. Failure to recur during finite observation gives only a lower bound. The model preserves three under cost perturbations and arbitrary fixed finite central extensions, but it does not select the number of independent unbounded records.

Run python3 run.py in this directory. It writes results.json with direct-check count, exact volumes, local growth exponents and equality flags against P = 1 at the same radius and cost.
