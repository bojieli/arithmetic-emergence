# R455 — When fluctuating bonds carry two tensor modes

**A conditional positive result for polarization and a negative result for gravity.** A graph with six variable bond families and two kinds of local node balance supports exactly two independent long-wavelength changes with spin-two angular response. They are distinguishable from displacement shear. Under a local, reversible update that creates changes from arbitrary independent momenta, their frequency scales as |k|³. A linear dispersion can instead be obtained by specially constraining the initial conditions of six ordinary waves. In that alternative generic local sources drive the field outside the two-mode sector. Neither construction creates Newtonian gravity.

## What was put in

Use a connected parity component of the cubic lattice with positive bond representatives (1,±1,0), (1,0,±1), (0,1,±1). Assign one real fluctuation xₐ at the starting node of each positive bond, small compared with a positive background. This extends the dynamics to the **weights** of fixed edges, leaving the combinatorial neighbor set fixed. The spatial dimension, embedding, orientations, time, linear regime and local constraints are supplied. The internal arithmetic cell can sit at each node. It plays no role in the count. No metric gauge transformation, spacetime field or boost symmetry is used.

Insert two conservation laws at each node, independent of any matter probe. Preserve total incident weight and the vector sum of incident tensions along the bonds. The four rows of their Fourier matrix are

    C₀ₐ=(1+exp(−ik·eₐ))/2
    Cᵢₐ=eₐᵢ (1−exp(−ik·eₐ)).

Take zero variations of these four quantities. In midpoint variables uₐ=exp(−ik·eₐ/2)xₐ, define H=Σ uₐ eₐ⊗eₐ. This is the leading change in the quadratic gradient cost of a smooth scalar probe coupled through weighted squared differences. It is measurable in principle by directional probes. The map S from six real components to symmetric matrices in a Frobenius-orthonormal frame has determinant −45.2548. Thus it loses no components. Equal bond lengths give tr H=2Σuₐ. The first constraint makes the trace O(k²) and the remaining three give H k=O(k³). These statements are direct expansions of cosine and sine. In the long-wave limit the surviving space is the transverse traceless plane. The two polarizations arise from the choice of balance laws, which are **additional physical postulates**.

## Explicit local dynamics and test of polarization

Let y=Lx where L is identity for raw bonds or S for the optional frame-normalized model. S here acts on six weights with the same starting node. For D=C L⁻¹ construct M with one column per five-element subset of bonds. Each column is the alternating list of four-column minors of D on that subset, zero elsewhere. For fewer constraints use subsets of size rank+1. Because the entries are finite polynomials in lattice translation operators, all updates are compact. D M=0 by antisymmetry. Use

    ẏ=M p
    ṗ=−M† W y
    E=(y†W y + p†p)/2

with positive stiffness W. Energy is conserved, with the adjoint reversing the shifts. There are frozen components, including momenta annihilated by M. Only nonzero singular values of W^(1/2) M count as oscillating modes. For W=I, M M†=det(DD†) P where P projects onto ker D at full row rank. Degeneracy then follows from equal weighting of the minors. It is sensitive to the choice of dynamics.

| Node constraints | Oscillating modes at generic k |
|---|---:|
| none | 6 |
| total weight | 5 |
| vector balance | 3 |
| both | 2 |

At grid sizes 8,16,32 the only sampled rank losses were k=0 and (π,π,π), equivalent on this parity component. At these points all four-row minors vanish, so the selected dynamics freezes. At generic k the rank results agree at tolerances 10⁻⁸ through 10⁻¹².

Over 100 directions at |k|=.03, the worst loss 1−tr(P_measured P_TT)/2 in the probe frame was 3.31×10⁻¹⁰. A rotation around k by θ=π/5 gave a mean projected half-trace 0.30901699, or cos(2θ). For displacements perpendicular to k, the strain lies in sym(k⊗v), giving 0.80901699, or cos θ. The two-mode count by itself would have missed this difference. This measures the rotation representation of the **continuum plane**. Continuous rotations are not exact symmetries of the finite lattice. Even in the limit a direction-dependent speed or a polarization splitting can spoil the symmetry of the dynamics.

| Dynamics | Frequency divided by cubed wave number at k=.015 | Maximum pair ratio | Final log slope |
|---|---:|---:|---:|
| equal raw bond weights | 5.2914–5.6512 | 1 | 2.99986 |
| frame normalization | .353540–.353553 | 1 | 2.99989 |
| frame with shear stiffness ×1.25 | .353716–.395284 | 1.11749 | 2.99990 |
| frame, move amplitudes uniform in [.8,1.2] | .302888–.374609 | 1.21000 | 2.99990 |

The frame normalization is an intervention to recover leading isotropy, introducing an orientation convention at each anchor. The stiffness perturbation is cubic-symmetric in the continuum frame. The random amplitude perturbation explicitly breaks lattice rotation symmetry. Both preserve the plane. Adding instead direct independent bond updates with amplitude .001 breaks balance, giving six gapped oscillations at small k. This result depends on a specific constraint violation, and shows the need to explain the microscopic preservation law.

## Why three derivatives are necessary here

A compact update from **unconstrained independent local variables** has a Fourier expansion analytic about zero. If its leading nonzero homogeneous term has degree d, its probe image F(k) is a symmetric matrix polynomial satisfying F(k)k=0 and tr F(k)=0 identically. Higher terms cannot cancel these leading conditions. Since S is invertible a zero leading probe term also means a zero leading update. Equating polynomial coefficients produces the following ranks over the integers, certified by a maximal minor modulo 1000003 and cross-checked by SVD.

| d | Unknowns | Equations | Rank | Nullity |
|---:|---:|---:|---:|---:|
| 0 | 6 | 10 | 6 | 0 |
| 1 | 18 | 21 | 18 | 0 |
| 2 | 36 | 36 | 36 | 0 |
| 3 | 60 | 55 | 55 | 5 |

At degree 3 the images span both polarizations at a generic direction. Three is the minimum derivative order for this source or update map. With bounded regular stiffness and kinetic metric in the reversible system above this excludes a linear dispersion. This result does not exclude constrained inputs, auxiliary modes, nonanalytic maps, or other dynamics. The frame model has leading ω=|k|³/√8. Its speed falls to zero.

A scalar at rest with no spatial gradient contributes no source through this edge coupling. A directional gradient gives a source proportional to s=eₓ⊗eₓ in the probe frame. Solving the static equations on the accessible weight plane gives the quadratic susceptibility of W restricted to that plane and inverted there. In the frame model with W=I this is the norm squared of the projected source, averaging .28061 over the sample at |k|=.015. It stays finite as k→0. A gapless mode here does not give a 1/k² static pole. Projection can still give direction-dependent nonlocal response.

## A linear-wave escape test

Instead impose the constraints only on initial y and ẏ. Evolve each of six components freely with ω²=Σ sin²(k·eₐ/2), a scalar spatial Laplacian whose normalization supplies unit limiting speed. The dynamics commutes with every constraint. At |k|=.009375 the mean ω/|k| was .9999956 and the maximum free propagation residual was 1.03×10⁻¹⁵ over 128 directions. The other four polarizations have only been excluded by the initial state. They remain available to matter.

The mean fraction of a directional probe's source power outside the balanced plane was .73853 at that scale. The pure spatial trace source had allowed fraction 4.16×10⁻²³. Instantaneous orthogonal projection can conserve balance and leaves a directional response proportional to 1/k², but the projector depends on k/|k| at the origin and is spatially nonlocal. Alternatively use a compact source y driven by M s where s consists of six independent drive channels. Reciprocity returns M†y to the drive. Its exchange at zero frequency scales as |M†s|²/ω² ∝ |k|⁴. Measured final slope 3.99988. This last prescription is a separate engineered coupling, not ordinary directional matter.

## Conclusion and replay

A dynamical tensor polarization is possible without an imposed coordinate gauge in this extension. It still needs the right graph, two exact balances and a suitable stiffness. It does not generate a relativistic tensor force. A useful next test would introduce a dynamical sector carrying the violations of balance and identify its physical constraints before trying to couple a dust source. Reproducing a static force would require dynamics beyond these transverse traceless changes alone.

Run graph.py and escape.py from this directory with NumPy. The interpreter used was ../../round408/clocks/.venv/bin/python. Outputs are output.txt and escape.txt respectively. All CPU tests completed locally. No background jobs.
