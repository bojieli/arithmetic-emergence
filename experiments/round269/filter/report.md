# Which assumptions select the period-five filter?

The product triangle is the unique normalized convolution with least maximum coordinate radius that cancels the entire nonzero fifth-root grid and has nonnegative spectrum at every real wavevector. No independence of the three displacements is assumed. If it must also preserve nonnegative densities, the same filter uniquely minimizes the leading angularly averaged distortion of long waves among filters of any range.

This is a conditional selection rule. R268 computed four shifted transfers along one axis. Those four tests alone do not require cancellation of all 124 nonzero triples. A positivity condition on the entire exchange also need not hold at each vertex separately.

## Define the assumptions

For a real kernel K on the cubic lattice, let

$$
(Au)_n=\sum_j K_j u_{n-j},\quad
F(q)=\sum_j K_j e^{i j\cdot q},\quad F(0)=1.
$$

The radius used below is the largest absolute value of any displacement coordinate. Self-adjointness means K(j)=K(−j). Density preservation means K(j)≥0 at every site, as seen by applying A to an impulse. Spectral positivity means ⟨u,Au⟩≥0 for all u, equivalent here to F(q)≥0 on the whole torus. This equivalence follows by Fourier transformation and localization of test spectra. The latter condition already includes self-adjointness. Neither notion implies the other. The five-site centered box is density preserving with a negative spectral lobe. The normalized symbol 2−cos q₁ has positive spectrum and negative neighbor coefficients.

Let G be the five angles 2πr/5 modulo 2π. Impose F(g)=0 for g in G³ except the origin. For now extra zeros are allowed.

## Proof of factorization for arbitrary joint convolution weights

Consider the restriction to a line obtained by varying one angle with the other two fixed. A trigonometric polynomial of radius R becomes a polynomial of degree at most 2R on multiplying by exp(iRq). A nonnegative slice has at least double multiplicity at every zero unless identically zero. The line through the origin in any coordinate must have four double zeros and value one at zero. Thus every coordinate radius is at least four. When it equals four, that slice must equal

$$
T(x)=\frac{(1+2\cos x+2\cos 2x)^2}{25}
=\sum_{n=-4}^4 \frac{5-|n|}{25}e^{inx}.
$$

Indeed its eight roots with multiplicity and normalization fix the polynomial.

Now assume all radii are at most four. Fix q₁ at one nonzero fifth angle and q₃ at any fifth angle. As q₂ varies, all five grid values vanish. Ten roots exceed degree eight, so the slice vanishes identically. Now fix q₂ arbitrarily and vary q₃. Again there are five double zeros and the whole slice vanishes. Therefore F vanishes on each plane q₁ in G except the zero angle. Repeat for each coordinate. Every slice in q₁ is now T(q₁) times its value at q₁=0, including identically zero slices. Iterating gives

$$
F(q)=T(q_1)T(q_2)T(q_3).
$$

This proves uniqueness with no restriction on the signs of the position weights. The result happens to preserve densities. The proof also works in any dimension with period p and radius p−1, replacing T by the squared modulus of the normalized p-point sum. Even positivity in open neighborhoods of the nonzero grid points suffices for the first propagation argument. In the next step one first varies the freed coordinate in an open interval near its grid value, then extends by polynomial identity. Positivity only at the points themselves does not suffice.

## An alternative principle using smooth signals

Suppose K is a probability law for the displacement X and has finite second moment. No range bound is imposed. The folded masses of X modulo five have only their constant Fourier coefficient left, so are all 1/125. Spectral positivity makes every cancelled point a stationary point. Self-adjointness gives stationarity at the origin. Inverting the finite Fourier transform of the gradients gives

$$
\mathbb{E}[X_i\mid X\bmod5=r]=0
$$

for each residue vector. In coordinate i with residue a in {0,1,2,3,4}, the product (Xᵢ−a)(Xᵢ−a+5) is nonnegative because Xᵢ belongs to a+5ℤ. Taking conditional expectations gives a second moment at least a(5−a). Averaging over a gives 4 per coordinate, 12 in total. Equality requires Xᵢ to be a or a−5, and when a=0 the conditional mean forces Xᵢ=0. Hence equality puts the entire kernel inside the radius-four cube, where the preceding uniqueness proof applies.

For a unit direction n sampled uniformly on the sphere, the angular average satisfies

$$
\langle 1-F(s n)\rangle = s^2\,\mathbb{E}|X|^2/6 + o(s^2).
$$

The triangle attains the minimum coefficient 2. It also minimizes the worst directional coefficient since it attains the angular lower bound in every direction. This does not assert pointwise optimality at finite momentum. For two equal triangle vertices the leading coefficient of 1−F² is 4. The corresponding single triangle symbol has second-order zeros normal to a single alias plane and higher-order zeros at intersections.

## What changes when the assumptions change?

**Positivity only for the combined response.** With only density preservation and cancellation, the folded distribution is still uniform. Radius two is necessary and sufficient. Each residue then has one representative, making the centered 5³ box B unique. Its square as an operator is the triangle. A pair of adjoint emission and response maps always has nonnegative combined spectrum. Two centered boxes therefore yield one effective triangle and suppress single-plane aliases to second order in the exchange. Two triangles give fourth order there. Choosing the latter calls for an individual vertex requirement.

**Only axial tests.** A single T(q₁) already suffices for shifts along axis one. If these are the only shifts required, the moment inequality on that axis gives minimum trace 4. Equality forces all displacement to lie along that axis, selecting the single-axis triangle. Even testing all three axes with cubic symmetry leaves freedom. Average T(±q₁±q₂±q₃) equally over the eight sign choices. This cubic kernel satisfies both positivities, radius four and all axial tests. At (2π/5,2π/5,0) its value is 1/2. Its mean-square displacement is 12. The mixed grid points are essential to uniqueness.

**Vanishing on the grid versus having exactly those zeros.** The unique radius-four solution has entire planes of zeros. If only the 124 specified points are allowed to vanish, radius four is impossible. A continuous real normalized symbol with no other zeros is positive elsewhere since deleting a finite set from the three-torus leaves it connected. Thus the same lower bound applies even if spectral positivity is omitted. Radius five suffices. Take the centered box and six copies obtained by moving one axial point −2eᵢ to 3eᵢ or the reflected move. Average the seven individual autocorrelations. Each is a probability kernel with nonnegative spectrum. A common zero requires the original box amplitude and all six changes to vanish. The change along i is a phase times (exp(5iqᵢ)−1)/125. Hence the common zeros are exactly the required grid points. All positive mixtures keeping every component work, including many cubic-symmetric mixtures. They cannot factor into three univariate functions because a zero of a product would extend to a plane. Concentrating arbitrarily much weight on the original box also shows that trace 12 remains the infimum, unattained under the isolated-zero restriction.

**Stationary grid zeros or only sampled spectral positivity.** Put D(x)=1+2cos x+2cos 2x, A=D² and H=(2−2cos x)D=2cos 2x−2cos 3x. The following nonfactorized perturbation has radius four and full cubic symmetry.

$$
F_*(x,y,z)=\frac{A(x)A(y)A(z)+\tfrac1{200}\sum_{\rm cyclic} H(x)H(y)A(z)}{5^6}.
$$

The coefficients of A are 5−|j| within range and H has coefficients ±1 only at distances 2 and 3. Consequently every position weight remains positive. The perturbation and its first derivatives vanish at all grid tuples. It preserves the second moments and the axial responses. But at x=2π/5+δ, y=2π/5−δ, z=0 the H product is negative of order δ² while the A product is of order δ⁴. At δ=.005 the value is about −6.58 × 10⁻⁹. On a periodic 20³ or 40³ sampling grid it is nonnegative everywhere. On any alias plane every term vanishes. Away from those planes |D|≥sin(π/8) on both grids by the sine ratio for D. If |H/A|≤M the sum of the three products is at least −M² by minimizing a multilinear polynomial over the cube [−M,M]³ at the corners. Here M=4/sin(π/8) and M²<200. Arbitrarily fine fixed finite grids admit suitably smaller perturbations. Uniqueness uses the continuum symbol, as obtained for a common kernel on a sequence of increasingly fine momentum grids.

**Measuring range differently.** The triangle has maximum Manhattan displacement 12 and maximum squared Euclidean displacement 48. The search in compact.py found one representative per residue within [0,6]³ whose normalized uniform autocorrelation has values 11 and 46 respectively, with maximum coordinate displacement 6 and mean square 8208/625. All grid cancellations and both positivities follow from uniform folding and autocorrelation. The replay checks all differences. Cubic averaging over signed permutations preserves these bounds. Thus the triangle does not minimize these other two maximum-distance criteria. The search establishes a counterexample, with no claim of an optimum.

**Position-dependent averaging.** If translation invariance is relaxed, B diag(w) B for a strictly positive period-five weight field of cell mean one preserves constants and density positivity, is self-adjoint with nonnegative quadratic form, and kills all the grid waves. The radius is four, yet rows generally depend on position. The convolution theorem does not cover this case. Such a change can also spoil commutation with the spatial differences.

## Replay

Run `sh replay.sh` here using Python 3.8+ and a SHA-256 command. No packages, external data or GPU are needed. The integer tests in check.py verify support, folded masses and first moments, the triangle coefficients, a rational one-dimensional rank check and the compact counterexample. Direct trigonometric evaluations check the signed perturbation separately. The proof of joint uniqueness uses polynomial zero counts, independent of finite sampling. No new scattering calculation is claimed.
