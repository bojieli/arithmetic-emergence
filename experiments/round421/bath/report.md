# Round 421 / bath — does the flat direction survive matter, and does kinetic energy gravitate?

Experiments X5 and X3 of the round415 ranked plan, plus the two mid-lane additions the coordinator
asked for (X5-C the periodic/isolated contrast, X5-D the background dependence of the drift law).

**Verdicts, stated first.**

1. **The flat direction survives matter exactly.** Not approximately: the energy and every component of
   the force vanish identically (`0.000e+00`, not a small number) on a uniform shift of any amplitude, at
   every lattice spacing, at every background, and in the full 3D lattice as well as in the reduced
   sector. Matter does not lift it; matter *tilts* it. The response of the uniform mode to a long-wave
   source shows **no screening mass**: in vacuum `m^2 = 0` to the machine floor (`|m^2| < 2e-10`, i.e. any
   screening length exceeds `7e4` sites), and with matter present the measured shift has the **wrong
   sign for screening** when the matter is at rest (`m^2 = -2.11 e_bath`), becoming positive only once the
   matter is relativistic. The gating conjecture of round413 2.5 closes on the **drift branch**, as the
   coordinator anticipated from round410.
2. **Kinetic energy does not gravitate — unbound kinetic energy, that is.** The single number
   `chi = sigma_bar/e = Mhat/omega^2 = 1/gamma^2` governs everything, and it was pre-registered mode by
   mode. A bound body at rest gravitates in full (`chi = 0.99965` against a predicted `1`); free radiation
   gravitates by the lattice artefact alone (`chi = 1.2518e-3` against a pre-registered `1.2509e-3`, four
   decades confirmed with both power laws); and in an equal-energy comparison, adding radiation to a packet
   adds `dQ/dE = 1.30e-3` of charge against the pre-registered `1.25e-3` and GR's `1`. Round419 claim 4 and
   round415 2.3 are **both right, about different configurations**, and the dial between them is `1/gamma^2`.
3. **Neither result undermines the dilaton reading. Both sharpen it, and one of them is a problem for the
   phenomenology rather than for the reading.** The flat direction is exactly the dilaton's scale
   invariance, and the theorem the coordinator supplied (Euler on a degree-four homogeneous potential)
   makes the masslessness unavoidable rather than accidental — the measurement is now a consistency check
   that passes at the machine floor. The trace coupling is exactly a dilaton coupling: what sources the
   amplitude is `T^mu_mu`, not the energy, as directly confirmed by a neutral *massive* bath drifting at
   the full rate while an equal energy of radiation drifts 40 000 times slower. The difficulty is the one
   round410 found and this lane now quantifies: with the background free, a trace in a periodic box rolls
   it away and nothing restores it, because there is no restoring force to have. That is a cosmological
   problem for the model (a massless dilaton coupled to the trace with gravitational strength is excluded
   observationally), not evidence against reading the mode as a dilaton.

---

## 1. Pre-registration

`protocol.md` sections 1-3 were written before any production run, and `predict.py` (whose output is
`predict.txt`) computed every quoted prediction from `cfg.py`, the same configuration table `run.py`
reads, so a prediction and the run it describes cannot diverge. Pre-registered: the exact identity, the
master prediction `chi = Mhat/omega^2`, the X5 response tables for both hypotheses, the drift law and its
scalings, the X3 `chi` tables for radiation and for the massive band, the two power laws with their exact
ratios, and the equal-energy prediction. `protocol.md` section 4 is an amendment written later and marked
as such; it covers X5-C, X5-D, the windowed analysis of the response fit, and the 3D scope control. The
only quantity in this report whose *analysis* was chosen after seeing data is the fitting window of the
response (section 4.1), and the raw window dependence is quoted alongside every number so the choice can
be checked.

One correction to the brief, fixed in the protocol before running: the brief asked for "the lattice
figure `23.1 k^6 h^8` divided by `k^2` times a geometric factor". Dividing by `k^2` double-counts, because
`beta = M_h/G_h = Msym(kh)/(Gsym(kh)/h^2)` already carries the `1/k^2`; the correct dimensionless ratio is
`chi = 23.1 k^6 h^8` directly (equivalently `23.1 kappa^6 h^2`, `kappa = kh`). The exact symbol was used
everywhere rather than the leading term, which is why the agreement is at `2e-4` and not at the
few-percent level the leading term alone would give.

## 2. Method

The reduction that makes all of this cheap: every stencil offset satisfies `d_j = +-1 (mod 5)`
(`d_j mod 5 = 1,4,1,4,1,4,1`), so after the `+-` sum the twisted-axis part of `M_h` collapses *exactly* to
the single-step form `(2f[x,c] - f[x,c+x] - f[x,c-x])/8`. A plane-symmetric field `q[x,c]` on `Z_L x Z_5`
is therefore an exact invariant sector, and `lat.py` reproduces round413's full 3D operators on such a
field to `2.8e-16` (V0). `lat3.py` then rebuilds the operators on `L^3 x 5` with no symmetry assumption
and agrees with round413's sparse construction to `2.7e-15`, so the reduction is a convenience, not an
assumption (section 7).

The identity the lane rests on, derived here and verified to `4e-11` (V3): averaging the equation of
motion over a periodic box, and using that `M` and `G` are symmetric and annihilate constants,

    d^2<q>/dt^2 = -<q . M_h F(q)> = -sigma .

The monopole of the far field and the secular drift of the mean amplitude are the *same number* in a
periodic box, which is what lets a 1D periodic lattice measure a "far-field tail coefficient" at all. For
a normal mode this gives the master prediction

    chi = sigma_bar/e = <f M f> / <f (M+G_h) f> = Mhat/omega^2 = 1 - Ghat/omega^2 = 1/gamma^2 ,

the gravitational charge is the energy minus twice the time-averaged gradient energy. `chi = 1` for a mode
at rest, `chi -> 0` for an unbound relativistic one. One continuous dial, no assumption about which of
round419 claim 4 and round415 2.3 is right.

Validation (`validate.txt`, V0-V6, all pass): flat direction exact; neutral dispersion against the symbol
to `5e-13`; identity to `4e-11`; Bloch blocks against the dense Hessian to `1.2e-15` with exactly one zero
mode; the established spectrum reproduced, including `m2^2 = (5-sqrt5)/16 = 0.17274575` and
`omega^2 = 0.12919400` for the lowest `|charge| = 1` mode; energy drift proportional to `dt^2`.

---

## 3. X3 — does kinetic energy gravitate?

### 3.1 Free radiation (the lattice figure), pre-registered

`chi` measured against the pre-registered exact-symbol value, eight configurations spanning five decades:

| kappa = kh | h | chi predicted | chi measured | rel. |
|---|---|---|---|---|
| 0.0251327 | 1.0 | 5.802886e-09 | 5.804329e-09 | +2.49e-4 |
| 0.0251327 | 0.5 | 1.450722e-09 | 1.451083e-09 | +2.49e-4 |
| 0.0502655 | 1.0 | 3.678040e-07 | 3.678879e-07 | +2.28e-4 |
| 0.0502655 | 0.5 | 9.195102e-08 | 9.197207e-08 | +2.29e-4 |
| 0.0502655 | 0.25 | 2.298776e-08 | 2.299309e-08 | +2.32e-4 |
| 0.1005310 | 1.0 | 2.265464e-05 | 2.265482e-05 | +8.0e-6 |
| 0.1005310 | 0.5 | 5.663756e-06 | 5.663308e-06 | -7.9e-5 |
| 0.2010619 | 1.0 | 1.250917e-03 | 1.250973e-03 | +4.5e-5 |

The two power laws the brief called "the whole content of the test", as measured ratios against the exact
pre-registered ratios (the exact ratios are not 64 and 1/256 because the symbol is used, not its leading
term):

* double k at fixed h: `63.3826/63.3829 = 0.99998`, `61.5808/61.5943 = 0.99978`, `55.2188/55.2168 = 1.00004`
* halve h at fixed physical k: `0.003944/0.003944 = 1.00002`, `0.004060/0.004059 = 1.00022`,
  `0.004060/0.004059 = 1.00031`

Both laws hold in both directions to `<=3e-4`. Controls: amplitude x4, `dt`/2 and box doubling all
reproduce `chi` to `<=2e-7` relative. Energy non-conservation over these runs is `1e-14` to `2e-5`.

### 3.2 The massive |charge| = 1 band — the dial between the two readings, pre-registered

| qb*5/pi | h | chi predicted | chi measured | rel. | GR |
|---|---|---|---|---|---|
| 0 | 1.0 | 1.000000 | 0.999647 | -3.5e-4 | 1 |
| 0.25 | 1.0 | 0.840187 | 0.839376 | -9.6e-4 | 1 |
| 0.5 | 1.0 | 0.582360 | 0.582992 | +1.1e-3 | 1 |
| 0.75 | 1.0 | 0.443857 | 0.444067 | +4.7e-4 | 1 |
| 1.0 | 1.0 | 0.418255 | 0.418834 | +1.4e-3 | 1 |
| 0.5 | 0.5 | 0.258491 | 0.258311 | -6.9e-4 | 1 |
| 1.0 | 0.5 | 0.152357 | 0.152354 | -1.7e-5 | 1 |
| 0.5 | 0.25 | 0.080164 | 0.080161 | -3.2e-5 | 1 |
| 1.0 | 0.25 | 0.043003 | 0.043022 | +4.3e-4 | 1 |

Fifteen rows in all (`analyze.txt`), `chi` from 1 down to 0.043, every one within `1.4e-3` of its
pre-registered value and all of them away from the GR value except the one at rest. Controls: amplitude x4
(`+2.0e-3`), `dt`/2 (`-3.4e-4`), box doubling (`-3.5e-4`), and — the one that matters most — **the same
measurement with the background left free rather than pinned**: `chi = 0.999404` at rest and `0.417071` at
the zone boundary, i.e. the result is not an artefact of pinning the zero mode.

### 3.3 The equal-energy comparison the brief asked for

Same packet, same total energy, with and without confined counter-propagating neutral wave trains
carrying half of it (all four configurations have equal measured total energy `1.0005e-5`):

| configuration | chi predicted | chi measured |
|---|---|---|
| packet (half energy) | 0.997587 | 0.979232 |
| packet + equal-energy radiation | 0.499419 | 0.490414 |
| packet + equal-energy hot matter (chi=0.418) | 0.707921 | 0.707106 |
| radiation alone | 0.001251 | 0.001252 |

* **adding radiation: `dQ/dE = 1.299e-3`** against the pre-registered `1.251e-3` and GR's `1`.
* adding hot matter at `chi = 0.418`: `dQ/dE = 0.4348` against the pre-registered `0.4183` and GR's `1`.

The pure-radiation control (the brief's "tail must vanish to the same order") gives `chi = 1.2518e-3`
against `1.2509e-3`: the radiation tail is not zero on the lattice, it is the pre-registered lattice
artefact, to `7e-4` relative.

`chi(t)` in windows (Table 3b) shows the one real caveat: a packet left to disperse loses charge as it
goes (`0.9918` early, `0.74` by `t = 800` at the larger amplitude), because dispersal converts rest energy
into gradient energy, which is `chi` falling exactly as the master prediction says it must. The
half-amplitude packet, which disperses far less, stays at `0.966-1.009` throughout. Nothing here
contradicts round419 claim 4: a *bound* body keeps its charge, and this packet is only marginally bound.

### 3.4 The 3D continuum control (round405's radial solver)

The plane-symmetric lattice cannot carry a true `1/r` tail, so the same question was asked again in the
3D radial continuum, using round405's solver with two columns added (`mass2.cpp`): the ball-averaged
`rho-1` and the enclosed trace `int T^mu_mu 4 pi r^2 dr`. With the round382 packet (`E = 23.088`):

| run | `<E>` inside r=160 | `<-T>` inside | ratio |
|---|---|---|---|
| packet alone | 22.330 | 21.989 | 0.9847 |
| packet + neutral wave shell | 56.455 | 22.115 | 0.3917 |
| wave shell alone | 34.102 | 0.049 | 0.0014 |

**`dQ/dE` for the added radiation: `+0.0066`, `+0.0037` in two windows, against GR's `1`.** The far-field
tail coefficient `4 pi r (1-rho)` at `r = 160` is `+22.1` for the packet (consistent with round405's
`Q/E = 0.9588` measured by a completely different route) and **exactly `0.0000` for the radiation-only
run** once the wave has left the detector. A configuration of pure radiation, of more than twice the
packet's energy, leaves no static tail at all.

---

## 4. X5 — the gating conjecture

### 4.1 The static long-wave response: no screening mass

The response is measured with a static external source `J cos(kx)`, with `J` scaled so the induced
displacement is the same at every `k`, and `P = k^2 + m^2` recovered by a one-parameter fit of the exact
driven-oscillator solution. (The brief's displacement probe had to be abandoned: with a bath present the
probe-on and probe-off trajectories diverge chaotically and the difference is not the response. The
static source has no such problem — see section 6.)

**Vacuum, the pre-registered pattern reproduced exactly.** `predict.py` reproduces round413 2.4 and
round415 to all quoted digits — response `1.009041603, 1.000657612, 1.000042807` at `k = 0.2, 0.1, 0.05`,
extended to `1.000002703` at `k = 0.025` — and the production runs return `m^2 = 0.000e+00` at every `k`,
with fit residuals `2e-13` to `7e-10`. **In vacuum the screening mass is zero to the machine floor:
`|m^2| < 2e-10`, a screening length `> 7e4` sites, `> 1.4e4` probe wavelengths.**

**With a bath**, the shift is linear in the bath energy, essentially independent of `k`, and its sign is
set by the bath's `chi`. `m^2/e_bath` at the 1-period window (24 configurations, `s_*`):

| bath | chi | `m^2/e_bath` | H_lift predicts | H_flat predicts |
|---|---|---|---|---|
| cold charged, qb=0 | 1.0000 | **-2.11** | +1 | 0 |
| **neutral massive** | 0.9998 | **-2.11** | +1 | 0 |
| charged, qb=0.2*pi/5 | 0.8912 | -0.74 | +1 | +0.097 |
| charged, qb=0.4*pi/5 | 0.6773 | +0.43 | +1 | +0.219 |
| charged, qb=0.6*pi/5 | 0.5092 | +0.49 | +1 | +0.250 |
| charged, qb=0.8*pi/5 | 0.4326 | +0.58 | +1 | +0.246 |
| charged, qb=pi/5 | 0.4183 | +1.10 | +1 | +0.243 |
| neutral radiation | 0.2519 | **+0.05** | +1 | +0.188 |

Linearity in `e_bath` at `chi = 1`: `-2.106, -2.129, -2.311` at `e_bath = 1e-6, 1e-5, 1e-4` (linear to 1%
over the first decade, 10% nonlinear at the third). `k`-independence: `-2.13` at `k = 0.050` against
`-1.98` at `k = 0.101`, i.e. a mass-like constant plus a small `O(k^2)` wave-speed correction. Controls at
`chi = 1`: amplitude x4, `dt`/2, seed change, box doubling and `h` halving at fixed physical `k` all
return the same value to the quoted digits (`r_cold10_k4_L2000` reproduces `r_cold10_k8` at equal physical
`k` exactly). The window dependence is the systematic: `-2.1, -5.9, -7.5` at 1, 2 and 4 periods, i.e. the
long-wave response *grows* secularly — which is the same physics as the negative sign.

**The bound asked for.** For matter at rest — the case of the conjecture — there is no positive screening
mass: the measured long-wave self-energy is `-2.11 e_bath`, negative at every `k`, every energy, every box
and every spacing. The static response therefore does not saturate; it *exceeds* the vacuum response and
keeps growing, which is self-gravity (the Jeans branch), not screening. Taking the traceless bath as the
null, any positive screening mass is bounded by `m^2_screen < 0.05 e_bath`, and in vacuum by
`|m^2| < 2e-10` absolutely. A positive shift of exactly the `H_lift` size (`+1.0 e_bath`) is excluded by
sign and by a factor of two in magnitude.

Two things in this table are worth more than the bound. First, **the neutral massive bath gives exactly
the same shift as the charged one at the same `chi`** — the uniform mode responds to the trace, not to the
counter charge. Second, a genuine positive shift (a real screening length) *does* appear once the bath is
relativistic, with the crossover near `chi = 0.75`; the sign change is what the fixed-action argument
`m^2 = e*chi*(1-chi)` requires, but the magnitudes are 2x (cold) and 4-8x (relativistic) the naive
estimates, so the coefficients are **not** explained. That is the one open number this lane leaves
(section 6).

### 4.2 The drift rate: trace, and inverse volume

Pre-registered: `d^2<q>/dt^2 = -chi*e_bath`, with the rate halving per box doubling at fixed total bath
energy and unchanged at fixed density.

| bath | chi predicted | chi measured | `d^2<q>/dt^2` | `-chi*e` | ratio |
|---|---|---|---|---|---|
| zero | — | — | `+0.0000e+00` | 0 | exact |
| cold charged | 1.00000 | 1.00037 | -1.0000e-06 | -1.0004e-06 | 0.99963 |
| cold, 4x energy | 1.00000 | 0.99911 | -4.0001e-06 | -3.9965e-06 | 1.00090 |
| cold, 16x energy | 1.00000 | 0.99783 | -1.6002e-05 | -1.5965e-05 | 1.00226 |
| hot (qb=pi/5) | 0.41826 | 0.41571 | -4.1695e-07 | -4.1571e-07 | 1.00297 |
| **neutral massive** | 0.99928 | 0.99975 | -9.4967e-07 | -9.5014e-07 | 0.99951 |
| neutral radiation (n=32) | 0.00125 | 0.00126 | -1.2513e-09 | -1.2582e-09 | 0.99452 |
| neutral radiation (n=16) | 0.0000227 | 0.0000227 | -2.2658e-11 | -2.2440e-11 | 1.00970 |

The identity holds to `5e-9` in every run. Scalings, against pre-registered values:

* volume, at fixed total bath energy: `0.50000` and `0.50000` (predicted 0.5, two successive doublings)
* fixed-density control: `1.00000` (predicted 1.0)
* bath energy: `4.00007`, `4.00030` (predicted 4.0)

So round413 2.5 closes affirmatively on the drift branch: the drift rate is proportional to the bath trace
and to inverse volume, to 0.04-0.3 % in every run. The answer to the coordinator's "one run worth having":
**a bath confined to the neutral sector drifts at the full rate if it is massive (`chi = 0.99975`) and
40 000 times slower if it is radiation.** It is not the counter charge that sources the drift and it is
not the energy — it is the trace, and only the trace.

### 4.3 X5-C — periodic box against isolated lump (the coordinator's decisive test)

Windowed form of the identity: `d^2<q>_W/dt^2 = -T_W + B_W` with `B_W` a pure boundary term. On the
lattice (`gauss.py`, `L = 4000`, Gaussian lump of width 60, four windows), `B_W` normalized to the
time-averaged enclosed trace:

| t/R | 0.25 | 0.5 | 0.75 | 0.9 | **1.0** | 1.1 | 1.25 | 1.5 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|---|---|---|---|
| R=200 | -0.000 | -0.009 | -0.120 | -0.319 | **-0.501** | -0.682 | -0.882 | -0.992 | -1.001 | -1.001 |
| R=400 | -0.000 | -0.000 | -0.009 | -0.173 | **-0.501** | -0.828 | -0.992 | -1.001 | -1.001 | -1.001 |
| R=800 | -0.000 | 0.000 | -0.000 | -0.030 | **-0.501** | -0.971 | -1.001 | -1.001 | -1.001 | -1.001 |
| R=1600 | 0.000 | -0.000 | -0.000 | -0.000 | **-0.500** | -1.001 | -1.001 | -1.001 | -1.001 | -1.001 |

The boundary term is identically zero before the light-crossing time, is exactly half-way through its
transition **at `t = R` for all four radii**, and then cancels the trace term to `-1.001`. The window
average's acceleration goes from about 1 (in units of `-T_W`) to about 0 across the same transition. The
whole periodic box, which has no edge, keeps accelerating throughout.

In the **3D radial continuum** (`mass2.cpp`, run A, the round382 packet, no initial tail), the stronger
prediction `<rho-1>_ball = -(3M/8 pi rho_0 R^3)*min(t,R)^2` is tested directly (entries are
measured/predicted; the prediction is quadratic for `t<R` and the constant plateau after):

| R | plateau predicted | t=0.25R | 0.5R | 0.75R | 1.0R | 1.5R | 2R | 3R | 4R |
|---|---|---|---|---|---|---|---|---|---|
| 80 | -3.2536e-02 | 1.013 | 1.013 | 1.002 | 0.886 | 0.990 | 0.991 | 0.990 | 0.990 |
| 120 | -2.1823e-02 | 1.008 | 1.007 | 1.006 | 0.925 | 0.997 | 0.998 | 0.998 | 0.999 |
| 160 | -1.6404e-02 | 1.005 | 1.005 | 1.004 | 0.944 | 1.000 | 1.001 | 1.002 | 1.001 |

The ball average falls as `t^2` with the coefficient set by the enclosed trace to 0.5-1.3 %, **stops at
`t = R`, and stays stopped out to `t = 4R`**, at the plateau value predicted with no free parameter.
Independent of resolution (`h = 0.5, 0.25, 0.125`, `dt = 0.05, 0.025`) and of packet species.

**The coordinator's derivation is confirmed, in both dimensionalities and by two independent codes.**
Periodic keeps falling; isolated stops at the light-crossing time. One dimensional caveat worth recording:
in 1D the retarded field of a point source grows linearly in time, so there the window average's
*acceleration* stops at `t = R` while its velocity persists; only in 3D does it stop moving altogether,
which the radial runs show it does.

### 4.4 X5-D — background dependence, with the source held fixed

The coordinator's corrected law `rho-doubledot = -T_bar/rho` with `T_bar` held fixed in absolute terms
(`rho0.txt`):

* the flat direction is exact at every background: energy and `max|force|` are identically `0.000e+00`
  at `rho_0 = 0.5, 0.7, 1.0, 1.5, 2.0`;
* the ratio to `-e/rho_0` is `1.0001 ... 1.0005` in all ten runs, i.e. the `1/rho` law holds, not `rho_0^2`;
* **at fixed bath action**: inferred `d log|rho-doubledot| / d log rho_0 = -0.0001` (predicted 0) and
  `d log t_collapse / d log rho_0 = +0.5001` (predicted +1/2);
* **at fixed bath energy density**: `-1.0001` (predicted -1) and `+1.0000` (predicted +1).

The exponent is positive in both families. Round410's `sqrt(2/rho_0)` is the fixed-action case with the
source scaled along with the background, exactly as the coordinator diagnosed; its few-percent agreement
was with a rescaled source and is not an independent test of the `rho_0` dependence.

---

## 5. Does a falling background dissolve structure?

The coordinator asked for this in the report. In the hot-box runs the dimensionless structure *is*
preserved on the way down: in the early collapse (`d_cold_e100_long`, which reaches `<q> = -0.73`, i.e.
`rho = 0.27`) the measured `chi` falls from 1 to 0.107 and the identity error rises to `2.5e-4` — but
`chi` is normalized by the flat-frame energy, and the flat-frame masses are themselves falling as `rho`.
Run at an amplitude where `rho` stays within a few percent of 1 (`gauss.py` at `e = 1e-8`), the same
configuration tracks the law to 0.1 %. So the late-time failures in this lane are adiabaticity failing as
`rho -> 0`, not the coupling pulling objects apart, consistent with the coordinator's correction. This
lane did not measure a binding energy directly and does not claim to have settled it.

## 6. What is open, and what is not tested

* **The self-energy coefficients.** `m^2/e_bath = -2.11` at `chi = 1` and `+1.10` at `chi = 0.418` are
  solid measurements (linear in `e_bath`, reproduced across `k`, box, spacing, seed and amplitude), but
  neither matches its simple estimate: the Jeans term is 2.1x the naive `-chi*e`, and the fixed-action
  screening term is 4-8x `e*chi*(1-chi)`, with the inferred second coefficient drifting from 6 to 12
  across the scan rather than staying constant. The *sign structure* is understood; the magnitudes are
  not. A `chi`-scan at more momenta and spacings is queued (`queue.sh` Q1/Q6).
* **The window dependence** of the response fit (`-2.1, -5.9, -7.5` at 1, 2, 4 periods) is the secular
  growth that the negative sign implies; it means "the screening mass" is not a constant with a bath
  present and only a bound can be quoted, which is what is quoted.
* **Dispersal.** The lattice packet is only marginally bound, so `chi` decays over long runs. The claim
  `chi = 1` for a genuinely bound body rests on round411 and round405, not on this lane; what this lane
  shows is that `chi` tracks `1/gamma^2` continuously, including for the packet as it disperses.
* **The plane-symmetric sector** carries no true `1/r` field. That is why every monopole statement here is
  made through the exact periodic-box identity, and why the 3D radial continuum runs (3.4, 4.3) were
  added. The 3D *lattice* control (section 7) covers genericity but not the far field.
* **No GPU was ever free.** `nvidia-smi` was checked on cloudml (4 cards), cloudml2 (8) and cloudml3 (8)
  at every launch through the lane: all 20 cards stayed at 99-100 % utilization with other lanes' jobs
  (round410's 456-job queue among them) for the whole lane. No foreign process was touched and no card was
  taken. Both experiments are CPU-sized; everything ran on cloudml3's cores under `/public-tools/r421`,
  and an 8-hour CPU queue (`queue.sh`, six blocks) was left running: the `chi`-scan of the self-energy,
  the full-3D runs, drift scaling to `L = 16000`, two more Gauss amplitudes, five more radial wave
  configurations and a fine `chi(h, qb)` table.

## 7. Scope control: the full 3D lattice

`lat3.py` reproduces round413's sparse 3D `M` and `G` to `2.7e-15` on a random field with no symmetry.
On it: the flat direction is exact at `S = -0.5, 0, 0.7, 3.0` (energy and `max|force|` identically zero);
for a cold bath `chi_predicted = 1.000000`, `chi_measured = 0.999171`, and the drift is `-1.0000e-06`
against `-chi*e = -1.0000e-06`. The reduced-sector results are not artefacts of the reduction. Further 3D
runs (independent per-column phases, radiation at two wavenumbers, two box sizes, `dt`/2) are in the queue.

## 8. Files

Local, `round421/bath/`, with all results copied back to `res/`, `res3/` and `rad/`:
`protocol.md` (sections 1-3 pre-registered, 4 the marked amendment), `lat.py`, `lat3.py`,
`validate.py`/`.txt`, `predict.py`/`.txt`, `cfg.py`, `run.py`, `diag.py`, `gauss.py`, `rho0.py`/`.txt`,
`mass2.cpp` (round405's solver plus two columns), `radan.py`/`.txt`, `analyze.py`/`.txt`, `queue.sh`.
Remote working copy: `cloudml3:/public-tools/r421` (recorded in `host`).

---

## Correction from round427/polarisation (derivation, not measurement)

The vacuum results in §1 stand: the flat direction survives matter exactly, and the screening mass is zero to the
machine floor. **The self-energy coefficients reported as open — m²/e_bath = −2.11 at rest and +1.10 at χ = 0.418 with a
crossover near 0.75 — are almost certainly not a mass**, and the two "naive" expectations they were compared against
came from different ensembles.

- **The expectations were inconsistent with each other.** At fixed adiabatic invariants U = Jμρ/Ω is *linear* in ρ, so
  a bath at rest predicts exactly **0**, not −1. The +0.24 figure was fixed J; the −1 figure was fixed energy or fixed
  temperature. Across all four defensible ensembles the values at rest are 0, −1, +1 and −∞, so **no choice gives −2**
  and the ensemble ambiguity cannot explain the factor.
- **A negative m² is impossible for the uniform mode**: U″ is a sum of non-negative terms, bounded by 0 ≤ m² ≤ e/4ρ₀²,
  and exactly zero at rest. Negative values are possible only at finite q, through the Jeans term — an attractive
  scalar polarises the bath with the sign opposite to Debye screening — and for a cold bath the static value does not
  exist at all, because without pressure support that term diverges. A finite window then sees the growth of a collapse,
  with m²(t)ρ₀²/e = χ(1−χ) − χ³(qt)²/2, which is exactly −(qt)²/2 at rest.
- **+1.10 exceeds every bound the theory allows** (the largest positive value at χ = 0.418 is +0.418; the uniform-mode
  bound is 0.25), and **0.75 matches no crossover** (the theory gives 1/2, or none at all at fixed J).
- **The k = 0 response is not well defined here.** With a uniform source the amplitude rolls rather than settling, and
  perturbations have the secular solution δρ ∝ dρ₀/dt. At finite q the drift contributes at the same order as m² and
  likewise linearly in e, so **lowering the bath energy never separates them**. A windowed fit measures the fixed-J
  curvature plus drift and Jeans growth.
- **Reproducibility does not validate it.** Stability across wavenumber, energy, box, spacing, seed and amplitude is
  exactly what a deterministic artefact of this kind produces. This was cited here as evidence the coefficients are
  real; it is not.
- **An empirical fit worth chasing**: all three numbers follow κ[χ(1−χ) − αχ] with κ ≈ 8.15 and α ≈ 0.26, and with
  κ = 8, α = 1/4 exactly it gives −2.00, +1.11 and a crossover at 0.750. The theory gives κ = 1. **A factor of 8 is
  suspicious given the 1/8 in V and in the normalisation of M₀**; a normalisation mismatch in e_bath or in the source is
  the natural suspect.

Premise correction carried forward: **U″ at fixed J is the uniform-mode curvature, not the static screening mass** —
they differ by the Jeans term — and since U has no stationary point at nonzero ρ₀, U″ is a curvature along a rolling
trajectory rather than a mass about an equilibrium.

### Resolution (round427, from this round's own stored data)

**The cold coefficient quoted above, −2.11, is the one-period sub-window value, not this round's declared primary
estimator.** `run.py` stores fits over one, two and four periods; `m2_fit` (four periods) reads −8.90 per unit bath
energy at probe index 8, against an exact Vlasov prediction of −8.1 — 10% agreement — while the one-period fit reads
−2.16 against a one-period prediction of −2.15, agreeing to 2%. Both windows are explained by the same theory. The fit
is linear in the bath energy only while ε(2πw)²/q² ≪ 1, which is about 10 at n = 4 and 0.16 at n = 32 for the
four-period window; that is why the four-period column scatters (−31.9, −8.90, −6.65, −3.19) while the one-period
column is tight (−2.24, −2.16, −2.11, −1.97). **The k-independence reported here is real but belongs to the one-period
window.** The vacuum subtraction is confirmed sound: every bath-free control returns exactly zero at all three windows,
and the two runs at the same physical wavenumber in different boxes agree to all printed digits.

The relativistic coefficient (+1.10 at χ = 0.4183, measured crossover 0.75) is **still unexplained**: the one-period
prediction is +0.14 with a crossover at 0.52. Candidates are phase sensitivity at vΘ ≈ 4.79, the fact that `HOT1` is a
single coherent band at Bloch momentum π/5 rather than an isotropic shell, and a possible factor-of-8 normalisation
entering the coherent case. See round427/polarisation/report.md.

### Correction (round427): HOT1 does not stream, and the response coefficients reproduce bitwise

Two measurements against this round's own code, after the window correction above.

**The response measurement is sound.** Re-running with both projection channels saved (`lat.evolve` records field and
momentum against both cos(qx) and sin(qx); `run.py` keeps only the cosine column) shows the discarded channel is empty:
the sine-to-cosine ratio is 8.5e−08 cold and 4.3e−12, 1.1e−12, 2.2e−13, 7.3e−14 hot at n = 4, 8, 16, 32, the amplitude
fit equals the cosine fit to every printed digit, and all five coefficients reproduce the stored values bitwise
(−2.162897447527401 cold; +1.1353, +1.0954, +0.8807, +0.5846 hot). The normalisation is independently confirmed too:
the unpinned single-band drift is −4.1695e−07 against χ·e_bath = −4.183e−07, a ratio of 0.99677.

**But `HOT1` is not the relativistic bath this round took it to be.** Finite-differencing `charge_mode` at qb = π/5,
Richardson-extrapolated at three step sizes, gives a group velocity of **exactly zero** (−7.4e−15, +1.9e−15, 0.0) and a
curvature ω·d²ω/dk² of **−2.4808**, negative. The twist has period 5 in x, so the Brillouin zone folds at multiples of
π/5 and **π/5 is a folded-zone boundary**, i.e. a band maximum where the group velocity vanishes by symmetry (ω = 0.5402
at k = 0.43 and 0.5488 at k = 0.81 bracket 0.6056 at π/5). The band is also nowhere of the form M² + 2 − 2cos k: the
true-to-naive ratio runs 1.32 to 0.21 across the zone and the implied M² is negative.

**Scope of this correction.** It does not touch TABLE 2's χ values: χ measures the gravitating *fraction of the energy*,
a property of the mode's composition, not of its motion, and the measured χ(k) = 1.0000, 0.5824, 0.4183, 1.0 at
k → 0, π/10, π/5, 2π/5 reproduces the tabulated figure at π/5. What it invalidates is the **interpretation of the
response runs as probing a moving bath**: `HOT1` is a standing bath at a band extremum, so any conclusion of the form
"a relativistic bath screens differently" is not supported by these runs. A genuine streaming test needs a Bloch
momentum away from a multiple of π/5, with dω/dk measured rather than assumed.

### Final status of the response coefficients (round427)

All of this round's bath self-energy coefficients are now accounted for by exact linear-response theory on the measured
band structure, with no normalisation error and no new physics. Cold: −2.16 measured against −2.15 (one period) and
−8.90 against −8.1 (four periods). Crossover: 0.75 against ≈0.8, **consistent**: the baths bracketing the crossover do stream (u = 0.396, 0.586, 0.492 at j = 25, 50, 75; only j = 100 and 200 are band edges) and carry positive curvature there, so the beam kernel is the right family, though the crossover has not been re-derived with the measured u and κ. The identification χ = 1 − v² is also now verified: u = √(1−χ) to five digits as k → 0, degrading to 4% by j = 40. Hot at long wavelength: **+1.135 against +1.175,
parameter-free**, using λ_loc = χ(1−χ) = 0.243318 measured two independent ways from the lattice itself (the interband
corrections vanish identically because the background and gradient parts of the Bloch block are simultaneously diagonal
at the folded-zone edge). The hot k-dependence at n = 16 and 32 is explained in regime only: the probe frequency reaches
the interband gap (ω_probe/gap = 0.64 and 1.27 against 0.16 and 0.32 at n = 4, 8), where a single-band adiabatic kernel
provably does not apply.
