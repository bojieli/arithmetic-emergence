# Round 436 — The full Heisenberg-group spectrum, and the audit's bound corrected

Round435 named the decisive check: diagonalise the full M₀, confirm a one-dimensional kernel, find the true lightest
eigenvalue, compute tr M₀², and recompute m_σ/m_l. Done.

## The operator, built from the group rather than the code

The index set is the Heisenberg group over Z₅ with (x,y,z)·(x',y',z') = (x+x', y+y', z+z'+xy'). Right multiplication by
the two generators gives

    (1,0,0):  (x,y,z) → (x+1, y, z)          — the plain x-step
    (0,1,0):  (x,y,z) → (x, y+1, z+x)        — the y-step, twisting z by x

so **M₀ = [(2I − T_x − T_x†) + (2I − T_y − T_y†)]/8**, a 125×125 matrix.

**It cross-checks against round433's reconstruction three ways.** For y-independent fields the y-step acts as
z → z ± x, which is exactly the "hop in z by ±x" found there; at x = 0 that step acts trivially, which reproduces the
0.25-versus-0.5 diagonal split; and the off-diagonals are −1/8 throughout. The two constructions — one read off the
code's mode basis, one built from the group law — agree.

## The spectrum

**Exactly one zero eigenvalue** (one-dimensional kernel ✓), row sums exactly zero, 14 distinct values:

| μ | mult | | μ | mult |
|---|---|---|---|---|
| **0** | **1** | | 0.4522542486 | 14 |
| **0.1291940014** | **10** | | 0.4780536869 | 10 |
| **0.1727457514** | **14** | | 0.6250000000 | 8 |
| 0.2856606152 | 10 | | 0.6685517500 | 10 |
| 0.3454915028 | 4 | | 0.7719463131 | 10 |
| 0.3872358709 | 10 | | 0.7915936334 | 10 |
| | | | 0.8627641291 | 10 |
| | | | 0.9045084972 | 4 |

Both closed forms appear exactly: **(5−√5)/16 = 0.1727457514** and
**(15−√5−√(70+2√5))/32 = 0.1291940014**, the latter the true lightest, at **multiplicity 10 — matching the project's
record.**

    **tr M₀² = Σμ² = 39.0625 = 625/16 exactly**   (32·Σμ² = 1250 exactly; cf. 215/32 for the 25-cell)

## The result

    m_σ²/m_l² = Σμ²/(8π² N μ_l) = 0.03063500      N = 125
    **m_σ / m_lightest = 0.1750**
    **Yukawa range = 5.71 × the matter Compton wavelength**
    G_eff m_l² = μ_l/(4πN) = **8.2247e−5**
    Σ(m_i/m_l)⁴ = 2340.32  over **124 massive modes**

### Round435's bound of ≥ 0.202 is wrong, and this is why

The audit argued that with 624 massive modes each contributing ≥ 1, Σ(m_i/m_l)⁴ ≥ 624, hence m_σ/m_l ≥ 0.202. The sum
does grow — to 2340 here — **but the bound held G_eff m_l² fixed at its N = 25 value of 4.11e−4 while scaling the mode
count up.** In fact **G_eff m_l² = μ_l/(4πN) falls as 1/N**, and the two effects nearly cancel:

    (m_σ/m_l)² ∝ Σμ²/N :   (39.0625/6.71875) × (25/125) = 5.814 × 0.2 = **1.163**

So the ratio rises by only 16% from the 25-cell value, 0.1623 → **0.1750**, rather than to 0.202. The identity holds at
both sizes: 8.2247e−5 × 2340.32/2π = **0.030636** ✓.

**Net effect on round432:** its figure was a reduction, as it said, and the true value is slightly *larger* — but only
slightly. The window narrows from 6.16 to **5.71** Compton wavelengths, not to 5 or below.

## An unresolved discrepancy, flagged rather than smoothed

**(5−√5)/16 comes out at multiplicity 14 here, where the project records 16.** The other eigenvalue's multiplicity of 10
matches exactly, and both closed forms are reproduced, so the construction is capturing the right structure. Three
possibilities: the recorded 16 belongs to a 625-component construction rather than this 125-component one; the record is
wrong; or the project's step set differs from the two generators used here. **This is exactly the class of mismatch that
produced tonight's errors, so it is left open rather than explained away.**

Note also that 125 = |Heis(Z₅)| is the group's own order, whereas the smooth limit is described as a **625**-component
multiplet (125 × a further 5). The code's component count is C = 25·NY, i.e. 125 at NY = 5 — **so which object "the 625×625
M₀" refers to is itself unsettled**, and resolving it is the next step.

## Group-theoretic consistency

**[Standard]** Heis(Z₅) has 25 one-dimensional characters and 4 irreps of dimension 5, each appearing 5 times
(25 + 4·25 = 125). Multiplicities here are built from 10s, 14s, 8s and 4s, consistent with a mixture of character-sector
and irrep-sector degeneracies; round433's representation-theoretic prediction that the blocks are **Harper operators at
flux c/5** is what generates the irreducible 5-fold pieces.

---

## Addendum: the discrepancy resolved — M₀ is a *three*-axis Laplacian

Round404 states it plainly: *"Each residue is (x mod 5, y mod 5, w mod 5, z) … M₀ is the **three-axis** twisted cell
Laplacian divided by eight. Its north step changes the counter."* So the index set is **5⁴ = 625** — three spatial
residues **x, y, w** plus the counter z — and **the construction above used only two axes.** That, and nothing else,
was the source of the multiplicity mismatch.

    **M₀ = [(2I − T_x − T_x†) + (2I − T_y − T_y†) + (2I − T_w − T_w†)]/8**
    T_x: x → x+1        T_y: y → y+1, z → z+x  (the north step, twisting the counter)        T_w: w → w+1

### It reproduces the project's record exactly

| | computed | project's record |
|---|---|---|
| zero modes | **1** | one-dimensional kernel ✓ |
| (5−√5)/16 = 0.1727457514 | **multiplicity 16** | **16** ✓ |
| (15−√5−√(70+2√5))/32 = 0.1291940014 | **multiplicity 10** | **10** ✓ |
| massive modes | **624** | ✓ |

The arithmetic of the fix was predictable before running it: a free w-axis contributes eigenvalues
{0, 0.1727457514, 0.1727457514, 0.4522542486, 0.4522542486}, and since the axes commute the eigenvalues add. So
(5−√5)/16 collects **14** (from μ_2axis = 0.17275 with ν_w = 0) **plus 2** (from the *kernel* μ_2axis = 0 with
ν_w = 0.17275) = **16**, while 0.1291940014 collects 10 and nothing else, since no ν_w can reach it from below.
**Both recorded multiplicities follow.**

### The true figures

    **tr M₀² = 410.15625 = 13125/32 exactly**  (= 3·5⁴·7/32 ; 32·tr = 13125)
    lightest nonzero μ = 0.1291940014, multiplicity 10
    **m_σ / m_lightest = 0.2536**
    **Yukawa range = 3.94 × the matter Compton wavelength**
    G_eff m_l² = μ_l/(4πN) = **1.6449e−5**        Σ(m_i/m_l)⁴ = 24573.4

### Consequences

1. **The window is narrower than any earlier estimate**: 6.16 (25-cell) → 5.71 (two-axis 125) → **3.94** (the real
   operator). Each refinement moved the same way.
2. **Round435's instinct was right even though its bound was not.** It argued the ratio must exceed 0.202; the bound's
   derivation was invalid (it held G_eff m_l² fixed while scaling the mode count), but **the true value, 0.2536, does
   exceed it.** Being wrong about the reason and right about the direction is worth recording as such.
3. **Round435's §3 constraint tightens.** Fitting a Schrödinger–Newton object inside the Yukawa range was already
   marginal at R < 6.2/m; at **R < 3.94/m** it is harder still, so the conclusion that no controlled
   Schrödinger–Newton regime survives the one-loop lifting is strengthened, not weakened.
4. **The 625-versus-125 question is closed.** The code's C = 25·NY counts something else; the smooth limit's 625-vector
   is 5⁴, three spatial residues and one counter, exactly as round404 says.

### Independent confirmation: the 972 Planck lengths follows exactly

The project records the force range as **972 Planck lengths**, via its own relation G m_σ² = tr(M²)/32π³N². Feeding in
the three-axis trace:

    tr M₀² = 13125/32 = 410.15625
    G m_σ² = 410.15625/(32π³ · 625²) = 1.058253e−6
    m_σ ℓ_P = √(G m_σ²) = 1.028714e−3
    **range = 1/(m_σ ℓ_P) = 972.09 Planck lengths**   — against the recorded **972**, agreeing to **0.009%**

**So the operator is confirmed three independent ways**: multiplicity 16, multiplicity 10, and the 972 — none of which
a two-axis build reproduces. The construction, the project's record, and the article's figure are mutually consistent.

Note that the two range statements are in different units and are both correct: **3.94 matter Compton wavelengths** and
**972 Planck lengths** describe the same m_σ, the ratio being m_lightest ℓ_P ≈ 1/247.
