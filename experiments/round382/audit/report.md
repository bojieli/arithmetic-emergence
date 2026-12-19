# Exact arithmetic in a Lorentz transformation group

**Result.** In either 2+1 or 3+1 spacetime dimensions, let U(n) = exp(nA), where A generates a Lorentz transformation and distinct integers have distinct matrices. No fixed finite group word W, even one containing arbitrary fixed Lorentz matrices, can satisfy

    W(U(a), U(b)) = U(ab)

for all nonnegative integers a,b. This includes all fixed commutator constructions using the same additive encoding for inputs and output. A and every constant must preserve the same Minkowski metric, in the infinitesimal and finite senses respectively. A change of basis has no effect.

## A control that does multiply

In SL(3,R) encode n by U(n) = I + n E₁₃, where Eᵢⱼ has a single unit entry. Let P,Q be the negatives of the permutation matrices swapping 2 with 3 and 1 with 2 respectively, so each has determinant one. Then

    U(a)U(b) = U(a+b)
    [P U(a) P⁻¹, Q U(b) Q⁻¹] = [I+a E₁₂, I+b E₂₃] = U(ab)

with [X,Y] = XYX⁻¹Y⁻¹. These identities hold over the integers and after modular reduction. The output can immediately enter another multiplication. However, E₁₃ has rank one. For any invertible symmetric metric η, the matrix ηE₁₃ would have to be skew-symmetric to generate an isometry. A skew-symmetric real matrix has even rank. Even this one generator cannot preserve any such metric. The ambient SL(3,R) contains Lorentz subgroups, so this distinction concerns which transformations must be isometries.

## Proof of the obstruction

Take η = diag(−1,1,...) and Aᵀη = −ηA. The characteristic polynomial has opposite eigenvalue pairs because A is similar to −Aᵀ. In dimension three the polynomial is t(t²+c). In dimension four it is t⁴+ct²+d with d = det A ≤ 0 since det(ηA) is the square of a real Pfaffian. Thus the squared eigenvalues are real. If there is no nonzero real eigenvalue and A is not nilpotent, there is one imaginary pair and all remaining eigenvalues are zero. The zero eigenspace has full multiplicity because rank A is even and A is singular in that case. This gives three cases.

1. **Real expanding direction.** If A has eigenvalue λ>0, the norm of U(n²) is at least exp(λn²). A fixed word on U(n),U(n) has norm at most C exp(C′n), including inverses. Contradiction.

2. **Compact closure.** In the imaginary case A is diagonalizable. The closure K of its nonnegative powers is compact. There exist positive integers aⱼ with U(aⱼ) → I by taking differences along a convergent subsequence. Faithfulness ensures none equals I. Uniform continuity of W on K×K and W(I,U(b))=I imply U(aⱼ b) → I uniformly in b. Yet each U(aⱼ) has a nonzero rotation angle arbitrarily close to zero. A positive multiple of that angle is arbitrarily close to π, producing matrices bounded away from I.

3. **Nilpotent generator.** Nonzero nilpotent A has rank two by even rank and singularity. Consequently A³=0. Also A²≠0 because A²=0 would make the two-dimensional image of A totally null, impossible with one time direction. Hence A² is rank one, self-adjoint for η and has a null image line spanned by u. Write v♭ for vᵀη. Then A² is a nonzero multiple of uu♭.

   All such generators sharing u have form u w♭ − w u♭ with w perpendicular to u. Indeed Au=0, and the induced map on u⊥/span(u) is skew and nilpotent on a positive definite space, hence zero. Take a null vector v with u♭v=1 and w=−Av. Skewness gives the displayed formula by evaluating on u, v and their common perpendicular. Direct multiplication shows any two such generators commute. A nonzero linear combination B sharing that axis has B² = −(w♭w)uu♭ ≠ 0.

   Move all constants to the right in W. Their final product is I by setting a=b=0. Each remaining factor is exp(±aAᵢ) or exp(±bAᵢ) for a Lorentz conjugate Aᵢ. Combine consecutive factors sharing a null line and remove zero factors until neighboring lines differ. The resulting factors are I+Bᵢ+Bᵢ²/2, where Bᵢ depends linearly on a,b and is not identically zero.

   For k factors the highest homogeneous term is 2⁻ᵏ B₁²⋯Bₖ². It is nonzero as a polynomial because adjacent distinct real null lines have nonzero inner product in Lorentz signature. Thus the degree is exactly 2k. Equality on the integer grid implies polynomial equality. Since U(ab) = I + ab A + a²b² A²/2 has degree four, k=2. Its linear term vanishes, requiring B₁=−B₂, impossible for two distinct image lines of their squares. This exhausts the cases.

## Scope

This distinguishes a second-order infinitesimal bracket from exact reusable multiplication. The result concerns homogeneous Lorentz transformations with fixed constants and a faithful one-parameter matrix encoding. It leaves open extra registers, input-dependent programs, finite encodings, observables extracted from matrices, and larger microscopic algebras whose emergent symmetries preserve a Lorentz metric only in a restricted sector. It does not preclude relativistic dynamics on an arithmetic substrate.

## Including spacetime translations

The obstruction also holds in the corresponding affine Poincaré groups. Project a hypothetical one-parameter encoding and its word to the homogeneous Lorentz group. If the projected generator gives an infinite-order unit step, this contradicts the theorem. Otherwise let r be the finite order of that step. Then U(r) is translation by some nonzero vector v by faithfulness. A fixed affine word on U(ra) and U(rb) can only translate by a linear combination of a and b with fixed vector coefficients, because translations are normal and abelian and the constant product is identity. The demanded translation r ab v cannot have that form.

## Checks

Run `ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <check.py`. The exact integer tests cover 4,225 pairs, 6,561 nested products, and the nonvanishing top term for up to eight alternating null generators. These are examples. The impossibility statement rests on the proof.
