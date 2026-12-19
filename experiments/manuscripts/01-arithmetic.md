# Identifying a finite arithmetic group from unordered local responses

## Abstract

Can an observer infer the multiplication law underlying a cell of coupled real oscillators? We study cells with 125 or 625 sites and a regular permutation symmetry. The reference systems use the Heisenberg group over the field of five elements, alone or with a cyclic factor of order five. An Abelian convolution reproduces their spectra. A second construction on a group of exponent 25 also reproduces every coupling strength from two inputs in the lightest positive band. Nevertheless, one unordered row of a spectral projector identifies the reference group on 125 sites. Two independently ordered rows suffice on 625 sites. We outline the representation argument and finite searches, give absolute error tolerances, and describe a six-impulse measurement with certified finite precision. In exact data, inverse symmetry and two projector moments recover up to five arbitrary missing entries per row. A blinded simulation evaluates sparser observations against named alternatives. Its success depends on the noise, coverage and candidate set. The results identify an abstract group conditional on regular symmetry and specified measurement assumptions. They leave the physical origin of that symmetry open.

## 1. The inverse question

Let a cell have one real field value at each of N sites. A group acts **regularly** if exactly one group element carries any specified site to any other. Choosing a source o then identifies the sites with group elements, with o as identity. Assume that the real symmetric squared-frequency matrix M commutes with the action. In group coordinates it is a convolution. The observer knows N but need not know the multiplication table, site coordinates or group action.

Write H for triples over the field of five elements with product

    (x,y,z)(x′,y′,z′) = (x+x′, y+y′, z+z′+xy′).

The reference group is H at N=125 and H × C₅ at N=625, with extra coordinate w. Let X, Y and W increment the corresponding generators by right multiplication. The reference M is the graph Laplacian divided by eight, using these generators and their inverses, omitting W on H. Explicitly, each incident generator s contributes (f(g)−f(gs))/8 to (Mf)(g). Its kernel consists of constants. Alternative operators may have signed couplings. We assume a simple constant zero mode and positive spectrum on its orthogonal complement.

For the jth distinct positive level, let Pⱼ be its orthogonal projector, rⱼ its rank, and define

    Kⱼ(g) = N Pⱼ(o,g),       Bⱼ(g) = Kⱼ(g)/rⱼ.

Regularity fixes every diagonal entry of Pⱼ at rⱼ/N, so Bⱼ(o)=1 and |Bⱼ(g)|≤1. A histogram here means the entire multiset, with multiplicities and no binning. Distance between equal-length histograms is the largest absolute difference after sorting. In one dimension sorted pairing minimizes that maximum by uncrossing.

The reference bins can be computed without choosing eigenvectors. Let L=8M and form the first monic dependence p among eₒ,L eₒ,L² eₒ,… . It annihilates every basis vector by transitivity. For each root λ, polynomial division gives the projector column [p(L)/(L−λ)] eₒ / p′(λ), with the quotient formed symbolically before evaluation. The integer construction in R616 and interval evaluation in R638 yield 18 distinct first-row values at either size and 48 second-row values at 625.

**Identification statement.** Suppose the measured bands of an admissible alternative have the indicated ranks. If its exact rows lie within the following distances of the reference rows, its regular group is isomorphic to the reference group.

| Sites | Rank 10, B₁ | Rank 16, B₂ | Group |
|---:|---:|---:|---|
| 125 | .002 | unused | H |
| 625 | .002 | .000625 | H × C₅ |

The rows at 625 may be permuted independently. These are bounds between models. When both models fit the same observations, add their error budgets before comparing to the table. No conclusions about groups far from the reference follow from these local separation bounds. Sections 2–4 explain the obstruction and the proof. The computational arguments are documented in [R614](../round614/uniqueness/report.md), [R616](../round616/audit/report.md), [R627](../round627/robust/report.md) and the [independent audit](../round638/audit/report.md).

## 2. Why spectra and some nonlinear measurements fail

On the Abelian group C₅³ or C₅⁴, assign the reference eigenvalues to Fourier characters in conjugate pairs. The [explicit assignment](../round600/abelian/bands.py) preserves the action on fields independent of z. Inverse Fourier transformation gives a real positive semidefinite convolution with the same spectrum. Thus even exact knowledge of all normal frequencies leaves the group undetermined.

The pointwise nonlinear law studied below couples bands by products of waves. One invariant strength is

    Tᵢⱼₖ = (1/N) Σ_g Kᵢ(g) Kⱼ(g) Kₖ(g).

For an Abelian convolution each K is a sum of characters, so orthogonality counts triples with trivial product. The reference T₁₁₂ is approximately 51.540159, excluding every such Abelian alternative. [R600](../round600/abelian/report.md) gives interval checks and a force measurement. It is tempting to infer H from this discrepancy. A different non-Abelian group defeats that inference.

Represent x by integers 0 through 4. Add the carry floor((x+x′)/5) to the central coordinate in the product defining H. Associativity follows from the identity for successive carries in integer addition. Now X⁵ is a nontrivial central generator. This group has exponent 25, whereas every nonidentity element of H has order five. Either construction extends by an independent W cycle.

On central Fourier charge c, represented by −2 through 2, multiply a field by exp(2πicx/25). Opposite charges give conjugate multipliers, defining a real orthogonal transformation U. The phase acquired on crossing x=5 offsets the extra central translation in the carry law. Conjugating M by U therefore yields a convolution for that law. The remaining translation phase is constant on each charge space and commutes with M. U preserves constants and the spectrum.

For charges c,d with |c+d|≤2, multiplication intertwines exactly under U because the representative of the sum needs no reduction. The first band has charges ±1. Consequently all products of two first-band inputs, including their projections onto every output band, agree after orthogonal identification. All T₁₁ⱼ coincide. Charge one plus charge two does wrap, and T₁₂₂ changes from 30.468466 to 18.765769 in this example. The [carry calculation](../round614/uniqueness/test.py) checks the translation symmetry and product strengths. This single mixed strength has no general exclusion proof here.

## 3. Identifying the 125-site quotient

We sketch the proof with the finite margins retained. For a group of order a power of five, irreducible complex degrees are powers of five. Nontrivial irreducibles occur in conjugate pairs in a real representation. Indeed a nontrivial irreducible image has a central scalar of odd order different from one, which distinguishes it from its conjugate. Rank ten consequently permits five pairs of linear characters or one five-dimensional representation and its conjugate.

For linear characters each normalized sample is the average of five cosines. On order-five elements of the joint image, testing the sample and its square against the allowed bins leaves only the identity or five equal nontrivial cosines. Each character is therefore faithful on the joint image, since a nontrivial kernel contains an order-five element. The image is cyclic, of order at least 125 by counting samples near one. Orient the characters by conjugation so their values agree on the fifth power of an order-25 element. Their exponents thereupon have the form j+5k modulo 25 with fixed nonzero j modulo five. Enumerating the multisets of five k values and the translates by the order-five subgroup forces some discrepancy above .01003. This exceeds .002.

In the remaining case each entry is the real part of q(g)=⟨v,ρ(g)v⟩ for a unit vector v in the five-dimensional representation. At 125 only the identity has overlap near one, giving faithfulness. At 625 five elements have overlap at least .998. Their displacements of v are at most √.004. Products have overlap at least .992 and remain in the same set by the gap to the next bin. They form a subgroup D.

The step from near invariance to a kernel needs care. If ρ were faithful at 625, an element central modulo the center but noncentral would have a nontrivial scalar commutator, necessarily a fifth root by the determinant. Its five eigenlines are cyclically permuted. Averaging over D places v within .04 of its projection onto the fixed space. If D acts diagonally, its generator has fifth-root exponents of degree at most two on the five lines, since three successive commutators with a shift vanish. At most two lines are fixed. At least two shifts take the fixed lines off themselves. Their cosets force at least 250 overlaps of modulus below .10, with only 180 available. If D cycles the lines, its fixed vector is flat in a suitable basis. Quadratic phase sums give translate overlaps of modulus 0, 1/√5 or 1 for this vector. The perturbation bound .0832 cannot reach the modulus near .741612 required by the central-orbit test below. Thus D is the kernel. It is central since conjugation acts through a group of order four. Sorting removes the fivefold repetition and reduces the first row to order 125.

There are two non-Abelian groups of order 125. Their centers have order five and their central quotients are elementary Abelian. Fifth powers give a linear map from quotient to center. A zero map gives H, a nonzero map gives the carry presentation after a generator choice. To exclude the latter put ζ=exp(2πi/5). Every central coset produces five values Re(qζʲ). Starting at a,b they follow the recurrence

    a, b, cb−a, −c(a+b), ca−b,       c=(√5−1)/2.

Testing pairs of reference bins with propagated slack .00525 leaves rotations of six signed cosine patterns with representatives 1, .74161200, .42133153, −.48121479, .14063069 and .03700989. The five projections bound the complex error by .00212 including rounding.

Choose a diagonal order-five generator y and a cyclic shift x multiplied by η, where η⁵ is a nontrivial fifth root. Inverse Fourier transformation of q(yᵇ) and q(xyᵇ) gives

    pⱼ=|vⱼ|²,       Rⱼ=η vⱼ conjugate(vⱼ₊₁),
    |Rⱼ|²=pⱼ pⱼ₊₁,       ∏Rⱼ=η⁵ ∏pⱼ.

The [independent search](../round638/audit/groups.py) uses coset multiplicities and Parseval pruning. Of 6,087,500 assignments tested, 30 satisfy the magnitude bounds. Every computed modulus is at least .012 and each product lies within .01 radians of the positive real axis. Allowing for all five errors gives .01+5 arcsin(.00212/.012)<.90 radians, below 2π/5. No nontrivial twist survives.

## 4. Does the last factor split?

At 625, carrying into W instead of z preserves the entire first projector because the first band is independent of W. The remaining task is to distinguish a direct product from a nonsplit central extension. Work in K₂ units with error .01. If a,b count the two types of nontrivial conjugate frequency pairs on D, the two nonidentity values on D are

    16 − 5(a+b)/2 ± (a−b)√5/2.

This follows by taking the trace of a central translation on the band. Only totals a+b of 0, 1, 5 or 6 fit the histogram. Zero repeats the isolated maximum. Linear characters alone would also repeat that maximum on the commutator. The band thus has one nonlinear conjugate pair and three linear pairs.

At total five the linear pairs descend to H. Each of the five D cosets over the commutator of H has values oscillating about 6. Testing the recurrence about 6 on bins below 14 misses by at least .06230, exceeding the propagated tolerance .02619. Each coset needs a high bin, but only three are available.

At totals one and six a unique linear pair detects D. A character of order five splits the extension by its kernel. Otherwise some element takes character value exp(2πi/25). Across its D coset the pair contributes 2cos(2π(1/25+j/5)) in suitable order. At total one the rest is constant, and matching differences misses by at least .08412. At total six the derived subgroup intersects D trivially and maps isomorphically to the commutator of H. It is central of order five and the nonlinear pair detects it. Along its cosets the five samples oscillate about the preceding cosine contribution plus a sum from two quotient character pairs. Enumerating these sums and applying the recurrence misses by at least .03294. Both discrepancies exceed the corresponding error allowances. [R627](../round627/robust/second.py) supplies the finite checks without pairing the rows.

## 5. Measuring the rows with finite precision

Consider a spatially uniform cell with unit inertia and componentwise multiplication ⊙ obeying

    X″ = −X ⊙ M(X⊙X)/2,       X(0)=1,       X′(0)=a eₒ.

Linearizing at the constant vacuum, the unit velocity response at detector i is

    t/N + Σⱼ Pⱼ(i,o) sin(ωⱼt)/ωⱼ,

where ωⱼ² are the positive eigenvalues. The ramp from the constant mode provides a common calibration. Dividing a band coefficient by the ramp coefficient cancels stable source and detector gains. The maximum ratio across sites equals the rank in ideal data by projector Cauchy–Schwarz and attainment at the source.

[R628](../round628/response/report.md) and [R638](../round638/audit/report.md) bound the finite-amplitude experiment. Reset six times, taking a=±αj×10⁻⁶ for j=1,2,3. The unknown α and each fixed detector gain belong to [.75,1.25]. Sample baseline-subtracted displacement at times 0,2,…,160. Assume total absolute error at most 25×10⁻⁶/2²³ per reading on range ±25×10⁻⁶. Require every positive angular frequency to lie within 10⁻⁶ of a reference positive frequency. Several levels may share a window. The relevant projectors then sum over each window.

Form centered differences divided by nominal pulse magnitudes and combine with weights 3/2, −3/5, 1/10 to cancel the next two amplitude corrections. A complex-amplitude trajectory bound on radius 5×10⁻⁵ controls the remaining series by Cauchy estimates and checks clipping separately. Temporal filters suppress the first frequency derivative at each reference frequency. Integer filter weights and outward intervals bound leakage and joint sample error in the ramp ratios. The unnormalized maximum error is below .087, allowing rank recovery by rounding. The following bounds already add the errors of two compatible models.

| Sites | B₁ error | B₂ error |
|---:|---:|---:|
|125|.00012467|unused|
|625|.00066510|.00053833|

Thus if the reference is compatible, the group follows under these controls. The frequency envelope, stable gains, impulse ratios, reset and separation of detector channels are external assumptions. A finite trace cannot itself exclude aliases outside the windows.

## 6. Detector loss and blinded discrimination

For exact data, remove the known source entry 1. All remaining multiplicities are even because symmetry pairs g with its inverse and the group has odd order. Add one copy of each value with odd observed multiplicity. With at most five missing entries, at most two pairs remain unknown. Include the source again. The full row has sum zero by orthogonality to constants and sum of squares N/r by idempotence. Let s,q be half the deficits of these moments. One missing pair has value s. Two have values (s±√(2q−s²))/2. Hence five arbitrary erasures per row are recoverable independently. At six losses the two moments alone can leave a continuum of triples. This observation does not construct another group.

For one missing nonsource detector trace, fixed across resets, the [R1084 certificate](../round1084/loss/report.md) retains the 23-bit guarantee. Reference bin separations exceed .006 and .0019 respectively, more than twice the joint errors above. Each retained alternative value matches a unique reference bin. Inverse partners have identical values, so the sole unmatched partner restores the odd bin within the same tolerance. The source remains available for rank inference. Exact recovery of five losses by moments does not automatically inherit this noise budget.

[R1083](../round1083/robust/report.md) separately tested a finite library on 78,000 simulated observations. We froze the templates, generation, decision rule and decoder before drawing a seed. A separate process received shuffled rows without truth labels. Decisions were hashed before decoding. The library contained the reference, Abelian and central carry constructions, an optimized carry competitor and, at 625, a W carry. Held-out controls doubled a carry or rotated a first-band vector on the reference group.

Each row retained the source plus randomly selected sites without replacement. Masks were independent between bands. Errors were independent uniform draws within ±e in normalized projector units. A template qualified if each reading matched a distinct entry within e. The decoder reported ambiguity when both reference and rivals qualified and abstained when none did.

With 14 readings per row and e=.00025, all 1,800 in-library trials gave unique correct identifications and all 800 held-out trials produced abstentions. Under adversarial erasures, guaranteeing discrimination against these rivals required 30 readings at 125 and 126 at 625, by maximum matching within 2e. At e=.005 with 14 readings, 118 of 200 native 625-site trials were ambiguous. Across the entire grid four unseen carries were accepted as reference alone, while 930 same-group rotations qualified solely for rivals. These outcomes distinguish recognition of a particular operator from identification of its group.

## 7. Can we identify the interactions while a clock is running?

The [moving packet](../round1202/edgeclock/report.md) occupies a five-component subspace of the 125-label system. Its unperturbed motion is insensitive to some connections. We therefore asked a different experimental question. If we can reset the clock to the same state and perturb its internal channels at one spatial point, can we identify all the connections there?

In the [local intervention experiment](../round1204/probe/report.md), add $tb$ to the field at that point, leaving velocities and bond variables unchanged. The acceleration is cubic in the offset parameter $t$. With the graph Laplacian divided by eight denoted by $M$ and grid spacing $h$, its cubic coefficient is

$$
C_3=-F b M(b^2)/2,\qquad F=1+2/h^4.
$$

Each incident spatial bond contributes one inverse fourth power of the spacing. The four offsets $-2a,-a,a,2a$ with weights $(-1,2,-2,1)/(12a^3)$ eliminate all lower powers, including the dependence on the unknown clock state.

Number the scrambled channels from 1 to 125. In trial family $k=1,2,3,4$ set $p_i=i^k\bmod 127$ and $b_i=\sqrt{1+p_i/127}$. Assuming four equally weighted neighbors,

$$
\sum_{j\sim i}p_j=16\cdot127\,C_{3,i}/(F b_i)+4p_i.
$$

Rounding and reducing modulo 127 yields four power sums. Newton's identities give the monic quartic whose roots are the four neighbor IDs. The recovered graph supplies the spectral projector for the earlier identification argument under its stated assumptions.

At time 30 we used 16 interventions at a single site near the center of the resting or moving packet. With five forward position readings per intervention, each arm recovered all 250 edges for all 20 noise patterns at absolute position error $10^{-10}$ and for none at $10^{-9}$. The same patterns were used across arms. This procedure requires a known force law, persistent channel identities and repeatable interventions larger than the clock signal. The observer uses arithmetic to decode the data. The result concerns the particular group encoded by the interactions.

A [second protocol](../round1205/snapshot/protocol.md) takes one 125-channel reading per intervention after a delay $d$. The same weights cancel the initial positions, velocities and the time derivative of acceleration. Each depends at most quadratically on the offset. Multiplying the weighted reading by $2/d^2$ estimates $C_3$ with bias of order $d^2$. Shorter delays amplify readout noise. At $d=.01$, all eight permutations with twenty uniform noise patterns each recovered every edge (`../round1205/snapshot/results.log`) at error bounded by $10^{-9}$ in each arm. At $d=.02$ even noiseless readings failed on all eight permutations. This reduces the number of readings per reset. It still requires all sixteen resets.

### Two simultaneous clocks and the graph measurement

A [joint test](../round1226/joint/report.md) includes a mode sensitive to the order of the generators. Both clocks respond to a traveling change of the common field. At time 240 they record offsets of 9.012792 and 9.012817 units from laboratory time for the positive pulse. We saved copies at times 128 and 240 and lifted the reduced state to all 125 labels before applying the offsets. At grid spacing .25 and delay .005, all 250 edges were recovered for four channel permutations with 20 noise patterns each at absolute error bounded by $3\times10^{-9}$. The same trials succeeded on the negative pulse and unperturbed reference. The noise patterns were shared across states. Interventions can overwhelm the original oscillations. These tests use reset copies.

The [commuting control](../round1223/combined/report.md) also gives accurate calibrated time readings at small amplitude despite a substantially different spectrum. The graph-sensitive observation is the response to independently varied internal inputs.

## 8. Scope and reproducibility

The argument assumes the regular scalar structure it exploits. It neither derives that structure from dynamics nor recovers a unique interaction, site labeling or internal measurement apparatus. The sparse trials start with projector errors and provide no general replacement for the finite-precision proof.

Run the shell replay scripts in [R600](../round600/abelian/replay.sh), [R614](../round614/uniqueness/replay.sh), [R616](../round616/audit/replay.sh), [R627](../round627/robust/replay.sh), [R638](../round638/audit/replay.sh) and [R1084](../round1084/loss/replay.sh) from their respective directories. The earlier scripts use the repository Python environment under round408/clocks with NumPy and SciPy. The audit scripts use uv with SymPy, NumPy and python-flint. For [R1083](../round1083/robust/protocol.md), run `bash replay.sh 2971975413101434034` in its directory. The decoded counts (`../round1083/robust/outcomes.csv`) and decision hashes (`../round1083/robust/decisions.sha256`) allow comparison without refitting. Bytewise reproduction of the frozen arrays depends on numerical libraries.
