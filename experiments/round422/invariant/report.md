# R422 / X4 — the published boost amplitude is a convention; two origin-free replacements; the seam monitor

Host `cloudml2:/tmp/boost398.ebJkscJO`. Code = R398's `ops.cu` plus an origin shift in `observe`, a single-density
kernel (energy density and dK/dq), and a boost-flow momentum kick. Saved by the coordinator; the harness blocked the
lane from writing this file. Everything else is on disk beside it: `protocol.md` (predictions fixed before production,
with a dated addendum for the round411 warning), `ops422.cu`, `gpu422.py`, `analyze.py`, `wigner_cpu.py`,
`queue422.sh`, `host`, `r422_analysis.txt`, and 40 raw outputs in `data/`.

**Validation gate passed.** h=1/16, dt=1/32, box 18, origin unshifted, t=64 gives 1.7903915568e-06 against R416's
1.7903915568421025e-06 — every printed digit; rotation 6.6967161501e-06, momentum 8.7146580343e-06. The box-12
sequence (2.8199e-5, 7.9970e-7, 8.5598e-6, 2.1255e-5 at h=1/8,1/16,1/24,1/32) and the box-24/box-30 controls (box 30
equals box 18 at h=1/12 to ten digits) all reproduce. One bug found on the way: the angular-momentum weight must be the
*perpendicular* coordinate; the first version used the parallel one and gave a rotation residual 30000x too large,
which is how it was caught.

## Headline: the amplitude is entirely convention

At the same spacing, box, configuration and time, the published statistic has a zero and a pole within 2% of the box
width of the origin that was used. Measured at h=1/16, box 18, t=64, origin shifted by a along the diagonal
(L = 576.25, R = 32):

| a | a/R | statistic |
|---|---:|---:|
| −11.9745 (−2.078% L) | −0.374 | **3.1522e-03** |
| −11.525 | −0.360 | 5.0067e-05 |
| −5.8775 | −0.184 | 2.4403e-08 |
| **−5.8374** | **−0.182** | **1.0570e-09** |
| −5.7625 | −0.180 | 4.7420e-08 |
| **0 (box centre, published)** | 0 | **1.7904e-06** |
| +L/8 | +2.25 | 1.3600e-06 |
| +L/4 | +4.50 | 7.1041e-07 |
| +L/2 | +9.00 | 5.0476e-06 |
| −L/8 | −2.25 | 6.4825e-06 |
| −L/4 | −4.50 | 8.4638e-06 |
| −L/2 | −9.00 | 1.2779e-05 |

Six orders of magnitude from relabelling where x = 0. The structure is exactly what R415 proved: numerator eps(a) an
exact quadratic, normaliser K_w(0)+aE exact linear, zero at a = −5.8374, pole at a = −11.98232 — which is the field's
own energy centroid K_w(0)/E(0) = 11.98232. Shifting by under a fifth of a profile width makes the number 1700x
smaller; under two fifths, 1760x larger. **The exponent is untouched.**

## 1. Measuring the convention

**1.1 The exact quadratic law (P1) — confirmed.** eps(0), eps(L/8), eps(L/4) predict eps(L/2) by Newton forward
difference with no fitting, at every spacing, box, seed and time: relative misfit 1.3e-10 (box 18 h=1/16), 3.9e-10
(h=1/20), 9.2e-11 (box 24), 7.5e-11 (box 12), and 5.0e-13 at t=192 where the diagnostic is destroyed. Target was 1e-8.
The law holds where the diagnostic is meaningless too — it is algebra, not physics.

**1.2 R415's slope coefficient — right at t=0, wrong at t=64.** Box 18, h=1/16: at t=0, slope/E = 1.6033e-8 against
momentum residual 6.6672e-9, ratio 2.40 (R415's estimate 2.6, 8% agreement). At t=64 the ratio is 0.401. The quadratic
term R415 could not pin down dominates at t=64 (−108.3 against +42.9 linear and +0.915 constant at a = L/2), which is
why the statistic dips at a = L/4 instead of rising. **This lane's own prediction P1 was consequently 14x off**
(predicted 1.96e-5 at a = L/8, measured 1.360e-6). The qualitative claim was an understatement, not an overstatement.

**1.3 The exponent is convention independent — seven spacings x four origins** (box 18, seed 0, dt=1/32, t=64;
absolute values first, per the round411 instruction):

| h | a=0 | a=L/8 | a=L/4 | a=L/2 | rotation | momentum |
|---|---:|---:|---:|---:|---:|---:|
| 1/12 | 5.6517e-06 | 4.2872e-06 | 2.2045e-06 | 1.5802e-05 | 2.1020e-05 | 2.7344e-05 |
| 1/14 | 3.0529e-06 | 2.3178e-06 | 1.2032e-06 | 8.5790e-06 | 1.1394e-05 | 1.4825e-05 |
| 1/16 | 1.7904e-06 | 1.3600e-06 | 7.1041e-07 | 5.0476e-06 | 6.6967e-06 | 8.7147e-06 |
| 1/18 | 1.1181e-06 | 8.4955e-07 | 4.4568e-07 | 3.1591e-06 | 4.1884e-06 | 5.4507e-06 |
| 1/20 | 7.3375e-07 | 5.5763e-07 | 2.9341e-07 | 2.0764e-06 | 2.7516e-06 | 3.5809e-06 |
| 1/22 | 5.0124e-07 | 3.8056e-07 | 2.0184e-07 | 1.4219e-06 | 1.8812e-06 | 2.4482e-06 |
| 1/24 | 3.5396e-07 | 2.6879e-07 | 1.4272e-07 | 1.0048e-06 | 1.3292e-06 | 1.7298e-06 |

Local exponents: a=0 gives 3.995–3.999; a=L/8 gives 3.990–4.009; a=L/4 gives 3.925–3.984; a=L/2 gives 3.962–3.990;
rotation and momentum give 3.971–3.992. **Every origin gives 4.00; the spread is a flat factor 7.1 at every spacing.**

**1.4 Floor check (round411's caution), done before declaring any exponent.** Two-term fit |a h^4 − b h^p| over all
seven spacings, p scanned:

| quantity | p | a | b | misfit | pure-h^4 misfit |
|---|---:|---:|---:|---:|---:|
| nested a=0 | 6.05 | 0.11751 | 0.0521 | 4.6e-06 | 2.1e-03 |
| rotation | 6.05 | 0.44261 | 1.1 | 3.2e-05 | 1.2e-02 |
| momentum | 6.15 | 0.57594 | 1.87 | 1.7e-05 | 1.2e-02 |
| nested a=L/2 | 5.65 | 0.33597 | 0.501 | 5.5e-04 | 1.7e-02 |

The subleading term is **h^6 with the same sign**, not an opposite-sign low power; local exponents approach 4
monotonically from below rather than scattering; a = 0.11751 reproduces R415's 0.11738 to 0.1%. **No sign of round411's
two-term floor in this box over the range 3.5e-7 to 2.7e-5.** The two diagnostics that do reach a floor are the new
ones below, and both are reported with it.

## 2. Two origin-free diagnostics

**2.0 Origin-freedom checked numerically.** The second central moment tensor recomputed at an origin shifted by L/4 in
every run: largest relative change in any component, over all runs and times, 1.8e-14. zeta is exactly origin free by
construction (E taken at the same time, so Xbar(a) = Xbar + a cancels identically).

**2.1 zeta — and its main finding: it is time-step limited, not spacing limited.** At dt=1/32 it reads 7.33, 7.56,
7.68, 7.75, 7.80, 7.82, 7.84 (x1e-6) at h=1/12…1/24 — flat, local exponent −0.2 to −0.02 — and 1.4083e-5 at h=1/4
against 1.4087e-5 at h=1/16 (t=2). Halving dt divides it by 4.26, again by 3.84 (7.68278e-6, 1.80265e-6, 4.69961e-7 at
dt=1/32, 1/64, 1/128, h=1/16, t=64). This is structural: zeta integrates motion in time and sees the velocity-Verlet
O(dt^2) error directly, where the three published residuals are snapshot identities and move by only 9.2e-5 relative on
halving dt.

Its spacing part, extracted two independent ways: (a) differencing in h at fixed dt, which kills the h-independent dt^2
term — the h^4 coefficients from six consecutive pairs are bx = −0.70106, −0.70433, −0.70644, −0.70788, −0.70891,
−0.70968 and bw = +0.53929 … +0.54616, **constant to 1.2%** over a factor of two in spacing, drifting monotonically as
a single h^6 correction would; (b) Richardson in dt on the two components separately.

| h | h^4 part of zeta (t=64), h-differencing | dt extrapolation | ratio |
|---|---:|---:|---:|
| 1/16 | 4.2373e-07 | 4.2604e-07 | |
| 1/20 | 1.7445e-07 | 1.7505e-07 | 2.429 (pred 2.4414) |
| 1/24 | 8.4348e-08 | 8.4610e-08 | 2.068 (pred 2.0736) |

Two routes agree to 0.3–0.5%; h^4 holds to 0.5%. **The energy centroid moves uniformly at P/E to 4.24e-07 of a profile
width over 64 time units at h=1/16, falling as h^4.** Scope limit: at the project's dt the raw zeta is 18x its own
spacing part, so it must never be quoted without a dt ladder or the h-differencing.

**2.2 The Wigner rotation.** Boost flows generated by K_x and K_w (exactly splittable: K_t = ∫t p^2/2 + ∫t·potential),
symmetric Strang step composed to Yoshida fourth order over msub substeps; relative rotation of the second central
moment tensor against xi_x xi_w. Three things were settled before use (`wigner_cpu.py`, then on the production
lattice): (i) the sign is +xi_x xi_w in the convention phi = (1/2)atan2(2C_xw, C_xx − C_ww), with the J-flow separately
checked to rotate the same tensor by −s; (ii) the raw order-difference carries an **odd-in-xi** term of relative size
about 7.5e-3·xi — the [G,D] BCH term, an O(xi^3) residual boost that tilts the principal axis — removed exactly by
averaging the (+,+) and (−,−) sign combinations; (iii) a **stability bound** xi|x|/h ≲ 1 (xi = 1/8 and 1/16 give
garbage); with 4 substeps, xi ≤ 3e-4 is safe and msub = 4, 8, 32 agree to 2e-9.

Sign-averaged, t=64, box 18, seed 0, xi=1.5e-4:

| h | Wigner error | ratio | h^4 |
|---|---:|---:|---:|
| 1/12 | −1.95132e-05 | | |
| 1/14 | −1.05752e-05 | 1.8452 | 1.8526 |
| 1/16 | −6.21890e-06 | 1.7005 | 1.7060 |
| 1/18 | −3.88110e-06 | 1.6024 | 1.6018 |
| 1/20 | −2.54253e-06 | 1.5265 | 1.5242 |
| 1/22 | −1.72693e-06 | 1.4723 | 1.4641 |
| 1/24 | −1.21056e-06 | 1.4266 | 1.4163 |

End to end 16.12 against 16: **exponent 4.011 over a factor of two in spacing**, consecutive ratios to 0.04–0.7%. The
error is negative (the lattice rotation is slightly short of the rapidity product); its magnitude at h=1/16, 6.22e-6,
sits 7% below the rotation residual 6.70e-6 — the right company, since both test {K_x,K_w} = J.

Controls. **Box**: at h=1/12 the angle itself is 8.999923914275e-08 (box 18) against 8.999923928091e-08 (box 30), nine
figures; the derived error is −1.9513e-05 against −1.9521e-05, five figures; at h=1/16 box 18 and box 24 agree to four
figures, at h=1/20 to three. **Time step**: dt=1/32 and 1/64 agree to six figures. **Seed**: seed 1's prefactor is
0.758 and 0.752 of seed 0's at h=1/16 and 1/20 (against 1.88 for the nested statistic — the two weight the
configuration differently), with its own h-ratio 2.463 against 2.4414. **xi**: 1.5e-4 and 7.5e-5 agree to 0.1% at
h=1/16; at 3.75e-5 the signal (angle 1.4e-9) hits the reduction floor and moves 2%. **Floor about 1e-8 in the error**,
set at t=0, where the sign-averaged value is +1.05e-7, +1.6e-8, +9.0e-9 at xi=3e-4, 1.5e-4, 7.5e-5 and is h-independent
to three figures across h=1/16, 1/20, 1/24 — that is, at t=0 the lattice signal (about 5e-9) is at or below the floor
and only t >= 16 are measurements. **That is round411's floor arriving exactly where predicted, reported as a floor.**

## 3. The seam monitor

|{K_x,P_x}/E − 1| with {K_x,P_x} = Σ(xf+A)(−∂_x q) − Σ(xp)(∂_x p), exactly as `brackets.py`. Reported for every run and
every observation time; |{K_x,P_w}/E| alongside, 1e-19 to 1e-16 throughout.

**Clean box:** box 18 and box 24, every spacing and every time with the field off the boundary: **2.2e-16 to 1.1e-15**
— two orders better than R415's quoted 7e-14, flat in t and h.

**What the edge power fraction cannot see, measured.** Box 12, t=0, refining 4x:

| h | seam monitor | edge power fraction | nested at t=64 |
|---|---:|---:|---:|
| 1/8 | 1.855e-12 | 4.6835e-10 | 2.8199e-05 |
| 1/16 | 7.732e-12 | 5.1217e-10 | 7.9970e-07 |
| 1/24 | 1.766e-11 | 5.1885e-10 | 8.5598e-06 |
| 1/32 | 3.164e-11 | 5.2229e-10 | 2.1255e-05 |

The edge fraction is **constant to 11%** across the whole refinement; the monitor grows 17.1x = **h^(−2.04)**, the
single [G,x] commutator's counting, while the contamination drives the nested residual non-monotonically over a factor
of 35. R416's error, measured directly.

**Right gate in time too.** Box 18, h=1/16: the monitor reads 4.4e-16 to 1.1e-15 through t=128 (where the h^4 law still
holds) while the edge fraction climbs ten orders (2.4e-21 to 1.14e-11) with nothing wrong; then the monitor jumps eight
orders at t=192 (2.908e-08) exactly when the residual is destroyed (0.787), and to 0.2398 at t=256. Box 24 closes it:
the monitor stays at 4.4e-16 through t=192 and the nested residual there is a physical 2.6383e-05 against box 18's
contaminated 0.787 — **at box 24 the position-weighted diagnostic is trustworthy to t=256, four times longer than at
box 18.**

**Where P3 missed:** predicted >1e-6 at t=192 and >1 at t=256; measured 2.908e-08 and 0.2398, one to two orders low.
R415's calibration was at R=8, h=0.5, box 12; the prefactor does not transfer, only the jump and the h^(−2) law. The
usable gate is relative to the solver's own clean floor: clean is 1e-15 here, and above about 1e-12 is contamination —
on which box 12 fails at every spacing from 1/16 down and marginally at 1/8, while boxes 18 and 24 pass everywhere the
field is off the boundary.

## Verdict

- **Part 1: established, stronger than asked.** The amplitude is 100% convention; the exponent is 4.00 at every origin
  over seven spacings.
- **Part 2: established, with a stated floor for one of the two.** Both fall as h^4 with the momentum residual's
  exponent (zeta to 0.5%, Wigner end-to-end 4.011) and are box independent. zeta is dt-limited by 18x at the project's
  dt; the Wigner error has a floor near 1e-8, so it is a measurement for t >= 16 and a bound at t = 0.
- **Part 3: established, one prediction missed on magnitude.**

**Contradictions with earlier rounds.** (a) R415's slope coefficient 2.6 holds at t=0 (2.40) and not at t=64 (0.401);
this lane's P1 inherited that and was 14x off. (b) R415's "the edge power fraction cannot see this" needs qualifying —
between box 12 and box 18 it differs by twelve orders, so it is not blind to the seam's *presence*; it is blind to its
*spacing dependence* (flat to 11% over 4x) and actively misleads in time. (c) R416's "edge fraction near 4e-9 in every
run" is the box-12 value: box 18 reads 1e-21 and box 24 reads 1e-36.

## The sentence the article should use, replacing the absolute percentage in section 25

> On the lattice the nested boost identity is violated, and the violation falls as the fourth power of the spacing:
> measured over seven spacings from h = 1/12 to h = 1/24 in a box verified converged at 18, 24 and 30 widths, the
> consecutive ratios agree with a fourth power to between 0.04% and 0.7%, and the exponent is 4.00. No amplitude is
> quoted for that residual, because it has none: it is divided by a boost charge that depends on where the spatial
> origin is placed, and moving the origin by less than a fifth of the field's own width sends the same measurement from
> 1.1e-9 to 3.2e-3, through a zero and a pole, while leaving the exponent unchanged in the third digit. What can be
> quoted is origin free: the Wigner rotation produced by two perpendicular boosts of the lattice field agrees with the
> product of their rapidities to 6.2 parts in a million at h = 1/16, and that disagreement also falls as the fourth
> power of the spacing.

If a single number is wanted it is **6.2e-6 at h = 1/16, falling as h^4** (the Wigner angle), not 1.79e-6, and it must
carry its spacing, because unlike a percentage it is a statement about a particular lattice and not about the continuum
theory, where the identity is exact.

## Scope limits

One frozen analytic configuration (seeds 0 and 1 here, more queued), one massless rule, classical, t = 0 to 256, one
solver. These are symmetry identities of the evolution operator on a fixed state — not clocks, not forces, nothing
about bound objects. The Wigner diagnostic measures {K_x,K_w} = J, the second-order identity, not the nested
third-order one: it is the origin-free content of the boost algebra at the order the brief specified, and it replaces
the third-order statistic only in its role as a quotable amplitude. zeta measures {K_x,H} = P_x integrated in time.
Neither is more fundamental than the rotation and momentum residuals, which already have fixed normalisers; what they
add is immunity to a change of origin. The h^(−2) law of the seam monitor was measured at t=0 (initial-data seam
contact); by t=64 the monitor is about 1.25e-11 in box 12 independently of h, because the evolved tail dominates the
contact.

## Replay

    PYTHONPATH=lib13 CUDA_VISIBLE_DEVICES=<gpu> python3 gpu422.py <h> 0 <dt> <box> [seed] \
        [tmax=128] [wig=0,16,64] [xi=1.5e-4,7.5e-5] [msub=4] [shifts=0,0.125,0.25,0.5]

`shifts` are fractions of L = n·h applied to both spatial components (as in `origin.py`); `wig=99` disables the flows.
`python3 analyze.py <dir>` regenerates `r422_analysis.txt`. Wigner sign and xi calibration:
`python3 wigner_cpu.py 8 0.5 12 4` (CPU, numpy only). Key files in `data/`: `r422_validate_h16.txt`; origin scans
`r422_h16_{negshift,zeroshift,zero2,pole}.txt`; ladder `r422_h{12,14,16,18,20,22,24}_b18.txt`; dt ladder
`r422_h16_dt{64,128}.txt`, `r422_h{20,24}_dt64.txt`; boxes `r422_b24_h{16,20,24}.txt`, `r422_b30_h12.txt`; seam
`r422_b12_h{08,16,24,32}.txt`, `r422_h20_b12_seam.txt`; long time `r422_h16_long.txt`, `r422_b24_long.txt`; Wigner
convergence `r422_wig_h{12,16,20,24}_m8.txt`, `r422_wig_h16_m32.txt`.

## Queued

Four sequential queues (`queue422.sh` with `qlong{1,5,6,7}.txt`) on GPUs 1, 5, 6, 7, co-existing with the other lanes
(nothing killed; the cards were at 100% utilisation from other jobs throughout and only free memory was used), each
list repeated three times — well over eight hours per card: a box x spacing x seed sweep (boxes 18/24/30, h=1/12…1/24,
seeds 0,1,2,6,7) at t=128 with the Wigner angle at t=0,64,128; long-time runs at boxes 24 and 30 to t=256; a dt ladder
to dt=1/512 at h=1/16,1/20,1/24, turning section 2.1's two-point Richardson into a converged dt-to-zero limit; fine
origin scans through the zero and the pole at h=1/12,1/14,1/18,1/20,1/22,1/24; and a box-12 seam ladder at seven
spacings and three seeds to tighten the h^(−2.04) exponent. Results appear as `r422_{A,B,C,D,E,F,G}_*` in the host
directory and `analyze.py` already consumes them.
