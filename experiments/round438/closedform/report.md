# Round 438 — The complete spectrum of M₀ in closed form

Round435's audit listed "the exact Harper-block spectrum, **if they verify**" as one of only three results that survive
as genuinely model-specific. This closes that conditional: **every eigenvalue is now given in closed form and verified
to machine precision.** The project previously knew two of them.

## The blocks

M₀ commutes with counter translations, so it is block-diagonal by counter momentum k, with blocks (round433, round436)

    Mr(k) = [diag(4 − 2cos(2πk x/5)) − U − Uᵀ]/8 ,   U the 5-cycle

a **Harper operator at flux k/5**. Blocks k = 3,4 are the complex conjugates of k = 2,1 and carry identical spectra, so
k = 0,1,2 exhaust the distinct cases. Working with 8·Mr(k) to clear denominators:

    8·Mr(0):  λ⁵ − 10λ⁴ + 35λ³ − 50λ² + 25λ  =  **λ(λ² − 5λ + 5)²**   — factors completely
    8·Mr(1):  λ⁵ − 20λ⁴ + 150λ³ − 520λ² + (1635 − 5√5)/2 · λ − (450 − 10√5)
    8·Mr(2):  λ⁵ − 20λ⁴ + 150λ³ − 520λ² + (1635 + 5√5)/2 · λ − (450 + 10√5)

**The k = 1 and k = 2 polynomials are Galois conjugates**, differing only in the sign of √5 — as they must be, since
complex conjugation on the counter character exchanges the two flux values while fixing Q.

## The eigenvalues, in units of M₀ itself

| block | eigenvalues |
|---|---|
| **Mr(0)** | 0, and **(5 ± √5)/16 each twice** |
| **Mr(1)** | **(5 + √5)/16** ; **(15 − √5 ∓ √(70 + 2√5))/32** ; **[5 ± √((5 + √5)/2)]/8** |
| **Mr(2)** | **(5 − √5)/16** ; **(15 + √5 ∓ √(70 − 2√5))/32** ; **[5 ± √((5 − √5)/2)]/8** |

Verified against `eigvalsh` for both non-trivial blocks: **all ten match to ≤ 1.8e−15.**

### The structure

**[Theorem] Each Harper quintic has exactly one root in Q(√5) and four nested-radical roots**, the latter falling into
two Galois-conjugate pairs — one pair with sum (15 ∓ √5)/16 and the other with sum 5/4 exactly. The k = 0 block is
degenerate by contrast: it factors completely over Q(√5), with every nonzero eigenvalue doubled, because at zero flux
the Harper operator is just the plain 5-ring Laplacian.

### Where the project's two known values sit

    **(5 − √5)/16 = 0.1727457514**  — the **Q(√5) root of Mr(2)**
    **(15 − √5 − √(70 + 2√5))/32 = 0.1291940014**  — the **lowest nested root of Mr(1)**

So the two values the project had identified are *not* of the same kind: one is the rational-field root of one block,
the other the smallest nested root of the conjugate block. That they were found first is natural — they are the two
smallest nonzero eigenvalues in the whole spectrum — but they are structurally unrelated, which is worth knowing when
looking for patterns among them.

## Assembling the full 625 spectrum

Round436 established that M₀ is the **three-axis** Laplacian on 5⁴ indices, with only the north step twisting the
counter. The w axis is plain, so it contributes the Mr(0) values additively and the full spectrum is

    μ_625 = μ_{xy}(k) + ν_w ,   ν_w ∈ {0, (5−√5)/16, (5−√5)/16, (5+√5)/16, (5+√5)/16}

which is what produces multiplicity **16** for (5−√5)/16 (fourteen from μ with ν = 0, two from the kernel with
ν = (5−√5)/16) and **10** for the lightest. Both match the project's record.

## What this adds

1. **The audit's conditional is discharged** — the spectrum is exact, explicit, and verified, so the first of its three
   surviving model-specific results now stands unconditionally.
2. **The spectrum is solvable by radicals** — see §4 for the corrected account of why, and of the degrees involved.
   My first statement of this item was wrong in three ways and is superseded there.
3. **tr M₀² = 625/16** (two-axis) and **13125/32** (three-axis, round436) are now backed by closed forms rather than by
   numerics, and the 972-Planck-length range follows from the latter to 0.009%.

---

## 4. Review corrections — claims 1–5 stand, claim 6 did not

An independent review checked all of the above with exact arithmetic over Q(√5) (no sympy available; `Fraction` pairs
for K = Q(√5) and pairs over K for the nested radicals, with exact zero tests throughout). **The characteristic
polynomials, the ten closed forms, the one-K-rational-root-per-quintic count and the pair sums are all confirmed
exactly.** My claim about *why* the quintics are solvable was wrong. All corrections below I then re-verified myself.

### Confirmed, and sharper than I stated

**Mr(3) = Mr(2) and Mr(4) = Mr(1) as matrices, not merely isospectral** (max difference 1.7e−16), since cos is even and
3 ≡ −2, 4 ≡ −1 mod 5.

**The exact factorisation over K** (k = 1, in 8·Mr units; k = 2 is its conjugate), verified to 2.8e−13:

    P₁ = (λ − (5+√5)/2) · (λ² − (15−√5)/2·λ + (10 − 2√5)) · (λ² − 10λ + (45−√5)/2)

**A much cleaner form for four of the roots.** Since **√((5 ± √5)/2) = 2 sin(2π/5) and 2 sin(4π/5)** — verified to
1e−12 — the pair I wrote as [5 ± √((5+√5)/2)]/8 is simply

    **(5 ± 2 sin(2πk/5))/8**

and that field is the real subfield of Q(ζ₂₀). The nested radical was correct but needlessly opaque.

**The K-rational root is not new.** (5 ± √5)/16 are *already* eigenvalues of Mr(0). **In the full 25-dimensional
spectrum each has multiplicity 4** — two from k = 0, one each from the conjugate pair — which I verified directly. §2's
"exactly one root in Q(√5) per quintic" is true but describes a root the spectrum already contained, and the degeneracy
structure follows from that coincidence.

### Claim 6 was wrong in three ways

| what I wrote | what is true |
|---|---|
| "every eigenvalue lies in a degree-4 extension of Q(√5)" | **each eigenvalue is quadratic over K.** Degree 4 is the *splitting field* of one quintic over K; the full spectrum's splitting field is degree 8 over K and 16 over Q |
| "the Galois group over Q" | **undefined** — the quintics' coefficients are not rational. The Q-object is the degree-10 product P₁P₂, which factors as (λ²−5λ+5)(λ⁴−15λ³+75λ²−140λ+80)(λ⁴−20λ³+145λ²−450λ+505) |
| "follows from the Galois pair structure" | **backwards.** The pairs r ± √s are a *consequence* of a symmetry factorisation, not its cause. Each quintic's group over K is **C₂ × C₂** |

**Also incomplete:** pair *sums* lying in K does not put the roots in a quadratic extension — the pair *products* must
too. They do ((5∓√5)/32 and (45∓√5)/128), but §2 never said so, which left the argument with a gap I had not noticed.

### The actual reason the quintics are solvable

**Reflection x → −x commutes with Mr(k)**, splitting C⁵ into even (dimension 3) and odd (dimension 2) parts. That alone
gives cubic × quadratic over K, and **solvability is then automatic because every polynomial of degree ≤ 4 is
solvable.** No pair structure is needed; the quintic was never really a quintic. Refining it, **Fourier (Aubry)
self-duality** — F_k e_x = 5^(−1/2) Σ_y ω^(kxy) e_y commutes with 8·Mr(k), with F_k² the reflection — splits the space
into sectors of dimensions (2,1,1,1) for k = 1 and (1,2,1,1) for k = 2: the one-dimensional ±1 sector carries the
K-rational root, the ±i sectors carry the sum-5/4 pair, and the two-dimensional sector carries the √(70±2√5) pair.

### "Nothing special about 5" is false — withdrawn

Solvability by quadratics requires every Fourier sector to have dimension ≤ 2. The sectors have dimensions ≈ p/4, so
**this holds only for p = 5 and p = 7**; the degree-≤4 guarantee runs out by p = 13, and at p = 17 a five-dimensional
sector appears. **What generalises is the symmetry mechanism (reflection plus Fourier duality), not the solvability.**
The review did not compute the p ≠ 5 cases, so whether the larger sectors are genuinely non-solvable is unverified —
but the claim as I wrote it is unsupported either way, and the p = 5 result is a small-prime accident rather than
a structural feature of the construction.

> **The lesson is the same one §§4–8 of round437 taught on the numerical side**: the result was right and my account of
> *why* was decorative. Claims 1–5 were computations, and they held; claim 6 was an interpretation layered on top, and
> it did not.

## 5. Cross-check: rounds 436 and 438 agree, and the operator factorises

Built the two-axis 125 operator from scratch and added the plain w-axis spectrum, to test round436's figures against the
closed forms. **Because the w axis carries no twist, the full operator factorises:**

    **M₆₂₅ = M₁₂₅ ⊗ I_w + I₁₂₅ ⊗ L_w** ,  L_w = (2I − T_w − T_w†)/8 ,  spec L_w = {0, (5−√5)/16 ×2, (5+√5)/16 ×2}

so the 625 spectrum is the **sum-set** of the two. That is a cleaner statement than "the three-axis build", and it makes
the multiplicities arithmetic rather than numerical.

| quantity | computed | round436 |
|---|---|---|
| 125: zero modes | 1 | 1 ✓ |
| 125: mult of (5−√5)/16 | 14 | 14 ✓ |
| 125: mult of lightest | 10 | 10 ✓ |
| 125: tr M² | **625/16 exactly** | 625/16 ✓ |
| 625: mult of (5−√5)/16 | **16** | 16 ✓ |
| 625: mult of lightest | 10 | 10 ✓ |
| 625: tr M² | **13125/32 exactly** | 13125/32 ✓ |

The multiplicity 16 decomposes exactly as predicted in round436: **14** (μ = (5−√5)/16 with ν_w = 0) **+ 2** (μ = 0 on
the kernel, with ν_w = (5−√5)/16 at its own multiplicity 2). **Nothing here was fitted or searched** — the 625 figures
follow from the 125 spectrum plus a 5-point Laplacian.

**No conflict with §4's multiplicity-4 finding.** That concerns the **25-dimensional (x,z) operator**, where (5±√5)/16
each appear 4 times; the 14 and 16 above belong to the 125- and 625-dimensional operators. Three different objects,
three different multiplicities, all consistent.
