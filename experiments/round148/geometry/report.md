# Does a single multiplication law select three spatial dimensions?

**No under weak rotational and transport requirements.** A five-dimensional example has one commuting coordinate, the same five-valued counter, and unit multiplication up to sign on every transverse coordinate plane. The operator preserves the encoded phase even when free waves spread. The long-wavelength speed becomes isotropic in every tested dimension. A conditional selection of three dimensions does follow if we impose a preferred commuting axis and *all* proper coordinate rotations on its complement. The distinction between these symmetry assumptions is decisive.

## 1. What the commutator fixes

Let x∈ℤᵈ, z∈𝔽₅ and let B be alternating over 𝔽₅. Define the group product

    (x,z)(y,t)=(x+y,z+t+½ xᵀBy).

Here ½=3 modulo five. A change of counter coordinate converts the two-axis unit case to the original triangular rule, where a y step adds x to the counter. The commutator of a steps in direction i and b steps in direction j writes ab Bᵢⱼ. Any nonzero Bᵢⱼ is a unit in this field. The visible displacement is zero. This implements multiplication modulo five with a specified path and basis. It does not generate the unbounded integers.

By eliminating one nonzero commutator pair at a time, B has even rank 2r. Its radical is ker B, of dimension d−2r. A lattice vector commutes with all generators precisely when its residue lies in this radical. The full commuting lattice always contains 5ℤᵈ and has rank d over the integers. Thus “one commuting direction” can only mean one independent residue direction or a statement about chosen primitive axes. Commuting with just the two named arithmetic axes is weaker still. For instance a second Heisenberg pair in d=4 commutes with the first but has no radical of its own.

The assumptions rank B=2 and dim ker B=1 give d=3 by addition. A single *counter* does not imply rank two. A single alternating form can contain many independent pairs sharing its central generator. A change of basis over the finite field generally changes the unit-link graph, so the rank classification alone is not a spectral classification.

## 2. Which rotations are required?

On a fixed unit graph a proper signed permutation R lifts if RᵀBR=sB for some nonzero counter relabeling s. With a fixed counter convention s=1.

* Full proper coordinate symmetry on all d directions permits a nonzero B for d=2. It excludes every nonzero B for d≥3, including the original d=3 model. Transitivity on coordinate pairs would make every off-diagonal entry nonzero. A simultaneous sign flip of axes 1 and 2 then fixes B₁₂ but negates B₁₃. No common s can do both.
* Fix a commuting last coordinate and impose every proper signed permutation on the remaining d−1 coordinates. The same proof excludes d−1≥3. A nonzero pair needs d−1≥2, so d=3 is unique under these additional assumptions. This selects a space with a distinguished axis from the outset.
* Requiring only a transitive rotation subgroup on the visible axes is different. If one chosen axis has a zero row, transitivity would force all rows zero. A noncoordinate radical avoids that restriction. In odd d the oriented cycle Bᵢ,ᵢ₊₁=1 with cyclic indexing has ker B spanned by (1,…,1), since the radical equation equates residues two positions apart. In both d=3 and d=5 the cyclic permutation is proper, preserves the counter and acts transitively.
* With a distinguished commuting axis in d=5, two identical transverse Heisenberg planes admit rotations within and between the two planes. Over the reals their standard alternating form is preserved by U(2), transitive on transverse unit vectors because a unit vector extends to a unitary basis. This real symmetry is a comparison of continuous geometry. Only lattice-compatible rotations act on the exact graph.

[algebra.py](algebra.py) enumerates all proper signed permutations on 13 examples in dimensions 2 through 6, including all canonical ranks, and checks the radical by exhaustive enumeration modulo five. The counts (`algebra.txt`) verify the distinctions above. The oriented d=5 cycle has exactly five fixed-counter proper signed permutations, enough for transitivity. Its unique commuting residue direction is diagonal, with no zero coordinate row.

### A stronger five-dimensional counterexample

Take the last coordinate commuting and the following transverse form.

    B = [ 0  1  1  1 ]
        [−1  0  1 −1 ]
        [−1 −1  0  1 ]
        [−1  1 −1  0 ].

Its square is −3I, so it is nonsingular modulo five. Every transverse coordinate plane supports the same multiplication up to sign. Direct enumeration (`dense.txt`) gives 24 fixed-counter proper transverse rotations, transitive on all 8 signed axes and all 12 ordered pairs of axis lines. Permitting counter inversion gives 48 proper rotations transitive on all 48 ordered signed coordinate pairs. There are 192 proper signed permutations in four dimensions. Transitivity of coordinate pairs does not require every rotation.

The first charged sector has a simple ground eigenvalue within its 25-dimensional magnetic block at zero cell momentum. For such a simple branch symmetry forces its transverse Hessian to be scalar. In particular a coordinate rotation fixing one axis and negating a second up to counter inversion kills the mixed curvature, since conjugate harmonics have the same spectrum after momentum inversion. In a numerical check the spread of 16 directional second differences of the short stiffness fell from .000879 at step .05 to .00000142 at .002. The common limiting curvature is about −.06444 for the **short contribution alone**. The positive fifth-hop term dominates the slow envelope. In the second sector the ground eigenvalue is degenerate. Directional second differences at step .002 ranged from .0583 to .1497. The minimum of several bands need not have a single Hessian at their meeting point.

## 3. Actual spectra and the leading speed

For each nontrivial counter harmonic χ=1,2 the five-periodic cell has 5ᵈ visible states. The other two nontrivial characters follow by conjugation. Factor Bᵢⱼ=bᵢ·aⱼ−bⱼ·aᵢ in r pairs. On x∈𝔽₅ʳ use the Weyl shifts

    Uᵢ |x⟩=exp[2πiχ bᵢ·(x+aᵢ/2)/5] |x+aᵢ⟩,
    L₁(q)=Σᵢ [2I−exp(iqᵢ)Uᵢ−exp(−iqᵢ)Uᵢ†].

The elimination leaves d−2r free columns. Assigning fifth-root phases to those columns enumerates the characters of the radical because projection onto those free coordinates is invertible on the radical. Each Weyl block has size 5ʳ and occurs with multiplicity 5ʳ. To see this, in a fixed central and radical character the remaining shift and phase generators form r Weyl pairs. Their products span the full 5ʳ by 5ʳ matrix algebra, whose action by multiplication on itself has one copy per column. The total count is 5^(d−2r)5^(2r)=5ᵈ.

[spectra.py](spectra.py) diagonalizes these complex Hermitian blocks and archives every distinct block spectrum (`spectrum.json`) with its multiplicity. The first four normalized adjacency moments agree with independently enumerated paths of length one to four on the central extension to within 10⁻⁸. Selected gap results (`spectra.txt`) for the first harmonic follow.

* The single-plane gap 1.03355201 is unchanged by adding untwisted spectator axes.
* Two planes sharing one counter give 2.06710402 in d=4 and d=5. Three planes give 3.10065603 in d=6.
* The d=5 cycle has gap 4.05451784 at trivial radical character and 3.18418299 over the full tile. The stronger d=5 example above has gap 3.12865099. Equal rank does not imply equal dispersion.

On the zero radical-character slice the five-step operators are scalar. For K₀=.20890894205 and physical momentum p, write q=.2εp. Each spatial eigenvalue is

    λ(q)=K₀ ε² λ₁(q)+4(1+K₀−K₀ε²) Σᵢ sin²(5qᵢ/2).

Hence λ/ε² tends to K₀ λ₁(0)+(1+K₀)|p|². The speed coefficient is isotropic independently of B by construction of the long links. If total incident degree is fixed, multiply λ by 3/d so the same alternating checker remains tuned. The four-tick transfer then gives squared frequency tending to

    (3D/d)[ K₀ λ₁(0)+(1+K₀)|p|² ],        D≈1.00000927.

For fixed per-edge weights the comparison uses the spatial symbol only. An unchanged checker would generally be detuned under that choice.

Speed diagnostics (`speeds.txt`) measure the gap-subtracted squared-frequency secant at |p|=.6 along the first and last axes, the body diagonal, and the normalized difference of axes 1 and 2. At ε=1/64 the maximum relative spread among those directions across all 26 cases was below 7.03×10⁻⁶ with either convention. At ε=1 the corresponding worst spreads exceeded .024. The numerical samples check convergence. The displayed limit explains why the convergence supplies no preference for d=3.

## 4. Arithmetic phase and packet shape are different requirements

Left multiplication is a graph automorphism when edges act on the right. It commutes with every free time step built from the right-edge Laplacians, even though the left arithmetic shifts fail to commute with one another. In particular the central commutator loop always commutes with the free evolution. In harmonic χ its action is the scalar phase exp(2πiχ ab/5), with sign set by the pullback convention. A matched unencoded packet gives an exact phase reference. This argument works even in d=2. A commuting spectator coordinate is unnecessary for this operation. The algebra uses prescribed transformations and an externally paired reference. Left multiplication is not a locally executed step of the undirected wave update.

For shape transport along a true commuting coordinate the exact charged axial branch has

    λ(q)=(3/d)[ K₀ε² λ_gap+4K₀ε² sin²(q/2)+4H sin²(5q/2) ],
    cos θ=1+[(xy)²−(x+y)²]/2,
    x=1+η−.04λ,   y=1+1/η−.04λ,   H=1+K₀−K₀ε².

Here η=1.00352172… and θ is the four-tick angle. Exact translation of arbitrary packet shapes over a spectral interval would require an affine phase there. Its cosine would be one sinusoid. The quartic expression has distinct nonzero harmonics at orders 20 and 16 whenever K₀ε² and H are positive. Equality on an open interval is impossible by analyticity. The continuum charged branch also disperses because it has a nonzero gap. A programmed unit translation trivially preserves shape in any dimension. Neither criterion singles out d=3.

Packet checks (`packets.txt`) use an axial period of 256, momentum .6, rms momentum width .18 and time 40. They project the stroboscopic amplitude against the initial shape translated at the central group velocity. At ε=1/64 the first harmonic squared fidelity is .81422 for a single plane plus a line in d=3 and .82559 for two planes plus a line in d=5. Narrowing the spectral width to .045 gives .99915 and .99916. The stronger d=5 example gives .81381 and .99904. Narrowing broadens the initial spatial packet. Across all 40 main and four extra packet settings the actual counter loop and reference projection decode all 25 products, even when the envelope changes. This is a covariance test, not an independent discovery of an arithmetic decoder, nonlinear interaction, or clock.

## Interpretation

A single counter, noncommuting translations, a surviving product phase, one independent commuting residue direction and isotropic leading speed admit higher-dimensional alternatives. A stricter rotational postulate or a rank-two restriction can select d=3. Those are assumptions about the allowed symmetry or number of elementary planes. The calculations do not derive those assumptions from the arithmetic.

Run `sh replay.sh` with Python 3 and a system LAPACK library exposing zheev_. The [initial protocol](protocol.md), [follow-up](dense.md) and local hashes are saved here.
