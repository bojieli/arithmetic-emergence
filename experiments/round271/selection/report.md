# Every nonzero reciprocal-cell transfer is physically active

**One charged band already excites all 124 nonzero triples.** The R268 spatial correction leaves a strictly positive increase in every shifted exchange term under a common transverse boost of the elastic swap below. No other shifted term cancels it. For a fixed real scalar convolution applied to every component at both vertices, passing this family of corrected frame tests requires a zero at every nonzero fifth-root triple.

This is a necessity result in a specified one-transfer model. It does not imply that an observer must use this interaction, that the external labels are elementary particles, or that a full scattering amplitude has the same defect.

## Exact cell witness

Use the R250 five-counter model with harmonic r=2. At zero cell momentum the short transverse adjacency acts by

    (Av)ⱼ = vⱼ₋₁+vⱼ₊₁+2cos(4πj/5)vⱼ,      j mod 5.

Let t=(√5−1)/4 and vⱼ=t+(1−t)δⱼ₀. Substitution gives Av=(2+2t)v. Positivity of v and connectivity after adding a positive diagonal constant identify the largest eigenvalue. The lowest short Laplacian gap is g=2−2t=(5−√5)/2 and the squared cell norm N=1+4t². Changing the Y center by 2πa/5 sends vⱼ to vⱼ₊ₐ′ with a′=3a mod 5 because 2·3=1 mod 5. It leaves the eigenvalue unchanged.

Set ζ=exp(2πi/5). A product with the unshifted conjugate cell has X harmonic m

    Fₘₐ = Σⱼ vⱼ₊ₐ′ vⱼ ζ^(−mj) / N
         = [5t²δₘ₀ + t(1−t)(1+ζ^(ma′)) + (1−t)²δₐ₀] / N.

For m and a both nonzero, 1+ζ^(ma′) never vanishes because five is odd. On either axis all terms are nonnegative and at least one is positive. The smallest magnitude is (3−√5)/8 = .0954915028. These are coherent sums over five harmonic pairs. The argument rules out internal cancellation before the two vertices are contracted. A separate numerical check in the lowest r=1 band found a positive minimum .0370098901.

## Elastic swap

Use h=.2ε, H=4h, κ=.20890894205034952, D=f(0)/.32 and c²=D(1+κ), with f the R263 polynomial. Scale physical momenta by c so smooth dispersion has unit limiting speed. Write μⱼ²=4Dκ sin²(πj/5). For fixed Q>0 choose the incoming spatial phase triples

    p  = ( hQ/(2c), 2πa/5,  2πb/5 + hP/c),
    p′ = (−hQ/(2c),      0, −2πb/5 + hP/c).

Swap the two outgoing labels. Energy and momentum are conserved exactly at finite ε, including for P≠0 where the individual frequencies can differ. Both carriers have the same limiting rest mass squared M²=Dκg+μ_b². A W boost of speed fraction β corresponds to P=β√[(M²+Q²/4)/(1−β²)]. The amplitude is a specified transfer between ordered external legs. For indistinguishable waves this kinematic swap alone does not define a measurable scattering cross section.

Use the first leg paired with its outgoing conjugate. The second vertex is the reverse transfer. Including the X cell harmonics, the spatial transfer is

    (2πm/5+hQ/c, 2πa/5, 4πb/5).

The map (m,a,b)↦(m,a,2b mod 5) is bijective. There are 25 swap preparations for each P, each with five X transfers. The calculation does not require a single pair of modes to have 125 transfer peaks.

## Taking the limit of the stress

The staggered spatial covector is dᵢ=2sin(δᵢ/2)/h at spatial transfer δ. In canonical components divide each spatial stress index by √Gᵢ with

    Gᵢ = f(λ)/8 · [κε²+(1+κ−κε²)(1+2cos δᵢ+2cos 2δᵢ)²],

where λ is the neutral transfer Laplacian. Write Kᵢ=√Gᵢ dᵢ. The time transfer d₀ tends to zero because both limiting frequencies are E=√(M²+Q²/4+P²). Thus the limiting propagator denominator is

    L=|K|²=Q²+μₘ²+μₐ²+μ₂ᵦ² > 0.

The raw R250 spatial current is the path-average of divided differences of 4sin²(θ/2)/H². In this swap the X and Y endpoint eigenvalues agree separately by reflection and periodicity. Their current entries vanish, using the derivative at a coincident Y center. When b≠0 the W unit-link eigenvalue changes by O(ε³), the fifth-link eigenvalue is unchanged, and division by a staggered W transfer of order 1/ε gives a current of order ε². Dividing by √G_w of order ε still gives zero in the limit. When b=0 the W derivative instead gives a limiting canonical current 2P. The first R250 improvement has spatial entries proportional to d₀ or d₀² multiplying divided differences of the features. After canonical conversion these terms vanish since d₀→0 and the feature differences divided by H and the relevant canonical transfer are bounded, with smooth derivatives used at zero transfer.

The temporal square gives E². Its first improvement subtracts one quarter of the squared feature difference divided by H². The X fifth links contribute Q². The Y features and short transverse eigenvalue are equal at both endpoints. The W unit features contain exp(±2πib/5) at the two centers, so their squared difference contributes μ₂ᵦ², even though the two W eigenvalues agree at leading order. Define

    B=M²−μ₂ᵦ²/4 = Dκ[g+4sin⁴(πb/5)] > 0.

Before the second correction the canonical stress, with its common factor Fₘₐ removed, has temporal entry ρ=B+P². For b≠0 all other entries vanish in the limit. For b=0 its 0W and WW entries are EP and P² up to the time sign convention for 0W. The spatial source has no component along K. The second correction adds (Lδᵢⱼ−KᵢKⱼ)/4 to the spatial block in both cases. Its own contraction with itself vanishes under the trace subtraction. Cross terms add ρ to the amplitude before the common |Fₘₐ|² factor.

## Why the shifts cannot cancel

In R268/scatter conventions the exchange is [2T:V−tr(T)tr(V)]/L in the canonical Lorentz signature. The reversed vertex contributes the complex conjugate form factor. The corrected limits are

    b≠0    Aₘₐᵦ(P)=|Fₘₐ|² [(B+P²)²/L + B+P²],
    b=0    Aₘₐ₀(P)=|Fₘₐ|² [(B²−Q²P²)/L + B+P²].

The uncorrected answer omits the last B+P² in each bracket. At rest every corrected and uncorrected term is positive. At fixed nonzero P the corrected increase over rest is

    b≠0    |Fₘₐ|² P² [1+(2B+P²)/L],
    b=0    |Fₘₐ|² P² (μₘ²+μₐ²)/L.

The second line vanishes only at m=a=0. Therefore all 124 shifted terms increase and the smooth one is unchanged. For nonzero W centers the unit feature difference is essential to the value of the rest amplitude. For the corrected smooth case the P² dependence cancels exactly.

## Which filters are forced?

For a fixed continuous spatial multiplier W from a real convolution common to both vertices, the limiting exchange acquires the factor |W(2π(m,a,2b)/5)|². Every summand of the corrected frame difference is nonnegative. Hence frame invariance for these swaps requires W=0 on all 124 nontrivial triples. Those zeros also suffice to eliminate the shifted terms in this family. This does not address other corrections, different filters at the two ends, tensor-valued couplings, or filters whose scale varies with ε. In this family a shift-only event is suppressed altogether if its transfer has no smooth channel.

Normalize W(0)=1. By the inverse discrete Fourier transform on (ℤ/5)³ these 124 zeros are equivalent to the total kernel weight in each residue class being 1/125. This forces at least 125 nonzero taps. With radii measured from the origin the class (2,2,2) alone forces a maximum-coordinate radius ≥2 and a Manhattan radius ≥6. The uniform box on {−2,…,2}³ attains all three bounds. Its real-space weights are nonnegative. This preserves positivity of the energy density, integrated energy and staggered conservation when applied to all tensor components.

If Fourier nonnegativity is also required, each axial restriction has four distinct nontrivial fifth roots with multiplicity at least two. A trigonometric polynomial of degree n gives a polynomial of degree at most 2n after multiplication by a phase, so each axis requires degree at least four. The autocorrelation of the box attains this radius, with a multiplier equal to the product of the three squared normalized five-site sums. This argument does not prove uniqueness or a minimum tap count under the extra Fourier condition.

## Tests and replay

Run `sh replay.sh` here. The script uses the R268/alias functions and their frozen R250 kernel and LAPACK wrappers read-only. It sums five ordered harmonic pairs for each transfer at each vertex separately, including the half-offset signs when folding by a full period. Numerical results are in checks.txt and shifts.txt. The former checks both rest and β=.8 at Q=.4. The latter gives all 125 limits and direct results at ε=1/512. Output hashes are platform-specific.

All 124 shifted terms increased at every tested resolution. The smallest limiting rest term was .00308728 and the smallest increase .00417247. At ε=1/512 the largest absolute shifted term after applying the uniform box to both vertices was 5.33×10⁻⁹. Autocorrelation reduced this to 7.79×10⁻¹⁷. The raw individual corrected terms differed from their continuum values by up to .000650 at this resolution, exceeding an initial .0001 numerical check. Individual shifted terms allow linear corrections in ε, for example from the unit symbol at 2πm/5+hQ/c. We extended the run to ε=1/2048 and 1/4096, reaching .000156 and .0000776. For the sum over m the respective errors at 1/512, 1/2048 and 1/4096 were .000236, .0000148 and .00000369. The sign and necessity statements follow analytically from the limiting formulas, independently of these finite samples.
