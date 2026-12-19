# Can a single phase calibration keep time on both the moving and resting bit?

The [R1103](../../round1103/moving/protocol.md) positive commuting model retains a rotating bit while moving. Its age over the whole interval can agree within 500 parts per million. **No nondecreasing function of its accumulated phase alone achieves that tolerance on all intervals of at least 1000 time units for both the original rest and moving launches.** An energy adjustment of the initial field improves the moving clock substantially. This is a finite-data test in the smooth continuum model at nominal speed 0.2. Calibration does not remove uncertainty about the physical path or the appropriateness of those preparations.

## Receiver and path

The receiver sees the ordered complex (0,1) Fourier coefficient along the line of transverse radius ten and z=vt. It accumulates positive clockwise increments from the launch, beginning at phase zero, and returns the time when a stored rest phase curve reached the same value. [Code](age.py) uses monotone cubic interpolation. The trajectory and velocity enter data acquisition and the evaluation of the target duration Δt√(1−v²). They do not enter the conversion of the phase to age. The [original protocol](protocol.md) was written after seeing baseline fitted-rate results. Rest and moving streams each have 8,001 samples. All one-step phase increments are positive below π and every twelve-step increment stays below 2π, so every subsequence with gaps ≤12 gives the identical phase at retained endpoints. The qualification concerns packet loss after acquisition. It supplies no sampling mechanism.

| Preparation | Age error 2000–8000 | First half | Second half | Worst absolute error, duration ≥1000 |
|---|---:|---:|---:|---:|
| Unchanged amplitude | −490 | −648 | −332 | 1,394 |
| Half time step | −493 | −651 | −336 | 1,400 |
| Finer space | −490 | −648 | −332 | 1,394 |
| Wider domain | −528 | −662 | −395 | 1,362 |
| Symmetric larger box | −424 | −551 | −297 | 1,644 |
| Energy adjustment | +51 | +13 | +89 | 340 |
| Linearized free waves | +8 | +9 | +8 | 11 |

All entries are ppm. The final column scans every pair of integer sample times in 2000–8000 with proper duration at least 1000. The fixed-window tests (`results.txt`) use exactly 1000 or 3000 laboratory units and give slightly different maxima. The scan (`windows.txt`) is secondary. The free waves fail the independent energy and memory tests, despite their accurate rate. Space and time refinements are separate. The wider box changes the full-interval verdict, so it would be misleading to advertise a 500 ppm whole-trip success as robust.

## Why a different scalar calibration cannot always fix the error

Consider a function R mapping accumulated phase to age, identical for rest and motion and nondecreasing. Take a moving phase interval strictly contained inside a rest phase interval. The moving clock then necessarily reports a duration no greater than the resting clock. If the true moving interval B exceeds the rest duration A, even an arbitrarily chosen R requires fractional tolerance at least (B−A)/(B+A). The same argument works with roles reversed.

In the original run, the moving phase from samples 5814 to 6836 falls inside the rest phase from 5694 to 6694. The margins are .00546 and .01133 radians. The true durations are 1001.35141 and 1000. Even though the moving phase covers less, the moving duration is longer. The lower bound is **675.247 ppm**. This comparison uses four measured integer endpoints and no interpolation. The search is retrospective. [Independent phase extraction](audit.py) checks each witness directly on raw complex samples via unwrapped arctangents. Other witnesses (`nesting.log`) reach the same bound after halving the time step, reducing spatial spacing and widening the domain. The interpolated search (`bounds.log`) provides a complementary estimate under the stronger assumption of continuous monotone interpolation.

**Even uncertain initial phase cannot repair these records within a turn.** In a [follow-up](offset.md) we allow a constant relative shift δ of the moving phase. One rest interval [a,b] and one moving interval [i,j] with B × .9995 > A × 1.0005 rule out every δ between p(a)−q(i) and p(b)−q(j), where p and q are accumulated phases. The first sparse search left gaps. A [denser search](offset.py) covered [−2π,2π] completely with 89 witnesses for the original and 53–89 for each of the four refinements and geometry controls. The [independent verifier](check_cover.py) recomputes phase endpoints from the raw coefficient pairs, checks the duration comparison using exact integers at v=1/5, and verifies the continuous union of offset intervals. The smallest overlap is 0.0000152 radians. This is a statement about the saved arrays, without a continuum error bound.

The argument allows any monotone calibration curve. It leaves open other observables, unbounded offsets, run-specific conversion functions and phase histories beyond current accumulated phase. It uses a preset acquisition line. A moving core's actual trajectory can differ. The inference is specific to these prepared states and measured arrays.

## Changing the launch

The moving Gaussian carries additional energy because a phase gradient changes its kinetic and gradient energies while the envelope is left uncontracted. R1103 tested multiplying its amplitude by 1/√γ before launch. This changes the state and uses the nominal velocity. The adjusted clock at v=.2 passes all tested proper intervals ≥1000 but reaches 714 ppm at short intervals ≥100. The improvement does not prove exact time dilation. [Transfer forecasts](transfer.md) are recorded separately for wider domains, smaller time steps and v=.3.

Run `sh replay.sh` from this directory for the baseline tests. Use the R408 environment and the compact histories in R1103.

## Transfer to a different speed

The [predictions](transfer.md) were frozen before the new results. The measurements (`transfer.log`) confirm both the smaller error at adjusted amplitude and the failure of the unadjusted transfer. The values below use the inverse rest curve. The whole error uses laboratory times 2000 and 8000. The other columns give worst absolute errors over all pairs of integer endpoints at least the indicated proper duration apart. All errors are ppm.

| Preparation | Whole | ≥100 | ≥500 | ≥1000 | ≥3000 |
|---|---:|---:|---:|---:|---:|
| Adjusted .2 wider | 17.7 | 968.5 | 536.1 | 428.8 | 160.6 |
| Adjusted .2 half step | 46.2 | 713.0 | 493.9 | 334.7 | 127.4 |
| Unchanged .3 | -1116.5 | 4369.9 | 3780.0 | 3180.4 | 1645.4 |
| Adjusted .3 | 109.6 | 1584.4 | 529.2 | 398.2 | 256.9 |

All three adjusted transfers satisfied the 150 ppm whole and 500 ppm long-interval gates. The simple v² extrapolation overpredicted the .3 long-interval maximum by 366 ppm. At .3 the unadjusted full error fell within 31 ppm of the −1147 ppm estimate. The unadjusted nesting witness requires at least 1573 ppm on one of two intervals, and at least 817 ppm even using two intervals longer than 3000. The adjusted trajectory still misses 500 ppm on some shorter intervals. Its late-constant-rate clock gives a deceptively small whole error of +18 ppm while missing by 2372 ppm on a 1000 laboratory unit window. The .3 domain differs from the original .2 domain. The relative improvement compares preparations within identical domains at each speed.

![Time and energy in two preparations](age.png)

The [plot](draw.py) uses a rolling interval of 1050 laboratory units, about 1002 proper time units at v=.3. The displayed times are the right endpoints. The upper traces measure total energy within a sphere centered on z=vt. The timing curves compare elapsed age inferred from the phase of a local field component with the known target interval. The plotted windows overlap and do not count as independent observations.

## Matching energy by changing the envelope

[R1107](../../round1107/strain/protocol.md) compares the amplitude adjustment with isotropic width reduction by γ^(−1/3) and axial width reduction by 1/γ. All three match the leading energy factor. No history on a Lorentz-transformed time slice was used. These comparisons use a symmetric box at each speed.

| Preparation | Whole .2 | Worst ≥1000 .2 | Whole .3 | Worst ≥1000 .3 |
|---|---:|---:|---:|---:|
| Amplitude | +121.9 | 626.4 | +109.6 | 398.2 |
| Isotropic width | +68.4 | 507.8 | +1.3 | 186.1 |
| Axial width | +67.1 | 507.7 | −4.6 | 200.4 |

The [ordering prediction](strain.md) that axial contraction would be more accurate than isotropic contraction fails at .3. At .2 the difference in their maxima is less than one ppm. The .2 amplitude adjustment misses the long-window gate in this box despite its success in the previous three geometries or time steps. No preparation in this table passes every test at both speeds. Raw comparison (`strain.log`).
