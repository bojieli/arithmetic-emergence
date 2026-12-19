# A momentum-space phase measures the inverse modular twist

Take a counter of odd order m≥3 and a twist r coprime to m. In the R250 convention a square of momentum increments 2π/m, traversed right, up, left, down, gives the normalized ordered overlap

    W = exp(−2πi s/m),     rs ≡ 1 (mod m).

This result is exact for the four corners starting at zero momentum. It uses the *inverse* of the physical commutator label. It holds independently of the arbitrary complex phase of each measured eigenvector. It requires a specified identification of the physical sites between different momenta.

If the lowest band is isolated everywhere, the full magnetic-zone Chern integer in the overlap sign convention satisfies **r C ≡ −1 mod m**. The four-corner phase determines this residue, without determining the integer lift. An exactly isospectral commuting family has trivial phase and Chern number. Energies alone therefore do not fix this response.

## 1. Four corners suffice

Use phases x,y per site and write α=2π/m, ζ=exp(iα). For indices modulo m define

    (Tu)ⱼ=uⱼ₊₁,     (Zu)ⱼ=ζʲuⱼ,     TZ=ζZT,
    H(x,y)=4I−exp(ix)T−exp(−ix)T†−exp(iy)Zʳ−exp(−iy)Z⁻ʳ.

This is the short XY Laplacian from R250/stress/core.py generalized from five sites. Its physical X and Y step operators have commutator ζʳ. By direct conjugation A=Z⁻¹ and B=Tˢ implement x→x+α and y→y+α respectively. They satisfy AB=ζˢ BA. The inverse arises because the Y increment from a single index shift is r units. Producing one unit requires s such shifts.

For a normalized lowest vector u choose the four frames u, Au, ABu, Bu. With a=⟨u,Au⟩ and b=⟨u,Bu⟩ the consecutive overlaps, including the final link home, are a, b, ζ⁻ˢ a*, b*. Their product is ζ⁻ˢ |ab|². Arbitrary rephasings cancel. Reversing orientation, complex conjugating the hopping convention or reversing every inner product reverses the sign of the phase.

At the origin the top adjacency vector can be taken strictly positive by applying the positive-matrix eigenvector theorem to the connected hopping matrix shifted by a large diagonal constant. Hence b>0. In the discrete Fourier basis the potential becomes positive hopping by ±r on a connected cycle. The Fourier vector is strictly positive up to overall phase by the same argument, and A acts there by a cyclic permutation. Thus a>0. The construction needs no gap estimate away from these corners. At other starting points the same result holds when the line is simple and the required overlaps are nonzero. A link with zero overlap has no defined phase.

More generally, increments aα and bα give exp(−2πi sab/m) when the links are defined. At the origin the same positivity proof applies to powers of A and B. The geometric phase records a modular product in the supplied translation algebra. This does not establish unbounded integer multiplication in autonomous dynamics.

## 2. From the square to the full Chern integer

Use the distributed-phase eigenvectors u. For the chosen orientation define the real connection one-form ℬ=Im⟨u,du⟩ and C=(1/2π)∫dℬ. This convention corresponds to multiplying overlaps ⟨current,next⟩. The commonly used connection i⟨u,du⟩ has the opposite sign.

Subdivide each edge into arbitrarily many matching links. The top path is B times the bottom path in reverse, the right path A times the left path in reverse. All internal link phases cancel between opposite edges, leaving the corner mismatch ζ⁻ˢ. For a smooth isolated line the fine mesh limit is exp(i∫square dℬ) by Stokes' theorem. Constant conjugations A,B make the curvature α-periodic along each axis. The true minimal magnetic Brillouin zone has widths α and 2π and contains m such squares. Its opposite X edges are sewn by A, its Y edges by identity. Consequently C=m times the square flux divided by 2π and C≡−s mod m. The entire 2π by 2π repeated zone would overcount by another factor m.

For m=5 the measured representative integers are −1 for r=1 and +2 for r=2, with opposite signs for the opposite twists. At m=11,r=2 the measured C is +5. The numerical lifts for all cases are in summary.txt. The congruence is analytic. We do not use the principal argument of one plaquette as proof of the full integer.

## 3. Which overlaps are physical?

In the periodic m×1 cell basis wⱼ=exp(ijx)uⱼ, interior X hopping has no phase and the seam carries exp(imx). A physical plane-wave momentum shift compares cell orbitals using

    ⟨u(x,y),u(x+δx,y+δy)⟩
      = ⟨w(x,y), diag(exp(−ijδx)) w(x+δx,y+δy)⟩.

This compares cell-periodic parts after removing the spatial plane waves. Full extended Bloch states of distinct momenta are ordinarily orthogonal. An experimental protocol would require an operator carrying the prescribed momentum, with known orbital positions. Independent U(1) choices for eigenvectors cannot alter this product. Arbitrarily changing the identification of orbitals across momenta can.

Bare overlaps of w without this transport give trivial phase around the four corners because the periodic cell Hamiltonian returns to itself after one X period. More finely sampled bare overlaps need not give the same square phase as the embedded overlaps. Their connection differs by ⟨j⟩ dx. Its curvature contribution integrates to zero on the full magnetic zone since ⟨j⟩ is periodic. The Chern integer agrees in the converged limit.

In an m×m cell the lowest space has rank m. A periodic basis is

    wₖ(a,b)=m^(−1/2) exp[i ax+i b(y+kα)] uₐ(x,y+kα),    0≤k<m.

With transport exp[−i(aδx+bδy)] the overlap matrices split by k through the orthogonality of the Y Fourier modes. Each diagonal block gives the same square phase. Replacing each link by its unitary polar factor and multiplying around the square gives W Iₘ. An arbitrary unitary change of basis at each corner only conjugates this matrix at the base point. Its determinant is one. A determinant-only corner measurement loses the phase despite its presence in every eigenvalue. The trace of the curvature integrates to the same Chern integer over this smaller zone as the minimal-cell line on its full zone. A determinant around the entire torus measures only that flux modulo 2π.

## 4. Spectral controls and isolation

An isospectral commuting Bloch control is H₀(x,y)=diag(E₁(x,y),…,Eₘ(x,y)) on the same periodic cell, using the ordered magnetic energies. Its matrices commute at every pair of momenta. The lowest orbital is fixed at j=0 and both overlap prescriptions give W=1 and C=0. The code constructs that control eigenline directly. Matching the energies is by definition. The control generally needs long-range hopping, so it tests identifiability from spectra rather than equivalence within the nearest-neighbor family. Also, reversing r preserves the energies at fixed momentum by reflecting the cell index and conjugating the corresponding X hopping. The oriented overlap distinguishes these signs given a calibrated orientation.

To certify all tested gaps, take the adjacency 4I−H. Its characteristic polynomial is P(t)−2cos(mx)−2cos(my). Conjugation makes the two angles separately α-periodic and the determinant has total Laurent degree at most m. The only nonconstant terms are the four winding monomials with coefficient −1 for odd m. At zero angles P equals the open tridiagonal determinant minus its interior determinant plus two. For each primitive positive representative, certify.py brackets the roots of P=4 and P=−4 by rational sign changes. Each pair of corresponding roots encloses one root for every intermediate level. All m intervals are disjoint, so degree m leaves exactly one simple root in each. Their two highest intervals certify the lowest Laplacian gap. The smallest certified lower bound is .0002455062 at m=11, |r|=2.

The certificate uses integer arithmetic at scale 10⁹⁶. Machin's formula for π uses 110 alternating terms for each inverse tangent and an outward remainder. The cosine polynomial through degree 180 on |x|≤4 has remainder below 10⁻⁹⁶. Floating eigenvalues supply only candidate centers for the radius 10⁻¹¹ sign brackets. The proof applies to the tested orders. For other orders the stated full-zone argument assumes isolation.

If r shares a divisor with m there is no inverse modulo m. The representation splits after resolving translations of the shorter period. At m=9,r=3 and r=0 the oversized cell has a lowest-band degeneracy at x=π/9,y=0, verified to roundoff. A primitive reduced denominator is a different zone and measurement. For m=5 the original fifth hops add a scalar and preserve these eigenlines for positive short weight. For other m the numerical checks concern the short XY operator. General unit-plus-fifth dispersions require their own isolation checks. Two conjugate counter sectors together can cancel the total Chern number. The measured arithmetic label is the effective twist, including the chosen counter character, with fixed orientations and unit generators.

## 5. Replay and numerical tests

Run `sh replay.sh` with a C++17 compiler and Python 3.8 or later. No LAPACK, external libraries or prior experiment files are required. The single-core C++ solver uses complex Hermitian Jacobi rotations. scan.cpp independently assembles the distributed and seam matrices, rephases the latter and compares spectra, normalized overlaps and plaquette sums. folded.cpp evaluates the full m²-site difference equation with seam phases and mixes the folded frames by independent unitary matrices. The Python verifier checks the output against the analytic phase, numerical integer lifts and rational gap certificates.

Across 28 signed primitive twists at m=3,5,7,9,11, two grid origins and four subdivisions the largest complex phase discrepancy was 1.15×10⁻¹³. The smallest tested embedded link magnitude was .2120. All embedded Chern sums agreed with the centered representative of −r⁻¹. The periodic bare grid with one step along X gave zero. At four steps the translated bare grid still gave zero for m=7,9,11 and r=±2. At eight and sixteen steps both origins and both cell conventions agreed. The folded Wilson matrices differed from W Iₘ by at most 1.04×10⁻¹⁴ entrywise and their determinants differed from one by at most 5.65×10⁻¹⁴. These diagnostics check the measurement and sampling conventions. They do not substitute for the analytic congruence.

The phase distinguishes twists within this calibrated family. A modular phase by itself does not uniquely identify a microscopic rule. Here the noncommuting translations were supplied. The prediction concerns what remains observable in one band after projection.
