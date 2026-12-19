# What does a charged Bloch loop identify?

**An ordinary lattice with internal routing reproduces the spectrum and the geometric phase exactly.** The base translations commute. Its complete directional operations do not. If the complete hopping matrices are required to commute in a fixed nearest-neighbor model, even the spectra cannot agree. The distinction is experimentally relevant because a phase measurement alone cannot locate the noncommuting operations in physical space or in internal components.

## The original operator and an equivalent realization

Use the R250 unit transverse Laplacian and the convention that a positive shift acts on functions as f(n+1). On the original scalar array the two shifts send the argument (x,y,z) to (x+1,y,z) and (x,y+1,z+qx), where z is modulo five. Select a counter harmonic exp(2πicz/5) and put r=qc modulo five. For Bloch momenta s,t, write the field as exp(i(sx+ty)) times the counter harmonic and u(x mod 5). With b=2π/5 and internal index a, define

$$
(Xu)_a=u_{a+1},\qquad (Z_r u)_a=e^{ibra}u_a.
$$

The unit transverse Laplacian is

$$
L_r(s,t)=4I-e^{is}X-e^{-is}X^\dagger-e^{it}Z_r-e^{-it}Z_r^\dagger .
$$

The R250 fifth shifts and the extra spatial axis contribute scalar functions of momentum. The transverse operator is multiplied by a known positive coefficient. Neither change affects its projectors. An identical spatial operator gives the same scalar four-step transfer in every band.

On an ordinary lattice let S₁,S₂ be commuting translations, with five components at each site. Apply the same two onsite operations X and Zᵣ everywhere, before or after translating. The resulting directional operations U=S₁⊗X and V=S₂⊗Zᵣ produce exactly Lᵣ(s,t). No site-dependent phase or background spatial gauge field was needed in the implementation. But UVU†V†=exp(ibr)I. Describing this as a model with commuting physical transport would be wrong.

There is a state-count issue. The fine-lattice component model has five copies. The subspaces supported at fixed a−x mod 5 are invariant, one for each choice of origin. Restricting to a=x mod 5 recovers one original charge sector. Equivalently write x=5n+a and keep just one five-component vector per ordinary period cell. The unit x step routes a to a+1 and increments n only across the cell boundary. The y step acts by Zᵣ and increments y. In real coordinates before selecting a charge this uses 25 real components per cell, with y routing (a,z) to (a,z+qa). These are fixed permutations and ordinary cell shifts. This version is precisely a regrouping of the graph, with no auxiliary states.

The interpretation as a single-charge complex model with nontrivial oriented loops does not imply spinless time reversal within that charge sector. The real implementation includes both charges. Merely having real matrix entries in that larger system does not remove the charge-resolved loop.

## How to compare holonomies

Write E(s)ₐₐ=exp(isa). The one-copy cell matrix is E(s)Lᵣ(s,t)E(s)† and has only the seam phase exp(i5s) in its x links. For the same physical position convention its eigenvector v=E(s)u must be compared across momenta using

$$
\langle v(s,t), E(s)E(s')^\dagger v(s',t')\rangle
=\langle u(s,t),u(s',t')\rangle .
$$

When s increases by b at fixed t, sew the final uniform-frame vector to E(b)†u₀. In the periodic cell frame the endpoint is v₀. The measured quantity in this calculation is the product of normalized overlaps ⟨current,next⟩. The adiabatic transport convention ⟨next,current⟩ conjugates it.

The equivalence assumes the same position and counter operators, incident waves, drive, detector and endpoint identification under the regrouping. A cell device assigning all orbitals the same spatial location and using bare overlaps implements a different measurement. In a changing basis the step-to-step map needs the corresponding basis changes. A common position-independent unitary applied consistently to states and probes changes no answers. External access to the extra four copies of the unrestricted model could distinguish that model at once.

## Obstruction when complete directions commute

Here is a narrower impossibility result that permits arbitrary constant onsite mixing. Subtract the known scalar and normalize the transverse part to H=4I−L. Suppose an alternative in the fixed fine-lattice basis has

$$
H'=M+e^{is}B+e^{-is}B^\dagger+e^{it}C+e^{-it}C^\dagger,
\qquad M=M^\dagger .
$$

Assume it has the complete spectrum of one or more identical charged copies at every momentum. Let N be its dimension. Matching on an open reduced zone suffices since the power traces are trigonometric polynomials.

1. The coefficient of exp(ins) in tr(H'ⁿ) is tr(Bⁿ). Matching for n=1,…,N fixes the eigenvalues with multiplicity by Newton's identities. They match those of the copied X. Similarly C has the eigenvalues of the copied Zᵣ. Every eigenvalue has unit modulus.
2. The constant coefficient of tr(H'²) is tr(M²)+2‖B‖²_F+2‖C‖²_F. The target is 4N. Each squared Frobenius norm is at least N by triangularizing each matrix unitarily and summing the squared moduli of its entries. Equality forces zero strictly upper triangular entries and M=0. Thus both hops are unitary.
3. The normalized constant coefficient of the fourth trace now counts 36 ordered closed walks. Twenty-eight reduce by backtracking and eight circle one plaquette with four walks of each orientation. It equals

$$
28+8\,\mathrm{Re}\,\mathrm{tr}(BCB^\dagger C^\dagger)/N.
$$

Commuting B,C give 36. The required value is 28+8cos(br), strictly smaller for nonzero r. This proves the obstruction. The measured values from direct matrix quadrature were 30.472135955 for ±1 and 21.527864045 for ±2.

The argument allows an arbitrary onsite term and does not assume the trial hops are normal. It does require first harmonics and the full spectrum in the stated frame. In particular it does not exclude longer-range diagonal dispersions, auxiliary bands outside the observed set or time-dependent protocols. A diagonal matrix of sorted eigenvalues trivially reproduces energies with constant projectors, losing the geometric phase.

## How to distinguish the two signs

At identical momentum, with J reflecting a to −a, one has L₋ᵣ = J conjugate(Lᵣ) J†. Thus every energy is the same, and an oriented overlap loop is conjugated. The operation is antiunitary. A fixed unitary change of basis cannot give this sign reversal for every (s,t), since the ordered commutator is scalar and invariant under common conjugation.

Three explicit probes illustrate the required external references.

* With controlled directional operations in a fixed charge harmonic, interfere UVU†V† with the identity. An equal-path readout of (W−iI)u/2 for normalized u has squared norm (1−sin(br))/2. This distinguishes the signs. An in-phase reference alone measures only the cosine, which is even.
* With a fixed direction for momentum t and fixed labels for cell slots 1 and 4, the difference L₁₁−L₄₄ is 4sin(t)sin(br). At t=.4 it is ±1.481435408 for r=±1 and ±.915577434 for r=±2. The diagonal contrast is basis dependent by design. It can be obtained from matrix elements of the free response after accounting for the known scalar and transverse weight.
* To test the actual graph parameter q before selecting a harmonic, launch a unit scalar at (x,y,z)=(1,1,d) and read the unit transverse Laplacian at (1,0,0). As d runs from 1 to 4 the answer is −1 only at d=q. This uses a fixed external identification of the counter slots and a spatial orientation. It measures wiring. It does not separately identify the Fourier convention for c.

If the probes are transformed too, z↦−z simply exchanges q with −q, and c with −c. Then r=qc stays fixed. Holding q fixed and exchanging the chosen sense of the harmonic exchanges r with −r. A relabeling of the charge convention cannot be diagnosed without a physical reference that fixes it. Equal unresolved conjugate sectors can erase the odd signal. No directional control, phase reference or coherent state preparation is derived from the free law here.

## Independent numerical checks

The real-space comparison used 7,500 scalar positions on a periodic 15 × 10 × 10 graph with five counters. All signed unit and fifth steps on all axes agreed exactly under regrouping for four twists. The matrix test independently assembled uniform, internal and cell-seam matrices and used a Python complex Jacobi diagonalization. Four loops, five bands and four signed twists gave 80 band-loop results. Each eigenvector received an independent random phase. The largest matrix, spectral and projector discrepancies were below 2.68 × 10⁻¹⁵, 1.51 × 10⁻¹⁴ and 1.65 × 10⁻¹⁴ respectively. The minimum link amplitude exceeded .9906.

The largest complex holonomy error after embedding was 6.31 × 10⁻¹⁵. The largest error relative to conjugation for the opposite twist was 5.04 × 10⁻¹⁴. Bare cell overlaps changed the complex result by as much as 1.99996 in chord distance. For the lowest band and the counterclockwise rectangle from (.04,.09) with sides (.39,.67) and 12 segments per edge the ±1 phases were ∓.206068 radians. The cycle through a full reduced s period at t=0 was blind to sign in the lowest band. These are finite overlap products, without a claim about finite-speed adiabatic error.

Run `sh replay.sh` here with standard Python 3. The initial plan is in protocol.md. The fourth-moment obstruction and independent moments.py tests were added after the primary loop calculation. Results are deterministic with normal floating-point variation. The files require no code from another round.
