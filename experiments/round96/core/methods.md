# Core transport and shape diagnostics

Use the same scalar recurrence, perturbation, background and observation convention as [round 90](../../round90/persistence/report.md). The upper carrier multiplies the perturbation by the checkerboard sign. The first counter harmonic and signed action density at each visible site are

    Zₙ = (2/5) Σₖ uₙ,ₖ exp(−2πik/5)
    Jₙ = Im(conj(Zₙ) Zₙ₋₁) / h.

Let L be the Hermitian graph Laplacian in this harmonic, with the sign chosen as neighbor minus center. Write Fₙ for the same Fourier projection of the full pointwise nonlinear force. Multiplying the projected recurrence by conj(Zₙ) gives

    Jₙ₊₁ − Jₙ = −h Im(conj(Zₙ) LZₙ) + Sₙ
    Sₙ = −h Im(conj(Zₙ) Fₙ).

The first term sums to zero over the periodic volume. In the linearized problem Fₙ is proportional to Zₙ with a real coefficient, so Sₙ vanishes. In the full model Sₙ measures the signed change of projected action caused by nonlinear mode mixing.

Use the cylindrical aperture Kₙ with radius and axial half-length 19 and linearly interpolated center. Write J(K,n) for the sum of Jₙ over K times cell volume 0.008. With analogous notation for S, the signed outward transport over [a,b] equals

    J(Kₐ,a) − J(Kᵦ,b) + Σₙ₌ₐ…ᵦ₋₁ S(Kₙ,n).

This includes action swept by the moving aperture. At a stationary boundary the outward current on a bond i→j is h times the imaginary part of conj(Zᵢ) Lᵢⱼ Zⱼ. The independent calculation in audit.py uses random two-slice fields on a 10×10×20 periodic lattice with the same five counter states. It compares direct boundary currents plus swept action against the balance above. Residuals in all three tests, including a moving cylinder across the seam, are below 3 × 10⁻¹⁷ of summed absolute action. This checks the formula and sign, independently of the production GPU reduction.

The absorber lies outside K. During any interval in which this condition fails, or which passes through the taper, the reported transport is undefined. The interval beginning immediately after a taper remains valid. Signed outward transport can hide compensating flows. The absolute sum of cycle integrals records some cancellation, although the calculation cannot separate opposite currents within one cycle. These quantities refer to a selected counter harmonic. They provide no bound on the energy carried by all field modes.

At each observation the measured center comes from the circular mean weighted by local counter contrast M=Σₖ(uₖ−mean u)². The shape diagnostic sums M in a cube extending 19 units in each direction split into 19³ cells of side 2. It compares normalized cell weights with the reference at the midpoint using Σᵢ√(pᵢqᵢ). This discards absolute amplitude, local phase, and structure below the cell size. The separate signal measurement interpolates the central first harmonic after projection on the known transverse carrier. The script checks all archived profile sums and overlaps at quarter intervals and verifies the observed aperture stays clear of the absorber before using the transport estimates.
