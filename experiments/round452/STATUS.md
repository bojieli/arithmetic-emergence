# Parallel research record, Dec 15

The original test is whether one algebra explains arithmetic, three extended dimensions, universal clock behavior, stable matter and gravity. This index separates the inferences that require extra premises. Results refer to local reports within the repository. Later rounds may refine them.

| Inference | Experiment | What still has to be supplied |
|---|---|---|
| Can an observer infer the nonlinear law? | [443](../round443/inverse/report.md) discriminated 12/12 alternatives by nonlinear response. [453](../round453/observer/report.md) proved a graph-invariant interaction completely invisible to any one-site drive from vacuum, and resolved it with two. | Sign symmetry and homogeneous quartic structure make the real-space Hessian predictive. Access to preparations matters as much as detector count. |
| Do clocks agree after moving? | [450](../round450/network/report.md) shows radar dispersion contaminates comparisons. [454](../round454/reunion/report.md) has two driven linear species agreeing with path time to about four parts per million. | External preparation and common kinetic structure. Internal autonomous nonlinear clocks still need a reunion. |
| Can finite arithmetic support matter? | [444](../round444/radiation/report.md) resolves outward energy through r=100 in orig with a surviving core. [447](../round447/harmonics/report.md) predicts power at small symmetry breaking. [451](../round451/beat/report.md) rejects R441's period law. R452 checks unconditional energy in 3D. | Rev initial profiles, spherical symmetry in outgoing runs, pinned background in 3D. Charge detection is unreliable for orig. |
| Does a larger modulus stabilize matter? | [460](../round460/modulus/report.md) postpones charge violation to high powers of amplitude but demonstrates an open energy channel through p=389. | The driven channel need not dominate a self-consistent object. The box length, counter modulus and binding are independent. |
| Is screened matter viable? | [448](../round448/transverse/report.md) finds a second w instability. [445](../round445/screen/report.md) removes weak states by local screening. [456](../round456/screenw/report.md) finds stable candidates near J=100 with 625-component perturbation controls. [459](../round459/quantum/report.md) shows even the static loop depends on the internal profile. | Imposed rev symmetry, surrogate local lifts. At equal vacuum curvature two lifts disagree on weak binding. A rotating quantum calculation is missing. |
| Why three dimensions? | [449](../round449/dimension/report.md) shows screening removes arbitrarily weak binding. Its variable-axis conductance model selects rank one or full rank, with three sometimes metastable. | The original graph fixes dimension. The conditional unscreened argument 2<d<4 depends on matter and mediator assumptions. |
| Can a graph carry gravity? | [446](../round446/geometry/report.md) quantifies source failure. [455](../round455/constraints/report.md) realizes two spin-two polarizations on fluctuating bonds with cubic dispersion. | Added balance constraints, preassigned geometry. No consistent matter source with linear dispersion and Newtonian limit demonstrated. |
| Can structure and entropy grow? | [461](../round461/formation/report.md) shows cold pinned sheets concentrate energy with both potentials. Free and frozen controls fail. R462 tests fixed energy and time reversal. | A sheet does not establish a 3D particle. Initial preparation and chosen coarse graining determine the entropy comparison. |

## Live controls

On cloudml3 in /public-tools/r452 GPU 0 runs queue.sh and GPU 5 runs sector.sh. Data are in runs/*.light.jsonl with a full sample every 100. Fetch from round452/core with sh fetch.sh j44 y1j38 and append additional names as available. Check ps and tail before changes. No restart on a connection timeout. Run python3 figure.py to update the SVG. R441 larger boxes live in /public-tools/r410 and are refreshed by sh fetch.sh in round442/box. The repeated N256 run is identical and counts once. The R440 125-component J38 run finished with 201 detections. The last 5000 mean E25/E0 was 0.67829 at L384 vs 0.68516 in 25 components at L512. The matched L384 control is underway.

## Decisive follow-ups

- [R457](../round457/normalform/report.md) explains most early charge oscillation as a reversible two-mode conversion conserving I=N₂−4N₁ to leading order. Six additional profile periods agree within 5% over short observation windows. That approximation leaves slow effects unresolved.
- [R452](core/report.md) independently rescored R444 through 100000. The last 20000 mean fraction of initial energy inside radius 25 remains around 56% for J38 and 37–42% for J44 despite net emission.
- [R463](../round463/screenorig/report.md) challenges universality across potentials. The strongly bound screened rev candidates disperse after switching to orig. Only 0.4–0.8% remains in radius 25 at t=3000–4000. This quench does not test an orig-native equilibrium.
- [R462](../round462/entropy/report.md) obtains increased conditional momentum typicality with increased spatial concentration in both rules. Reversed initial velocities also give the increase. The choice of a special initial state supplies the arrow.

## Further tests

- The matched L384 sector comparison is complete. Last-5000 mean J38 E25 differs by 0.0054% across the 25 and 125 component runs. The 3D J44 replay matched all 2001 original trace entries, with >25% of initial energy localized at 106 of the 115 missing detections.
- [R458](../round458/weak/report.md) verifies progressive suppression of finite-window transfer in weak orig starts, with a growing halo. Late transport at .414 changes sign with the time window. No lifetime extrapolation.
- [R464](../round464/ambiguity/report.md) supplies a lower and upper bound of three independently addressed labels per reset for the ideal inverse problem over the broad graph-invariant quartic class.
- [R465](../round465/scalar/report.md) and [R467](../round467/audit/report.md) show an added scalar gradient law can tune static lensing and active charge together but moving composite clocks and passive acceleration fail universality.
- R466 solves an approximate orig core with outgoing harmonics. R468 checks preparation effects in 3D. Run sh fetch.sh in round468/native3d to refresh cloudml3:/public-tools/r468. GPU 5 shares the two modest-memory workloads. Run sh refresh.sh j38 y1j44 in round452/core for R452. Inspect running queues before any launches.

## R469–478

- [Locality](../round469/local/report.md) changes the inverse problem. One address per reset suffices with ideal time histories when interactions have radius one. Initial acceleration alone requires two.
- [R474](../round474/exchange/report.md) gives a crossed-beam test. A current correction that repairs collinear scalar exchange still misses the tensor contrast 1/16 at v=.5.
- R441 frequency trials finished. Both full-record dominant periods were near 211, far from 438 and 1998. [R476](../round476/periodic/report.md) now uses cloudml3 GPU 7 for static exterior controls. The remaining E50 excursion falls by over 30×.
- R477 runs on cloudml2 GPU 0,3,4,5,7 in /tmp/r477. Run sh fetch.sh in round477/sector3d for matched transverse perturbations, energy retention and 25-component controls. At 10:35:06 Singapore time all 20 GPUs were active. Verify live processes and progress before drawing further utilization conclusions.

## Prioritized work on cloudml4 and cloudml5

[Round 488](../round488/array/report.md) uses all 12 new GPUs. Verified running at 10:56 Singapore time Dec 15. The two hosts have separate /public-tools/r488 directories. Connect with mier-connect ssh cloudml4 or mier-connect ssh cloudml5. R487 is the cloudml3 comparison. The priority is separating energy retention, coherent phase and continued clock calibration. Keep [the R483 radial check](../round483/after/report.md) separate from periodic 3D tests. [R484](../round484/cone/report.md) identifies sufficient symmetry conditions for a common kinetic cone. [R485](../round485/locking/report.md) shows unequal microscopic speeds remain measurable despite strong mixing. The mixed-y branch R486 is the next candidate if calibration fails.

## Causal order and direct clock tests

[R349](../round349/causal/report.md) replay passed again. Legal asynchronous updates give identical records with dependencies supplied. [R484](../round484/) and [R491](../round491/metric/report.md) constrain a shared cone under explicit symmetry assumptions. [R495](../round495/flow/report.md) tests the weaker dynamical attraction in rev. [R493](../round493/direct/report.md) and the [36 R494 runs](../round494/moving/report.md) separate boost preparation from phase kicks. R494 replaced R488 on cloudml4 and cloudml5. All three R408 drivers retired because of the preparation confound. R496 compares free fall on cloudml2 and R497 is preparing finite-duration launches on cloudml.

## Causal order without numeric stage labels

[R498](../round498/locking/report.md) replaces the R349 stage counter with local handshakes, then removes the phase-specific wiring by using eight ordered slices and a wider spatial stencil. Ordered history remains input. [R494](../round494/moving/report.md) long runs completed. Late strong-kick rate residuals drop to 212–233 ppm. New [R500](../round500/rolling/protocol.md) tests a rolling vacuum against the predicted time reparametrization using all twelve cards on cloudml4 and cloudml5.

[R496](../round496/freefall/report.md) resolves the velocity contribution in free fall. [R499](../round499/metric/report.md) predicts the source retardation independently, [R501](../round501/rolling/report.md) verifies the first-order conformal response with exact derivative preparation, and [R503](../round503/late/report.md) finds a sign reversal in the R494 strong-kick timing error. See also [R500 pilot](../round500/rolling/report.md). R503 mixed pilot runs on cloudml3 card 6 after R441 exited. R504 probes the mixed-pair discrepancy.

[R505](../round505/transfer/report.md) combines the four clock profiles into a directed comparison. At the finest time step, fixed launch phase and D220, all nine compact pairs agree to .39% of the velocity term, while a broad .407 source changes this result by up to 18.45%. This grouping needs phase and spacing controls.

[R497](../round497/impulse/report.md) finds much better cumulative timing after a spatially broad smooth push with a stationary-data calibration. The force is external. The free-fall matrix in [R505](../round505/transfer/report.md) now includes a phase check. Averaging the five relative phases substantially reduces the mixed-pair excess. Per-pair phase sensitivity remains an obstacle to a general clock claim.

[R506](../round506/crosstalk/report.md) rules out a simple direct carrier superposition model of the measured phase spread. [R509](../round509/distance/report.md) shows sensitivity to separation, and [R510](../round510/tail/report.md) selectively removes B's pre-existing radiation. The AB spread drops from 12.78 to 4.43 ppm and CB from 24.55 to 3.81 ppm. Removing only the main carrier tail changes little. The remaining effects require further controls. All 93 Cartesian rolling runs in [R500](../round500/rolling/report.md) finished. Three preparations with the conformal radial phase shift track the odd part of the changing background to 1.8 ppm of the rest rate or better on the 50–90 interval. The launch matters.

## Broader tests

[R511](../round511/shell/report.md) separates incident scalar timing from direct clock response. [R514](../round514/dimension/report.md) derives a conditional link between interaction degree and dimension and constructs the competing two-dimensional case. [R515](../round515/causal/report.md) reproduces 14 million nonlinear events with local ordered storage but also finds finite-lattice response tails. [R516](../round516/wclock/report.md) extends the radial response tests to all 625 fields. [R517](../round517/timing/report.md) quantifies how velocity and geometry assumptions affect fitted cone speeds. [R518](../round518/breath/report.md) compares internal oscillations seen in moving R503 clocks to independent R513 rest periods. Small and strong kicks produced different coordinate periods but similar motion-corrected periods in the two compact profiles.

[R522](../round522/phase/report.md) changes only the exterior radiation phase while holding the source core fixed. Twenty new AB timings are predicted to .198 ppm RMS. An isolated clock plus the same initial wave reproduces the change to about 1 ppm RMS for A and C. Separately [R512](../round512/mirror/report.md) places B at rest between two sources. Its excess rate rises from about 13 ppm to 51.5 ppm, close to the quadratic tidal prediction. These are distinct mechanisms. The size of the clock, initial radiation and launch history matter.

[R513](../round513/breath/report.md) and [R521](../round521/clock/report.md) check the slower clock. R521 identified an unperturbed boost readout bias, motivating the paired perturbation measurement. [R520](../round520/composition/report.md) tests which arithmetic observations select the square. [R511 tidal calculation](../round511/tide/report.md) and [R512](../round512/mirror/report.md) confirm strong finite-size effects in symmetric triples. Independent predictions transfer to larger separation and a different outer profile. These results concern scalar tides and do not produce light bending. [R522](../round522/phase/report.md) now has all 40 off-diagonal timings predicted within .20 ppm RMS in each panel.

[R527](../round527/limits/report.md) checks nine R523 phase means for B receiving from three partner profiles at three separations. After matched subtraction the RMS falls from 10.305 to .911 ppm with the even nonlinear tide and .330 ppm with odd multipoles. Residuals still share a sign. [R524](../round524/front/report.md) found threshold changes in discrete front measurements. [R518](../round518/breath/report.md) now compares two internal periods under matched disturbances and includes a plot. [R526](../round526/kick/protocol.md) tests a separate uncontracted launch.

[R526](../round526/kick/report.md) finds +4.5–5.1% apparent slow clock errors on uncontracted kicks despite carrier agreement within 95 ppm of rest. Subtracting two reconstructed oscillations reproduces the shift. [R530](../round530/signed/protocol.md) tests this explanation prospectively at half amplitude. [R528](../round528/long/protocol.md) extends short high-speed records. [R523](../round523/freefall/report.md) and its [tidal model](../round523/tide/report.md) test the effect of moving through a nonuniform scalar field on the broad clock. Matched residuals and raw clock agreement must be distinguished.

[R534](../round534/duration/report.md) reconstructs elapsed intervals locally from three snapshots with hidden timing. [R535](../round535/order/report.md) also hides order and the gradient coefficient. All 480 short clean trials identify the middle, but sparse or noisy observations impair force estimates. Reversal and global scaling remain ambiguous. The snapshots require synchronization. [R533](../round533/review/report.md) checks long three-dimensional controls and duplicate jobs.

## Dec 15, 13:05 Singapore

[R537](../round537/async/report.md) fits misaligned observations. [R541](../round541/calibration/report.md) extends this to all 20 local rates unknown and one unknown spatial coefficient. The nonlinear force fixes units. [R538](../round538/order/report.md) orders all R535 triples by distance alone, with a periodic counterexample to unrestricted reconstruction. [R531](../round531/causal/report.md) finds no evidence that unequal speeds converge to one in the original dilute dynamics. [R532](../round532/formation/report.md) predicts short clock histories from scalar measurements in 9/16 new clouds, falling to 4/16 on the long interval.

[R530](../round530/signed/report.md) confirms the excess of the paired slow rate at half disturbance and the much smaller individual errors. [R536](../round536/size/protocol.md) changes the width, [R539](../round539/time/protocol.md) halves dt, [R542](../round542/gradient/protocol.md) changes the kick. [R519](../round519/quiet/theory.md) achieves a common driven reunion on a selected trajectory with a successful fourth profile transfer, alongside clear failures on other paths. [R523](../round523/tide/report.md) gives .054 ppm RMS on matched finite-size offsets and up to 4.10 ppm absolute discrepancy for the assumed orbit. [R540](../round540/compact/protocol.md) checks incident radiation on compact clocks.

R540 (`../round540/compact/summary.txt`) gives a blind transfer of charged incident-wave shape and timing corrections to D260. Charged predictions pass both timing and angular-shape gates while neutral-only timing has the wrong sign. [R542](../round542/gradient/protocol.md) changes an uncontracted kick after the R539 dt=.025 convergence run. [R541](../round541/calibration/report.md) finds relative clock rates and the spatial force coefficient from overlapping histories, with the overall unit degeneracy intact.

[R528](../round528/long/report.md) extends .65 boosts beyond 2.57 cycles and retains +1.48% and +3.43% apparent rate excesses. On uncontracted kicks [R536](../round536/size/report.md) reduces paired errors below .4% using a norm-preserving change of width. [R546](../round546/transfer/protocol.md) tests additional kicks. [R545](../round545/split/protocol.md) asks if a composite clock could hide a known split of the neutral propagation speed. [R519 speed transfer](../round519/quiet/speed/report.md) and [R543](../round543/drive/report.md) confirm common timing and spatial reunion within stated tolerances at low speed on selected external drives. Clock errors scale roughly as fast as the lag. [R540](../round540/compact/report.md) passes both D260 and D300, including the complex shape test.

[R542 results](../round542/gradient/report.md) transfer the uncontracted comparison to speed .559 with slow errors below .64%. [R549](../round549/finer/protocol.md) refines the calculation. [R544](../round544/compact/report.md) reverses part of the exterior radiation and measures a .218 ppm mean shift. [R548](../round548/local/report.md) aligns independently reversed local records, with six failures under wider offsets and no absolute time arrow.

## Dec 15, 14:42 Singapore

[R551](../round551/cosets/report.md), [R552](../round552/closure/report.md), [R556](../round556/radius/report.md) and [R559](../round559/review/report.md) derive a conditional common leading tensor from arithmetic sector closure and minimal spatial range. A longer-range positive energy can split speeds. [R562](../round562/causal/report.md) proves a sharp limiting exponential influence bound for the actual unpinned R372 law under a uniform amplitude bound. [R545](../round545/split/report.md) and R557 (`../round557/local/results.txt`) find that timing accuracy alone can miss a known split. [R546](../round546/transfer/report.md) and [R555](../round555/refine/report.md) test width-based clocks at new speeds and resolution. [R539](../round539/time/report.md) checks timestep sensitivity. [R547](../round547/compact/report.md), [R550](../round550/compact/report.md), [R554](../round554/projection/report.md), [R558](../round558/projection/report.md), [R561](../round561/projection/report.md) and [R563](../round563/compact/report.md) isolate interference and predict timing contamination from wave measurements in calibrated geometry.

## Dec 15, 14:57 Singapore

[R549](../round549/finer/report.md) missed the target improvement on mesh refinement. [R553](../round553/boost/report.md) recovered slow timing under a prescribed .65 boost using width excitation. [R557](../round557/local/report.md) showed a 2% neutral speed difference can pass both clocks. [R560](../round560/neutral/report.md) found large residual breathing even after a static correction. Ongoing tests include [R564](../round564/third/protocol.md) on strong motion, [R565](../round565/width/protocol.md) on neutral speed and [R567](../round567/neutral/protocol.md) and [R569](../round569/charged/protocol.md) on charged speed.

[R570](../round570/range/report.md) gives an explicit sharp cone with three speeds under a longer-range transport rule. [R566](../round566/projection/summary.md) failed distance transfer. R568 (`../round568/projection/score.txt`) passed five blind trials after computing distance-dependent templates from the source and receiver model.

[R565](../round565/width/report.md) confirms the .98 split can evade both timing tests with width perturbations. [R574](../round574/longer/protocol.md) extends the 1.02 panel after insufficient cycles.

## Dec 15, 15:20 Singapore

[R564](../round564/third/report.md) confirms finite-time agreement with window-sensitive convergence. [R567](../round567/neutral/report.md) resolves the charged speed split. [R571](../round571/sensitivity/protocol.md), [R575](../round575/weak/protocol.md) and [R578](../round578/boost/protocol.md) distinguish binding sensitivity and preparation. [R573](../round573/review/report.md), [R576](../round576/causal/report.md) and [R577](../round577/selection/report.md) give local and spectral tests of a common speed. [R572](../round572/compact/report.md) predicted all five hidden D290 cases with single-counter observations and supplied geometry.

## Dec 15, 15:40 Singapore

[R580](../round580/common/report.md) common ±2% transport changes match the early frozen preparation prediction within 17 ppm. The late window differs by 24 ppm, showing residual preparation dependence. [R585](../round585/kinetic/report.md) shows the acoustic criterion fixes a common cone but not scalar inertia. [R586](../round586/vacua/report.md) extends this to field-dependent coefficients and gives a local impulse witness. [R584](../round584/review/report.md) audits the older 3D matter queues and archives overlapping outputs.

## Dec 15, 15:52 Singapore

[R569](../round569/charged/report.md) distinguishes charged and unit speed via carrier, while the width period accepts both. [R575](../round575/weak/report.md) confirms lower neutral sensitivity in weaker binding. [R584](../round584/retire/report.md) retired duplicate R420 queues following an output collision. [R589](../round589/literature/report.md) distinguishes graph-dependent physics from generic scale-invariant results. [R587](../round587/control/report.md) and [R591](../round591/neutrals/report.md) construct isospectral controls. [R593](../round593/full/report.md) finds very different transverse responses. [R590](../round590/distance/report.md) extends the single-counter test to continuous hidden distances. The record overlaps the clock scoring window. [R596](../round596/) targets earlier observations.

## Dec 15, 16:09 Singapore

[R574](../round574/longer/report.md) resolves the duration failure. [R578](../round578/boost/report.md) and [R581](../round581/charged/report.md) support preparation-sensitive clock theory, with a limitation in [R588](../round588/pure/report.md). [R592](../round592/comparison/report.md), [R595](../round595/equilibrium/report.md) and [R597](../round597/diagonal/report.md) isolate nonlinear clock shifts. [R600](../round600/abelian/report.md) proves a mixing obstruction for regular Abelian scalar laws with the same quartic prescription. [R601](../round601/nonlinear/report.md) gives a conditional ideal single-site test. [R602](../round602/abelian/report.md) finds short-time dilation survives an Abelian replacement. [R596](../round596/compact/report.md) passed discrete time recovery with a secondary estimator, but fractional launch and cadence remain calibration dependent.

## Dec 15, 16:34 Singapore

[Prior work](../round589/literature/report.md) now includes the triple-product literature. [R599](../round599/refine/report.md) found a refined −1010 ppm dimensionless clock shift. [R603](../round603/audit/report.md) and [R607](../round607/gap/report.md) delimit nonlinear identification. [R604](../round604/compact/report.md) and [single-sensor controls](../round604/local/report.md) separate timing from source reconstruction. [R605](../round605/orientation/report.md), [R606](../round606/conjugate/report.md) and [R608](../round608/transfer/report.md) compare initial orientations, coordinate changes and speeds. [R611](../round611/matched/report.md) finds accurate timing on independently prepared uniform Abelian profiles and failures on concentrated stress cases. [R613](../round613/gravity/report.md) transfers free-fall timing to the commuting model. [R615](../round615/paired/protocol.md) tests two clock readings in this sector with separate temporal refinement. [R598](../round598/breath/protocol.md), [R610](../round610/abelian/protocol.md) and [R612](../round612/finer/protocol.md) cover altered interactions and numerical controls.

## Dec 15, 16:54 Singapore

[Independent arithmetic audit](../round616/audit/report.md) strengthens [R614](../round614/uniqueness/report.md) to two unpaired exact histograms on 625 sites. [Carry model](../round619/carry/report.md) matches all lowest-pair mixing strengths yet changes clock frequencies. [R598](../round598/breath/report.md) separates dimensionless clock ratios and dilation. [R612](../round612/finer/report.md) and [R615](../round615/paired/report.md) check numerical convergence.

[Long radial runs](../round623/native/report.md) weaken the case for protected native matter. [Noise](../round626/noise/report.md), [boundary](../round629/boundary/report.md) and [spatial refinement](../round630/native/protocol.md) test its sensitivity. [R621](../round621/long/report.md), [R622](../round622/energy/report.md) and [R625](../round625/fine/report.md) show a large delay after an isospectral mode reassignment. [R631](../round631/extended/protocol.md) extends to ten million. [R632](../round632/lines/protocol.md) and [R633](../round633/positive/protocol.md) target secondary instabilities. [R634](../round634/weak/protocol.md) extends weak native solutions and [R635](../round635/flux/protocol.md) measures outgoing energy.

[Direct flux balance](../round635/flux/report.md) accounts for the two large central losses to 0.02% relative error. [Refinement](../round630/native/report.md) retains their separation from the weak case. [R636](../round636/step/protocol.md) is testing the step dependence of the second growing line.

## Dec 15, 18:07 Singapore

[Prior work](../round589/literature/report.md) puts the graph, quartic, scalar gravity and oscillons in context. [R638](../round638/audit/report.md) audits the two-band recovery result in [R627](../round627/robust/report.md) and [R628](../round628/response/report.md). It requires full detector coverage and a restricted model class. [R639](../round639/causal/report.md) allows inequivalent speeds under equilibrium symmetry. [R667](../round667/mixing/report.md) finds no general convergence of speeds under coherent mixing and derives a fixed-sign obstruction in a periodic box.

[Mode analysis](../round641/native/report.md) predicted first 1% central losses to within .82% in [six held-out amplitude trials](../round647/forecast/report.md). See the separate [forecast timing caveat](../round646/forecast/report.md), [extremes](../round651/extremes/report.md), [spatial](../round652/finer/report.md) and [temporal](../round653/temporal/report.md) checks. [R650](../round650/engineered/report.md) delayed loss by suppressing predicted modes. [W response](../round648/late/report.md) remains incompletely explained. [Recovery record](../round656/replay/report.md) documents the loss and recovery or regeneration of R632, R633, R636, R642 and R644 raw traces.

[Formation](../round649/formation/report.md) from rotating Gaussians survives to [10M](../round654/formation/report.md) with strong dependence on [orientation](../round658/formation/report.md), [rotation](../round659/rotation/report.md) and [angle](../round663/angle/report.md). [R660](../round660/assembled/report.md) retained 99.41% after formation at 6M with all 625 fields. All are spherical orig runs. R664 tests half steps, [R665](../round665/rotation/protocol.md) tests 16 fresh directions. R657 and R661 pursue 100M evolution. [R662](../round662/engineered/predictions.md) tests weak-branch interventions at two steps.

## Dec 15, 18:40 Singapore

[R665 prospective result](../round665/rotation/outcome.md) predicts retention among 16 unselected rotating preparations, ρ=.897. [Angular replication](../round668/angle/report.md) rejects a universal 20° cutoff. [Temporal refinement](../round664/refine/report.md) reverses the borderline half-speed classification. [R661](../round661/gaussian/report.md) finds 10% central loss near 25.8M. [R662](../round662/engineered/report.md) predicts weak first 1% loss to within 1.66% at dt=.05 and advances it by 13.305M with an equal-norm perturbation. See [R666](../round666/window/report.md), [R671](../round671/selection/report.md) for open channels and [R670](../round670/boundary/report.md) for periodicity constraints.

[3D pinned](../round477/sector3d/report.md) and [unpinned](../round673/open/report.md) setups have different boundary assumptions. [R675](../round675/open/protocol.md) extends unpinned nonspherical formation to 40k. [R676](../round676/contrast/protocol.md) compares selected orientations through 200k. [R669](../round669/rotation/protocol.md) tests graph dependence of persistence. [R674](../round674/clock/report.md) separates relative cycle measurements from the assumptions required for time inference.

## Dec 15, 18:58 Singapore

[R675](../round675/open/report.md) passed all four 40k focusing controls with the largest mean E100 variation of 2.32%. [R680](../round680/charge/report.md) distinguishes active source, Gauss flux and potential during formation. [R682](../round682/charge/report.md) measured late source and Gauss ratios within .54% of unity on two 3D histories. [R683](../round683/split/report.md) exposes absorber bias. [R684](../round684/outgoing/report.md) is testing longer survival with a freely propagating mean. The .407 and .412 pinned wideY [controls](../round477/sector3d/report.md) were stopped at 14750 and 14740 to run R682.

[R662](../round662/engineered/report.md) passed the forecast-relative curve test. [R677](../round677/crossover/report.md) predicts a switch in the leading weak instability. [R678](../round678/rotation/protocol.md) and [R681](../round681/rotation/protocol.md) test conflicting persistence predictors. [R679](../round679/pulses/report.md) tests synchronization via actual pulses. The localized clocks need a model-based correction for accurate midpoint timing.

## Dec 15, 19:38

[Six prospective comparisons](../round678/rotation/outcome.md) favor the lower effective quartic, mean retention advantage 8.48 percentage points. R681 addresses the second symmetry orbit. [R676](../round676/contrast/report.md) failed its joint early Cartesian prediction. [R691](../round691/long/protocol.md) extends it. [R669](../round669/rotation/outcome.md) failed the selected-state graph prediction. A second preparation separated even the two commuting controls with identical initial data. [R692](../round692/pair/report.md) identifies a radiative channel in that reduction. R693 repeats at half step. [R662](../round662/engineered/report.md) cancellation delayed the coarse 1% crossing to 65.620M. [R672](../round672/late/report.md) sustained 10% Gaussian loss under both changes. R684 continues. R690 removed spatial mirror planes and passed early focusing with E50 11.509. R698 repeats at half step.

[R685](../round685/cycles/report.md) corrects 42 pulse exchanges using calibrated momentum. [R689](../round689/curvature/report.md) infers timing from ordered configurations using the known force law, simultaneous spatial sampling and smoothness. Neither establishes an autonomous universal clock.

[R686](../round686/charge/report.md) and [R687](../round687/charge/report.md) separate shell stress from a timestep error. R688 reduced the remaining selected and random h4 residuals below .5 ppm, with medium pending. [R694](../round694/boost/report.md) checks boosted momentum on tilted slices. [R695](../round695/response/report.md) explains the finite-aperture source to inertia ratios through shell stress and endpoints. R696 repeats at half step, R699 varies aperture, R697 tests recoil. The remaining R477 .39459 pinned control stopped at 15960 for R687, with snapshot retained.

## Dec 15, 19:48

[R681 outcome](../round681/rotation/outcome.md) is complete. Four symmetry-orbit-controlled pairs all favor lower effective quartic, mean 7.70 percentage points. Combined with R678 pairs 5–6 gives six of six. The selection and shared noise still limit causal interpretation. R701 identifies a strong native adjacent-pair second-harmonic band but the net early-power prediction fails because the carrier halo dominates. [R702](../round702/local/report.md) recovers mixed-mode local time using five co-located labels, while an exact ambiguity rules out universal timing from local histories alone. [R703](../round703/switch/report.md) directly verifies the weak-instability channel switch at .412 and .414, with dt refinement and 3.3% maximum rate error. R704 tests the R678 smallest contrasts with a W perturbation. R705 tests passive recoil for c=.9,1,1.1 and finds the expected stiffness-dependent response. R706 is a dt=.025 refinement of selected R681 and R678 pairs.

[Full cube](../round690/full/report.md) passes at 40k with 11.123 mean E100 and 14.14 final displacement. [Passive response](../round697/passive/report.md) and [split speed test](../round705/split/report.md) separate scalar impulse from inferred inertia. [R688](../round688/charge/report.md) passes both resolutions. [R696](../round696/stress/report.md) and [R699](../round699/aperture/report.md) close shell budgets without identifying an acceleration difference. R707 is queued via queue.sh with case d on cloudml.

## Dec 15, 20:27

[R657](../round657/leak/report.md) and [R661](../round661/gaussian/report.md) show delayed loss at 100M. [R662](../round662/engineered/report.md) verified the predicted reversal of cancellation at dt=.025. [R700](../round700/full/report.md) confirms the full-cube mean within .004%. [R704](../round704/full/report.md) preserves the two rankings with all 625 fields. [R706](../round706/refine/report.md) preserves three signs and misses the 2-point precision gate on one. R716 continues at .0125.

[R707](../round707/bracket/report.md) locates the nominal mode crossover at .413308 using flux at .025, [R714](../round714/matched/report.md) confirms it directly near .413314 at .05, [R717](../round717/null/report.md) reverses the order by removing the massless tangent. [R709](../round709/halo/report.md) failed joint predictions. [R713](../round713/escape/report.md) found both distant second-harmonic transport and storage in a halo. A partial pilot reference sent before generation finished was replaced and rechecked before the affected selected run.

[R708](../round708/symmetry/report.md) preserves sign symmetries with split speeds using field-dependent stiffness. [R710](../round710/relay/report.md) and [R711](../round711/born/report.md) show fast communication through a scalar relay. [R712](../round712/odd/report.md) detects it using a two-tap receiver and [R715](../round715/offset/report.md) tests centering. [R718](../round718/mixing/report.md) derives a common effective speed for balanced spatial reassignment in one dimension. [R719](../round719/transport/report.md), [R720](../round720/packet/report.md) and [R721](../round721/tour/report.md) test the limit with weak and nonlinear waves. R722 replaces the balanced tour with stochastic walks.

## Dec 15, 20:54

[R723](../round723/plane/report.md) and [R724](../round724/finer/report.md) test two-dimensional averaging and correlated counterexamples. [R725](../round725/isotropic/report.md) derives a common isotropic large-scale stiffness from symmetries of a supplied spatial law. [R728](../round728/volume/report.md) and [R730](../round730/oblique/report.md) test nonlinear 3D waves including oblique holdouts. Within each seed these tests reuse streams across sizes. R733 independently estimates dispersion of two modes in three new 3D samples per mesh.

[R726](../round726/timing/report.md) tests standing modes. [R727](../round727/flying/report.md) and [R729](../round729/matched/report.md) follow weak moving packets in one dimension. [R731](../round731/disorder/report.md) passes in four random walks. [R732](../round732/amplitude/report.md) sees a roughly .011 shift at .03 amplitude also present in the uniform medium. Spreading, detector choice, supplied time, symmetry of the spatial law and lack of a stable clock remain material limitations.

[R733](../round733/bands/report.md) all 36 complete. Finest paired speed gap ≤.00004741, common positive offset vs the small static solve. [R735](../round735/local/report.md) finds substantial detector dependence. R736 tests R734 rotors in 1D moving packets.

## Dec 15, 21:12

[R734](../round734/local/report.md) supplies a deterministic one-bit rotor. [R736](../round736/rotors/report.md) passes the moving-clock test with that autonomous offset generator. [R737](../round737/static/report.md) corrects the static effective speed estimate to .88968±.00003. [R738](../round738/residual/report.md) attributes most of the finite-amplitude clock shift to neutral scalar feedback. [R739](../round739/aligned/report.md) corrects R733's axis ordering. [R740](../round740/covariant/report.md) verifies a deliberately prepared homogeneous nonlinear boost. [R741](../round741/boost/report.md) extends that boost to the heterogeneous medium and passes matched-age ratios within .0001 at finest resolution. [R742](../round742/report.md) repeats the corrected 3D product and oblique wave tests. R743 tests rotor offsets with a phase-inversion control.

## Dec 15, 21:27

[R691](../round691/long/report.md) reaches 1M and confirms delayed separation of four selected octant cases. [R693](../round693/step/report.md) at dt=.025 confirms the single isospectral comparison. [R716](../round716/refine/report.md) keeps all three signs at dt=.0125 and passes the two-point tolerance with mixed drift trends.

[R743](../round743/ages/report.md) compares rotor translations with XY. [R745](../round745/reflection/report.md) infers the trajectory from reflection symmetry. [R746](../round746/speeds/report.md) checks .32 and .58 and halves the time step. [R747](../round747/cross/report.md) transfers reflection to ten rotor cases, with two failed XY controls. [R744](../round744/moving/report.md) derives a one-dimensional obstruction and pilots an axisymmetric localized branch. The [GPU test](../round744/moving/gpu_protocol.md) is active on cloudml3, cloudml4 and cloudml5. R748 adds profile and rotor controls and R749 tests radial resolution, time refinement and full axial readout.

## Dec 15, 21:36

[R744 GPU](../round744/moving/outcome.md) passes the localized moving-clock test over 240 time units with a homogeneous transverse speed. [R748](../round748/profiles/report.md) passes at h=.02 for four further layered profile and medium combinations. The kick controls spread. [R749](../round749/converge/report.md) distinguishes a finite sampling bias from time and radial grid effects. R750 and R751 test imposed neutral gradients. [R752](../round752/split/report.md) separates phase along the unperturbed ray from the sampling path contribution. R753 is preparing a mutual source test.

## Dec 15, 21:58

[R750](../round750/gradient/report.md) and [R751](../round751/composition/report.md) pass imposed-gradient acceleration and clock tests. [R754](../round754/background/report.md) finds large background sensitivity of projected RMS in a gradient. [R753](../round753/pair/report.md) completes 24 pair and single tests. [R755](../round755/arrival/report.md) confirms a 56-unit delay with disjoint tails but fails plateau height. [R756](../round756/echo/report.md) and [R757](../round757/direction/report.md) resolve two halves of the transient. [R758](../round758/bare/report.md) and [R759](../round759/zero/report.md) remove the neutral field and still obtain delayed signals, closure and clock shifts. R761 (`../round761/signals/signals.html`) plots coarse traces including the R760 linear control. R762 measures empty locations. R763 varies source amplitude. R764 and R765 address unequal compositions and transient recoil.

## Dec 15, 23:13

[Empty probes](../round762/emission/report.md) and [amplitude scans](../round763/source/report.md) isolate a nonlinear scalar signal. [Mixed pairs](../round764/composition/report.md) and [front impulse](../round765/front/report.md) motivated longer runs. [R766](../round766/late/report.md) and [R767](../round767/late/report.md) see sustained attraction over 480–720. [R768](../round768/energy/report.md) limits universal charge per launch energy for dispersing data. [R769](../round769/distances/report.md) finds distance exponents 2.016 and 1.032. [R776](../round776/gradient/report.md) checks their relation without the source strength. R770 rotor, R771 XY, R775 half step and R772 angular probes dispatched. Four waiting R770 jobs on cloudml3 moved to cloudml5 before they started. Keep cloudml reserved for other training.

## Dec 15, 23:20

[R773](../round773/clock/report.md) predicts mixed clock shifts using the measured empty field and motion. [R774](../round774/late/report.md) separates evolving distance and oscillatory readout. [R777](../round777/null/report.md) derives zero bending of the neutral mode in the smooth aligned exterior and a finite-period directional response. [R780](../round780/bound/report.md) bounds that long-wave response for every spacing. R779 queued on cloudml3 and cloudml5 compares a third receiver P in the same source configuration.

## Dec 15, 23:29

[3D extension R781](../round781/limit/report.md) bounds long-wave sensitivity in all directions, and [R782](../round782/packet/report.md) checks axial group response at finite wavelengths. [R783](../round783/front/report.md) resolves three speeds in nonlinear pair histories consistent with independent acoustic predictions to .103%. [R772 header correction](../round772/angles/correction.md) made before the linear control started. R784 queued two 100M radial tests of the [R778 forecast](../round784/loss/predictions.md).

## Dec 15, 23:54

[R770 rotor](../round770/distances/report.md) reproduces R769. [R771 XY](../round771/distances/report.md) retains attraction despite a changed speed. [R786](../round786/speeds/report.md) resolves a major sensitivity of the original acceleration estimator. [R772](../round772/angles/report.md) passes all primary angular tests. [R778](../round778/relax/report.md) finds relaxation to near the W profile, with enhanced oscillations. [R785](../round785/clock/report.md) studies M and W reading a shared source. Pending runs cover P, XY boosts, anisotropy, 3D projected centroids and radial refinement in R779 and R787–790. R775 half step and R784 long lifetime remain in queue or running.

## Dec 16, 00:21

[R775](../round775/distances/report.md) confirms late acceleration and clock exponents are stable under halving dt. [R779](../round779/equal/report.md) adds P and finds acceleration spread 2.4–5.5% and age spread 1–29 ppm. [R787](../round787/motion/report.md) shows the XY boosted counter loses circularity and localization. [R788](../round788/angles/report.md) finds anisotropic travel times matching the ellipsoid prediction, with an interactive plot (`../round788/angles/directions.html`). [R789](../round789/volume/report.md) checks projected volume motion. [R791](../round791/uniform/report.md) removes axial layering as a control. [R792](../round792/mixing/report.md) finds the full dominant mass-block carrier remains while the original phase cancels. R793 refines that diagnostic at h=.02. R794 refines the homogeneous composition test radially. R795 tests velocity dependence of the phase loss.

## Dec 16, 00:59

[Long radial loss](../round784/loss/interim.md) passes the first .05 forecast at 41.71M. The finer trajectory remains in progress. [Volume comparison](../round790/volume/report.md) confirms a roughly 4% acceleration enhancement in XY. [Homogeneous receivers](../round791/uniform/report.md) and [radial refinement](../round794/radial/report.md) leave a 26 ppm age difference. R803 and R811 test resolution and separation.

[Cross-profile rates](../round798/transfer/report.md) transfer, though [long flights](../round799/long/report.md) show strong XY deformation. [Order-only counts](../round804/events/report.md) need dense sampling. [Learned local counters](../round810/local/report.md) remove the graph projection with late errors. [Internal translation](../round809/translation/report.md) changes inferred speeds much more in XY. [Branch comparison](../round812/prediction/report.md) distinguishes axial and transverse baselines.

[Consistent tracking](../round802/center/report.md), [weaker gradients](../round805/weakfield/report.md), [finer grids](../round806/finest/report.md), [volume tracking](../round807/volume/report.md) and [changed preparation](../round808/boost/report.md) all retain the fast XY discrepancy. [R813](../round813/transfer/protocol.md) and [R814](../round814/step/protocol.md) test the independent balanced wave speed across profiles and half steps. The balanced geometry was selected externally. No dynamic selection of that geometry, autonomous reunion or universal gravitational coupling follows from the present results.

## Dec 16, 01:15

[R813](../round813/transfer/report.md) passes the joint rate, imposed-gradient acceleration and phase test on W M P. The tolerances admit .71164–.71857. [R825](../round825/centers/report.md) retains the sign of profile differences but fails detector precision. [R803](../round803/refine/interim.md) half-dt age shift is stable. [R817](../round817/local/report.md) transfers order-only counting to translated histories.

[R815](../round815/disorder/report.md) shows projected rates can conceal 3% branch splitting. [R816](../round816/selection/report.md) proves balance for common strain in a restricted limit. [R820](../round820/loading/report.md) shows that any nonuniform axial loading can favor imbalance for long enough periods in that limit. [R819](../round819/relax/report.md) reduces splitting by downhill edits with a global field relaxation assumption. R822 removes instantaneous equilibration. R818 tests random settings and R821 tests nonlinear clocks before and after R819. R823 removes the boost and R824 halves radial spacing. Cloudml remains reserved.

## Dec 16, 01:19

[R818](../round818/disorder/report.md) passes the rate and retention criteria on four open walks. [R821](../round821/relaxed/report.md) shows better agreement between clock and wave speed in three pairs after strain-based relaxation. R827 is the next six paired tests. [R822](../round822/local/report.md) introduces finite relaxation but pays work to switch. [R826](../round826/transition/report.md) proves a fixed-strain switching obstruction and verifies it for all 320 R819 endpoints by exhaustive offset comparison. R823 mixed passes timing and response after removing contraction but only retains .878 at the faster kick.

## Dec 16, 01:42

[R803](../round803/refine/report.md) and [R814](../round814/step/report.md) pass controlled refinement. [R811](../round811/distance/report.md) tests the age gap at D240. [R831](../round831/phase/report.md) finds +25.63 ppm averaged over five phase offsets. [R835](../round835/arrival/report.md) finds a transient aligned with retarded time. [R836](../round836/forecast/protocol.md) tests a frozen D300 prediction and [R840](../round840/source/protocol.md) scales the source.

[R823](../round823/kicks/report.md) passes all joint rate and motion criteria without a Lorentz launch, but all stronger kicks fail projected retention. [R838](../round838/local/report.md) tests ordered detection. R832 extends flight and R839 will retain spatial samples. [R827](../round827/transfer/report.md) replicates R821 in 5/6 additional pairs. [R828](../round828/store/report.md) can fund switches by adding storage. [R829](../round829/waves/report.md) shows passive switches can aggravate splitting. [R833](../round833/transfer/report.md) tests delayed funding, R834 measures clocks on the R828 endpoints. [R830](../round830/planar/report.md) finds an anisotropic matter counterexample. [R837](../round837/bound/report.md) gives a sufficient energy bound near the absolute floor.

## Dec 16, 01:51

[R841](../round841/models/report.md) compares rival clock laws. [R844](../round844/speed/interim.md) favors the square root at measured speeds on three new kicks. The two fastest lose projected power and the largest kick misses the launch-to-rate prediction. [R845](../round845/speed/protocol.md) repeats on M and P. [R846](../round846/response/protocol.md) tests motion and timing in signed gradients. [R842](../round842/align/report.md) finds equal-energy orientations with distinct wave spectra. [R843](../round843/response/protocol.md) predicts a transient from the scalar wave alone. Overlay (`../round836/forecast/arrival.svg`) includes D300 forecast pending full data.

## Dec 16, 02:02

[R836](../round836/forecast/report.md) passes at D300. [R843](../round843/response/report.md) predicts the retarded clock difference from the scalar wave alone, RMS 113 microtime vs 255 empirical. [R840](../round840/source/interim.md) confirms scaling with incident field strength. [R848](../round848/front/protocol.md) compares step durations. [R850](../round850/pulse/protocol.md) removes the incoming field again and tests memory. Predictions were frozen before outcomes.

[R834](../round834/store/report.md) passes against random edits but jointly improves only five of eight untouched paths. [R824](../round824/radial/report.md) confirms the small composition contrasts survive radial refinement. [R845](../round845/speed/interim.md) extends fast launches to M and P. R847 (`../round847/volume/results.txt`) greatly reduces tracker dependence by measuring phase along each trajectory. Displacement-only trackers have fit failures. [R849](../round849/refine/protocol.md) halves dt and [R851](../round851/energy/protocol.md) compares projected intensity with field energy. All 28 GPU processes verified in audit144. Cloudml stays reserved.

## Dec 16, 02:10

[R844](../round844/speed/report.md) and [R845](../round845/speed/report.md) complete all twelve kicks, fixed-speed causal RMS .000317. [R849](../round849/refine/report.md) passes half dt. [R847](../round847/volume/report.md) matched paths favor square root. [R851](../round851/energy/report.md) finds .9773 energy retention despite .7815 projected power at the fastest W kick. R853 repeats on M and P, R854 doubles the W flight. [R846](../round846/response/interim.md) fails the fastest acceleration test, [R855](../round855/motion/protocol.md) checks volume motion.

[R840](../round840/source/report.md) confirms the transient across four measurements. [R848](../round848/front/report.md) fails the 30% heuristic and confirms the more specific 13% forecast. [R850](../round850/pulse/protocol.md), [R852](../round852/reverse/protocol.md) and [R856](../round856/weak/protocol.md) test pulse removal, sign and amplitude. [R839](../round839/local/interim.md) finds a local counting limitation. [R784](../round784/loss/interim.md) completed 100M for dt=.05, finer run continues.

## Dec 16, 02:25

[R839 local tracking](../round839/local/report.md) passes full sampling with irregular endpoint count errors. [R853](../round853/energy/report.md) confirms >96% R40 energy retention across the other two profiles. [R846](../round846/response/report.md) and [R857](../round857/gradient/report.md) fail axis response. [R855](../round855/motion/report.md) passes kinetic volume acceleration with sensitive endpoints. [R859 and R861](../round859/center/report.md) fail at the energy centroid. R867 transfers to M P, R868 separates interaction energy. R866 tests local tracking.

[R850](../round850/pulse/report.md) confirms late differential rates after pulse removal. [R852](../round852/reverse/interim.md) and [R856](../round856/weak/interim.md) reverse and scale the effect through t=719. R862 extends the reference for t=720. [R858](../round858/memory/report.md) predicts ringing. R860, R863 and R865 extend observations to 1080. R864 varies arrival time and R869 adds P. Cloudml remains reserved.

## Dec 16, 02:49

[Longer flight](../round854/flight/report.md) retains 97.43% R40 energy. [R867](../round867/profiles/report.md) finds raw energy acceleration overshoots 12.69% and 11.47% in M and P. [R868](../round868/interaction/report.md) separates the gradient cross term in W. [R874](../round874/boost/report.md) passes on prepared boosts even before correction. R876 and R879 cross the two choices. [R871](../round871/events/report.md) and [R878](../round878/transfer/report.md) test event counts. Independent acquisition degrades inference and P is sensitive to calibration.

[R852](../round852/reverse/report.md) and [R856](../round856/weak/report.md) confirm the signed response. [R864](../round864/delay/report.md) changes its sign by changing arrival time. [R869](../round869/third/interim.md) transfers to P. [R870](../round870/drift/report.md) resolves a small additional carrier change in radial evolution. [R873](../round873/symmetric/report.md) removes recoil while retaining the differential signal. R882 extends to P, R883 replays an actual source and R884 halves the time step. R872 tests cancellation, R875 tests return, R877 provides a late W comparison. R860, R863 and R865 extend duration. Cloudml stays reserved.

[R876](../round876/transfer/report.md) improves M and P acceleration but fails the joint primary test on both. Audit151 (`../round494/moving/audit151.txt`) sees 28 project GPU processes across cloudml2–5.

## Dec 16, 03:06

[R880](../round880/path/report.md) proves the measured late age excess exceeds the ideal conformal point-clock bound for any causal path in the imposed scalar background. [R881](../round881/cone/report.md) gives a finite-spacing speed-split obstruction. [R885](../round885/slow/protocol.md) shows duration-dependent ringing and small carrier shifts, nonmonotone with pulse duration. [R886](../round886/flow/report.md) identifies local frequency mixing as necessary and sufficient for common speed at fixed period. [R889](../round889/plane/report.md) finds transverse independence matters for isotropic convergence.

[R890](../round890/count/report.md) recovers the M−W reversal with a causal phase-only comparator. [R860](../round860/memory/report.md) observes +17.20, −24.65 and −17.19 ppm over successive windows after the pulse. [R863](../round863/third/report.md) gives P rates +24.47, −20.51 and −29.58 ppm. [R872](../round872/echo/report.md) cancels M−W over one interval but leaves P−W response in a later interval. [R873](../round873/symmetric/report.md) removes recoil while retaining the differential signal. [R883](../round883/replay/report.md) reproduces most of the measured D200 response from the scalar trace alone.

[R879](../round879/boost/report.md) confirms prepared boosts pass the corrected acceleration tests, while [R876](../round876/transfer/report.md) shows M and P fail the full joint test under the same correction. R888 selective pulse separation is running. R891 signed source replay is running. Cloudml remains reserved.

## Dec 16, 03:08

R875 (`../round875/return/latest.log`) completes the zero-area return pulse. Motion leaves and returns near launch, and M−W odd rates are −51.96 and −56.29 ppm, matching frozen predictions within 0.12 ppm. [R885](../round885/slow/report.md) finds nonmonotone pulse-duration response with carrier shifts approaching zero near long-pulse transform notches. [R889](../round889/plane/report.md) shows independent two-dimensional mixing can recover an isotropic common speed, while transverse correlations retain a 4.70% gap. [R890](../round890/count/report.md) recovers the clock reversal causally with dense phase streams and documents a cadence threshold. R892 transverse mesh refinement, R888 selective cancellation and R891 signed source replay remain active.

## Dec 16, 03:16

[R895](../round895/replay/report.md) transfers the causal phase-only comparator to both the actual source and scalar replay. The early mismatch is 147 microtime. The late slope mismatch remains +6.01 ppm, so scalar replay is strong but not exact at the late window. The zero-area return differential is −3714 versus −3666 microtime. R892 radial and R893 axial refinement are still running. R896 extends replay to P.

## Dec 16, 03:25

[R894](../round894/limit/report.md) derives an O(L^-2) slow-forcing work bound under spatial localization, but shows receiver second-moment escape prevents a current localization theorem. [R899](../round899/phase/report.md) cyclically shifts incident internal phase. These are linearized radial predictions. Their phase-averaged age is within .0703 microtime of the scalar prediction. Nonlinear tests are pending. R893 axial refinement, R892 transverse refinement, R888 separation, R896 P replay, R897 gradient replay and R898 sign control continue.

## Dec 16, 03:40

[R894](../round894/limit/report.md) shows slow forcing alone does not prove vanishing memory because receiver tails carry most of M/P second moments. [R900](../round900/tail/report.md) finds outer source response negligible for short pulses but dominant near transform zeros. R897 (`../round897/gradient/latest.log`) restores the measured gradient and reduces replay early RMS to 86.7 microtime while leaving the late residual +7.71 ppm. [R896](../round896/source/report.md) transfers the late residual to P, +7.43 ppm, while P−M is only −.15 ppm. [R884](../round884/refine/report.md) confirms time-step stability. [R892](../round892/radial/report.md) passes radial refinement. R893 axial refinement and R902 round-trip timing are active. R903 source-interaction control passed CPU identity checks and is active.

## Dec 16, 03:41

[R900](../round900/tail/report.md) finds outer radial response negligible for short pulses but 35% of M ringing near the s=32 notch and 83% at s=64. [R897](../round897/gradient/report.md) shows measured gradient restores early replay timing and acceleration but not the late discrepancy. [R892](../round892/radial/report.md) passes dr refinement. [R896](../round896/source/report.md) transfers late replay residual to P, while P−M is nearly unchanged. R902 extends D200/D240/D300 to test round-trip timing. R903 source-region cross-term intervention is running after exact CPU split checks. R899 nonlinear phase-alignment runs are running after linear prediction corrections.

## Dec 16, 03:45

[R888](../round888/separation/report.md) passes all six signed-slope predictions and three age range tests. [R898](../round898/flip/report.md) changes late odd rate by only −.026 ppm after restoring the scalar gradient. [R887](../round887/smooth/report.md) passes the fixed-area smooth pulse check. The R899 values remain linear predictions. R902 D300 pilot needed a larger box and both replacement pilots passed. R904 compares a smaller source mask and a zero-mask numerical control. GPU audit (`../round494/moving/audit154.txt`).

## Dec 16, 03:47

[R905](../round905/third/protocol.md) extends the modified source dynamics to P. Audit155 (`../round494/moving/audit155.txt`) confirms all 28 project devices have live experiments on cloudml2–5. The R904 zero-mask pilot needed a filename handling fix for the negative radius. The corrected pilot passed. [R901](../round901/motion/report.md) compares the timing of the late residual at three distances. [R902](../round902/roundtrip/protocol.md) records the prospective test.

## Dec 16, 03:58

[R899](../round899/phase/report.md) nonlinear phase test passes at all apertures, RMS .391 ppm at R36. The late mean residual remains 7.93 ppm with endpoint correction. [R908](../round908/dipole/report.md) predicts source motion. [R909](../round909/scattered/report.md) allows deformation. [R911](../round911/transfer/report.md) includes finite receiver response and corrects R901 endpoint bias. R902 extended timing is pending. R910 and [R912](../round912/return/protocol.md) test odd/even interventions across three separations. [R907](../round907/rotor/report.md) obtains a common speed under a prescribed planar bond assignment. Audit157 (`../round494/moving/audit157.txt`) found 28 active project GPUs, excluding reserved cloudml.

## Dec 16, 04:06

[R913](../round913/cubic/report.md) constructs common 3D long-wave speed .8784655059–.8784655286 by coordinated cubic folding. It assumes a lattice, reflected placement and synchronization. [R914](../round914/causal/report.md) recovers phase contrasts with a fixed-site causal detector. [R906](../round906/scatter/report.md) rejects a scalar monopole explanation and flags distributed charged interaction terms. [R915](../round915/strength/report.md) finds that a scalar dipole improves R36 prediction at all three source amplitudes. [R917](../round917/path/report.md) and [R918](../round918/charged/report.md) calculate the difference between moving and fixed detectors. [R919](../round919/positions/protocol.md) predicts a detector sign reversal on R902 histories. [R920](../round920/swap/protocol.md) changes the source profile and is queued after R903. R912 is queued after R893 and R784, with one lane active.

## Dec 16, 04:09

[R893](../round893/axial/report.md) axial refinement passes. [R902 partial](../round902/roundtrip/interim.md) gives 7.071 ppm excess versus R911 7.339 at D240 and 12.668 versus 11.472 at D200. D300 pending. [R923](../round923/mask/protocol.md) predicts finite-mask dependence. [R916](../round916/async/report.md) confirms disjoint shift schedules with paired local clocks and a shared reference. Audit158 (`../round494/moving/audit158.txt`) confirms 28 live GPU processes after R893 handed off to R912.

## Dec 16, 04:12

[R903](../round903/feedback/report.md) passes. Removing source-region interactions at radius 80 reduces R36 late discrepancy from 8.248 to .626 ppm, with early age change .458 microtime RMS. R904 controls, R905 third profile, R910 parity and [R924](../round924/transverse/protocol.md) refinement pending. [R784](../round784/loss/report.md) both radial runs reach 100M, with Z retaining .761 and .787 at two steps. [R922](../round922/latent/report.md) disjoint exposed readings pass 94/100 bounded-dropout panels after orbit correction, requiring local simultaneous references. Audit159 (`../round494/moving/audit159.txt`) confirms 28 live GPUs on cloudml2–5. R924 on cloudml2 uses volatile shared memory for project output due to limited overlay capacity. Fetch completed outputs promptly.

## Dec 16, 04:25

[R902](../round902/roundtrip/report.md) completed. All three onset tests pass, residual correlation highest at 2D/c, and R911 lowers RMS from 8.625 to .825 ppm. [R919](../round919/positions/report.md) predicts the detector sign reversal at all distances. [R931](../round931/retarded/report.md) tests late motion corrections. [R904](../round904/control/report.md) fails the small-mask halving criterion. [R905](../round905/third/report.md) transfers to P. [R923](../round923/mask/report.md) and [R927](../round927/parity/report.md) predict the small-mask sign reversal. [R929](../round929/nonlinear/report.md) reduces its residual. [R930](../round930/quadrupole/report.md) rejects a large scalar quadrupole and documents an unstable stencil. [R925](../round925/mixing/report.md) gives a deterministic local growth mechanism with slow convergence. [R926](../round926/reference/report.md) reduces online reference requirements to one calibrated clock but finds high drift sensitivity. Audit161 (`../round494/moving/audit161.txt`) records 28 live GPUs in R910, R912, R920, R924 and [R928](../round928/matrix/protocol.md). [R932](../round932/core/protocol.md) queued after R910. R924 and R928 on cloudml2 use shared memory.

## Dec 16, 04:44

[R910](../round910/parity/report.md) finds larger odd than even effects, fails additive closure and gets the opposite even sign from R927. [R935](../round935/residual/report.md) radial nonlinearity alone leaves the late discrepancy. [R937](../round937/accelerations/report.md) mutually accelerated points fit the W-source late errors within .43 ppm but miss the receiver centroid. [R920 preliminary](../round920/swap/interim.md) M source at D240 increases the post-return discrepancy to 14.871 ppm versus 12.426 predicted, pending complete histories and D300. [R933](../round933/drift/report.md) succeeds on predictable drift but fails unseen drift. [R934](../round934/front/report.md) finds lattice tails outside the low-frequency cone. [R936](../round936/readout/report.md) and [R939](../round939/scale/report.md) improve post-pulse clocks, with failures on moving fast bodies and fixed instruments left behind. [R940](../round940/transfer/protocol.md) freezes new source tests. Audit163 (`../round494/moving/audit163.txt`) found 28 active GPUs on cloudml2–5. [R938](../round938/triple/protocol.md) pulse and [R944](../round944/tangent/protocol.md) source linearization jobs queued after R920/928. Keep cloudml reserved.

## Dec 16, 04:52

[R941](../round941/intrinsic/report.md) corrects historical post-pulse rates online with exposed channels only, requiring dense prior calibration. [R943](../round943/center/report.md) finds most of the receiver displacement discrepancy at twice the internal frequency and freezes a ten-contrast transfer. [R928 D240 prefix](../round928/matrix/interim.md) has 13.349 and 11.895 ppm excesses with a −1.644 ppm P−M residual after dipole correction. Audit164 (`../round494/moving/audit164.txt`) records 28 active GPUs. [R945](../round945/impulse/protocol.md) six equal-impulse tests queued after R924 with a separate finite-size calculation R946. [R947](../round947/reunion/protocol.md) six closed-path tests queued on cloudml3 after R912. Model predicts an age gain at return due to positive field during reversal.

## Dec 16, 04:56

[R920](../round920/swap/report.md) passes the M-source post-return test, 12.455→2.643 ppm. Late coupled prediction misses by −9.746 and −1.732 ppm despite improved demodulated trajectories. [R948](../round948/sourcephase/protocol.md) queues four phase rotations and two receivers per rotation. [R942](../round942/front/report.md) bounds fastest axial bands in the balanced refinement and identifies a fixed-palindrome excess. Audit165 (`../round494/moving/audit165.txt`) confirms 28 active GPUs as four R938 pulse jobs take over R920 lanes. Cloudml remains reserved.

## Dec 16, 05:09

[R928](../round928/matrix/report.md) P-source test completed, 10.723→1.107 ppm. On the ten new contrasts R937 improves post RMS to 1.389 but worsens late RMS to 5.792. R943 passes all three trajectory criteria. [R952](../round952/endpoints/report.md) measured endpoints change the late prediction by less than .1 ppm. [R954](../round954/finite/report.md) finite scalar dynamics leave 4–7 ppm at D240. [R940](../round940/transfer/report.md) and R941 transfer at moving centers, but [R950](../round950/age/report.md) finds accumulated age failures. [R946](../round946/impulse/report.md) predicts a transient axial velocity spread and [R951](../round951/reunion/report.md) predicts positive reunion gains. [R957](../round957/volume/protocol.md) queues six volume measurements after R945. Audit166 (`../round494/moving/audit166.txt`) verifies 28 live GPUs.

[R949](../round949/oblique/report.md) extends R942 to a sharp limiting cone for energy in the separable linear model. [R953](../round953/audit/report.md) independently encloses scalar inequalities and checks the proof. [R956](../round956/nonlinear/report.md) extends the upper bound to nonlinear histories with h times maximum field tending to zero. Vacuum scaling is essential. [R958](../round958/pulse/report.md) reproduces the fast vacuum exception directly on an axial nonlinear lattice.

## Dec 16, 05:10

[R955](../round955/cadence/report.md) corrects an important time-step bias. D240 post P−M residuals after dipole move from −2.636 and −1.643 to −1.014 and −.002 ppm for M and P sources. Intermediate dt confirms second-order convergence of the one-way calculation. Late residuals remain large.

## Dec 16, 05:11

[R959](../round959/half/protocol.md) queued five full nonlinear dt=.01 runs for the P−M comparison. R948 first phase worker passed pilot on cloudml5. R957 queued on the six R945 lanes. Audit167 (`../round494/moving/audit167.txt`) records the live devices.

## Dec 16, 05:27

[R924](../round924/transverse/report.md) transverse intervention effects stable to .00203 ppm. [R932](../round932/core/report.md) small radius even removal accounts for the sign reversal. [R960](../round960/doppler/report.md) moving receiver exposure improves 16/16 charged timing comparisons. [R963](../round963/dressed/report.md) prior neutral exposure leaves most of the late miss. [R964](../round964/dispersion/report.md) one-way radial refinement moves late rates below .020 ppm. [R968](../round968/phase/protocol.md) freezes the sampling effect on R948. [R961](../round961/species/report.md) finds limitations of cross-species clock transfer. [R967](../round967/age/protocol.md) freezes a zero-area accumulated age test.

[R962](../round962/rotor/report.md) achieves the sharp limiting speed with a local visit-count walk, retaining transverse copying and a prescribed medium. [R966](../round966/aperiodic/report.md) directly evolves pulses with independent counter perturbations and an independent-vertex control. [R969](../round969/walk/protocol.md) queued nine signed impulse and rest experiments with arithmetic axial bonds on cloudml2–5. Audit168 (`../round494/moving/audit168.txt`) confirmed 28 GPUs after R924 and R932 completed. Keep cloudml reserved.

## Dec 16, 05:32

[R945](../round945/impulse/report.md) completed six impulses. R36 measured axial speed spread 1.29% fails while rate residuals pass at both strengths. R946 predicts the effects within .014 ppm. [R971](../round971/gradient/report.md) phase-gradient velocity has .20% spread but assumes a local boost. [R970](../round970/coast/protocol.md) queued on cloudml2 GPUs 6,7 and cloudml4 GPU4 after R957. Audit169 (`../round494/moving/audit169.txt`) found 28 active GPUs in R912, R938, R944, R948 and R957. Cloudml remains reserved.

## Dec 16, 05:37

[R965](../round965/audit/report.md) extends the speed certificate to any common sequence of 0110 and 1001 motifs with common counter phase. [R975](../round975/curvature/report.md) finds the measured higher-order impulse contrast reverses under a 20-unit window change. R972 (`../round972/energy/scores.txt`) preliminary independent energy and momentum velocities give much smaller spreads in linear response. R967 (`../round967/age/partial.log`) W and M only already fail the absolute 100 microtime target on the stationary three-pulse test. P pending. Audit171 (`../round494/moving/audit171.txt`) 28 GPUs active including three R969 jobs, keep cloudml reserved. R969 synthetic (`../round969/walk/synthetic.log`) signed scoring passes.

## Dec 16, 05:44

[R938](../round938/triple/report.md) complete, all three rate tests pass. Intrinsic odd RMS 19.72→5.45 ppm. [R967](../round967/age/report.md) age RMS 1168→509 microtime, five of six outside 100. [R979](../round979/memory/report.md) even M/P ages still growing at ~1 ppm. R976 (`../round976/stationary/late.txt`) reproduces corrected even means within 4 microtime with the quadrupole contribution essential. [R978](../round978/halfdrive/protocol.md) six half-amplitude checks queued after R948 and R969, signed predictions (`../round978/halfdrive/forecast.log`) frozen. [R973](../round973/coastage/report.md) finite model predicts R945 high corrected mean within 2.25 microtime RMS. [R972](../round972/energy/report.md) independent continuum stress velocity spread .057%. [R980](../round980/sphere/protocol.md) spherical volume forecast after seeing low P only.

[R974](../round974/lines/report.md) independent lines split common long-wave curvature from worst-case speed. Rare environments defeat uniform estimates. Typical macroscopic sources remain open. Audit174 (`../round494/moving/audit174.txt`) 28 devices on cloudml2–5, keep cloudml reserved.

## Dec 16, 05:46

[R957](../round957/volume/report.md) both full nonlinear volume velocity criteria pass with .158% and .164% spreads. Axial records reproduced bytewise. At volume velocity the largest axial tracked rate miss increases to .704 ppm. [R980](../round980/sphere/report.md) predicted .156% from the dipole. [R976 report](../round976/stationary/report.md) documents the second-order field and readout cancellation. Audit175 (`../round494/moving/audit175.txt`) 28 GPUs after R957 transitions into R969 and R970.

[R944](../round944/tangent/report.md) even sign restored with tangent dynamics but source motion check fails. R981 (`../round981/isotropic/results.txt`) spherical shell control suppresses late M and P gains, supporting the R976 quadrupole interpretation.

## Dec 16, 05:58

[R912](../round912/return/report.md) both larger distances pass odd return tests. Even forecast still misses. [R977](../round977/coupled/report.md) positive-density transverse mismatch excludes the original speed at fixed histogram. Modified dense parallel bonds retain a sharp cone. [R983](../round983/energy/report.md) conditional periodic total impulse law, scalar radiation adjustment brings 12 impulse ratios within .048% of unity. Stress velocity spread under .079% at R36 through width 600. [R984](../round984/stretch/report.md) slower pulses reduce the normalized even age error but increase single-history errors at matched onset. The same pulse delayed can change sign. [R982](../round982/stretch/) nonlinear monopole checks independently reproduce the large odd response.

[R985](../round985/finewalk/protocol.md) nine half-spacing arithmetic-axis tests with volume measurement queued on cloudml2 and 3. Audit178 (`../round494/moving/audit178.txt`) 28 live GPUs. Keep cloudml reserved.

## Dec 16, 06:13

[R986](../round986/audit/report.md) extends total impulse to compact spherical launches with a transverse moment correction. [R988](../round988/stress/report.md) direct numerical check across 12 drives closes within 8.17 ppm by moment and 9.34 by stress. Finite core recoil remains separate. [R982](../round982/stretch/report.md) nonlinear shell confirms onset dependence. [R987](../round987/adjoint/report.md) adjoint reproduces first order and predicts 14 sign changes for P. [R989](../round989/adversarial/report.md) five-pulse cancellation achieves 5.42 microtime corrected odd RMS, delay raises to 2202, single-sign failures persist.

[R969 partial](../round969/walk/partial.md) W passes, P speed passes and both clock criteria fail. [R990](../round990/offset/protocol.md) three P position controls queued on cloudml3 after R947. Audit180 (`../round494/moving/audit180.txt`) 28 active GPUs including five R985. Keep cloudml reserved.

## Dec 16, 06:18

[R947 partial](../round947/reunion/partial.md) two reunion records show the predicted positive gains. High W misses the reversal displacement criterion as anticipated. [R993](../round993/returnvolume/protocol.md) three high volume reruns queued after R970 and R969. [R991](../round991/direction/report.md) projection removes most of P's even error but leaves the directional effect. [R992](../round992/sampling/report.md) local boost sampling is insufficient.

R988 third step (`../round988/stress/convergence.log`) independent dt=.01 reduces maximum global moment closure error to 2.033 ppm and stress to 2.337. Ratios 3.996–4.022. Audit181 (`../round494/moving/audit181.txt`) verifies 28 active GPUs, including seven R985 and four R947.

## Dec 16, 06:29

[R947](../round947/reunion/report.md) all six tracked ages pass and motion fails W reversal. [R970](../round970/coast/report.md) all three late rate and speed checks pass. R973 (`../round973/coastage/future.log`) corrected mean age discrepancies ≤.268% tracked. [R969](../round969/walk/report.md) W passes, M and P fail even and odd timing at finite arithmetic spacing. Their opposite drifts nearly cancel. [R994](../round994/flat/report.md) species-specific zero-area waveforms defeat the whole five-constant family at first order, nonlinear odd check confirms. [R998](../round998/arithreturn/protocol.md) nine arithmetic-axis round-trip runs queued after R959/R978. Matched rest ends at 960 so extrapolate final positive gains using last rest increment. Audit182 (`../round494/moving/audit182.txt`) 28 active GPUs. Keep cloudml reserved.

## Dec 16, 06:29 update

R991 now shows M's signed odd residual reduces to −.377 ppm after changing to projected phase and using measured rest drift in the absolute relativistic ratio, while P remains −8.51 ppm. This makes M less anomalous and leaves P as the key directional case. R995 restores the omitted source mean and finds |Jdev| ≤11.1 ppm with a long taper. R970 and R973 jointly show uniform-medium relativistic timing survives late coasting, with both raw and corrected tracked phase. Audit183 (`../round494/moving/audit183.txt`) confirms 28 active devices.

## Dec 16, 06:31

[R948](../round948/sourcephase/report.md) uniform kinetics, measured late span 14.067 ppm, one-way span 24.504, excess span 20.769. Mean excess 25.583 versus 26.043 predicted. [R968](../round968/phase/report.md) sampling correction improves centered RMS error 8.10 to 5.42 ppm, slightly worse than zero centered response 5.24.

## Dec 16, 06:41

[R999](../round999/common/report.md) one waveform nulls 15 first-order features, produces W−P odd gap 3368 microtime, verified nonlinear on two steps. R1002 (`../round1002/restore/primary.txt`) restoring the scalar mean breaks those nulls. Original corrected odd gap falls to 239 but even gap is −2895. [R1007](../round1007/counter/report.md) k=±2 accounts for 99.99956% of late R948 phase variation.

R996 (`../round996/neutral/R998forecast.txt`) free pulse field predicts matched return age +5029 microtime, compared with +10943 uniform. [R1000](../round1000/time/protocol.md) independent dt/2 queued on cloudml3 after R990. [R1004](../round1004/body/protocol.md) R1001 weighted body centering queued cloudml2/3 after R959 and R997. [R1006](../round1006/screenreturn/protocol.md) R1003 screened incident wave W and P queued on cloudml2/4 after R993 and R978. Audit184 (`../round494/moving/audit184.txt`) 28 active including first R998. Keep cloudml reserved.

## Dec 16, 06:47

[R1005](../round1005/acoustic/report.md) distinguishes the fixed-spacing acoustic slope from the limiting speed. Local screening predicts free impulses to 261 ppm RMS. [R1003](../round1003/screen/report.md) wave-only screened launch recovers mean age from +5029 to +7977 on matched point paths but raises directional shifts. [R1010](../round1010/moment/report.md) three initial moments explain +1128 microtime change at rest. R1008 (`../round1008/joint/design.txt`) 31-constraint common waveform predicts W−P +381 and +357 on stripped and loaded preparations, nonlinear validation underway.

## Dec 16, 06:57

[R990](../round990/offset/report.md) P at 65000 reverses directional clock shift and misses even mechanical agreement. [R1009](../round1009/history/report.md) rest centroid accelerates and projected directional residual +9.78 ppm survives instantaneous velocity adjustment. [R997](../round997/weakwalk/report.md) half impulse speed ratio 2.000008, overlap scaling fails. [R1011](../round1011/project/report.md) causal free-wave intervention restores original odd and screened even age within .15 microtime. [R1002](../round1002/restore/report.md) restored clocks show repeatable recovery at matched lag. [R1008](../round1008/joint/report.md) same waveform for two preparations, 4/5 readouts pass, R941 fails at full amplitude and passes at half.

R1004 pilots on cloudml3 stopped at a truncated-profile assertion. [Repair](../round1004/body/repair.sh) enlarges only the pilot box, production unchanged. Verify initial.sha256 and pilot.sha256. Both signed jobs now producing. Audit187 (`../round494/moving/audit187.txt`) 28 active across cloudml2–5. Keep cloudml reserved.

[R993](../round993/returnvolume/report.md) W reversal still 5.42% short on volume, late slope sign flips as predicted. All 12 finite-body cases pass. Audit188 (`../round494/moving/audit188.txt`) confirms 28 active including 4 R998 and 3 R1006.

## Dec 16, 07:05

[R1014](../round1014/location/protocol.md) W/M/P rest and signed launches queued after R985, using the complete R969 segment at emitted index 224500. Verify final.sha256 (clarifies R985 center versus box origin and adds W minus). [R1012](../round1012/pinning/report.md) initial energy gradient predicts the wrong sign for all four measured drifts.

[R1013](../round1013/filter/report.md) delayed positive two-edge average reduces odd ringing but distorts the ideal age during passage. The convex lower bound applies to nonnegative filters. [R1016](../round1016/signed/report.md) allowing signed weights while requiring all stored single-history mean shifts ≤100 microtime requires independent noise SD gain ≥50 for P, ≥138 for M and ≥803 for W at 301 taps and lag 150. Other detector classes remain open.

## Dec 16, 07:09

[R959](../round959/half/report.md) independent uniform paired step changes differential by ≤.0323 ppm. R1015 (`../round1015/free/comparison.txt`) retrospective free-field Born comparisons on R969/990/985 and prospective R1014 prediction +.295426 vs +.295388 ppm measured, age at 680 −113.960 vs −114.115. R1014 GPU clocks still queued behind R985. These test different observables.

[R978](../round978/halfdrive/report.md) half-strength stationary age response passes quadratic even and linear odd scaling, relative errors ≤.83%. [R959](../round959/half/report.md) independent dt=.01 P−M comparison changes residual ≤.0323 ppm. [R1015](../round1015/free/report.md) free Born component predicts R1014 +.295426 vs +.295388 ppm.

## Dec 16, 07:14

[R978](../round978/halfdrive/report.md) corrected M half even 145.514, finite model corrected six-mean RMS 1.262 microtime. [R1018](../round1018/transfer/protocol.md) projected incident wave tests on W and P queued behind R1004 and R1006. All four worker PIDs verified. Audit189 (`../round494/moving/audit189.txt`) 28 active, including all nine arithmetic returns. Keep cloudml reserved.

## Dec 16, 07:20

[R1017](../round1017/shape/report.md) shape-only even correction fails on held-out waveform despite strong grouped validation. [R1020](../round1020/memory/report.md) lagged squared scalar differences miss large profile dependence and fail on all four test groups. [R1008 replay](../round1008/joint/replay.sh) verified against retained R1002 compact forward products. R1018 P pilots started after both R1004 signed completions.

## Dec 16, 07:29

[R1004](../round1004/body/report.md) recentering changes P odd projected residual by only +.309 ppm. [R1019](../round1019/center/report.md) gives a conditional continuum test distinguishing directional structure from a scalar and time warp. [R1024](../round1024/observed/report.md) finite records leave 31–61% of norm under a joint fit, but angular prediction misses early M/P residuals. Audit192 (`../round494/moving/audit192.txt`) 28 active, cloudml reserved. [R1021](../round1021/phase/protocol.md) rotated counter and [R1025](../round1025/time/protocol.md) independent site B time step queued. R1022 online estimator and R1023 self response under investigation.

## Dec 16, 07:39

[R1000](../round1000/time/report.md) independent half time step at A changes projected odd residual by +.0034 ppm. [R1022](../round1022/online/report.md) reconstructs incident scalar but late timing remains sensitive. [R1023](../round1023/self/report.md) rigid self field misses B magnitude. [R1026](../round1026/discrepancy/report.md) matched solver resolves the early R1024 discrepancy. [R1027](../round1027/rate/report.md) integrated causal rate estimator with extended isolated tables. [R1028](../round1028/asymmetric/report.md) unseen-pulse dense RMS 2261 → 209 microtime. Omission of target profile in training worsens all six exposures. Audit193 (`../round494/moving/audit193.txt`) 28 active including R1021 and R1025. Keep cloudml reserved.

## Dec 16, 07:57

[R985 P](../round985/finewalk/pilotP.md) fine B rest drift down 75%, projected odd residual +7.58 ppm vs +9.78 coarse. Independent dt test R1025 ongoing. [R1006](../round1006/screenreturn/partial.md) P screened return misses closure both signs. [R1041](../round1041/return/protocol.md) motion-compensated screened return queued using R1040 weights. [R1032](../round1032/radial/protocol.md) transverse refinement started. [R1037](../round1037/restore/protocol.md) restored scalar moving P queued. Audit196 (`../round494/moving/audit196.txt`). Keep cloudml reserved.

[R1029](../round1029/transfer/report.md) restricted feature transfer, [R1030](../round1030/moving/report.md) R1027 detector works better on moving uniform than arithmetic clocks. [R1031](../round1031/tangent/report.md) and [R1035](../round1035/band/report.md) computed variations alone reduce broad-pulse RMS to about 100 microtime but fail R1008. [R1033](../round1033/adversary/report.md) constrained drive increases W−P odd gap after correction. [R1034](../round1034/new/report.md) two new profiles and [R1036](../round1036/extent/report.md) extent control fail single-coefficient halving targets. [R1038](../round1038/carrier/report.md) one coefficient fails moving arithmetic, improves uniform.

## Dec 16, 08:15

[R985](../round985/finewalk/report.md) complete, axial and volume speed spreads 2.56% and 1.41%, fine B directional overlap W/M/P .326/17.048/6.980 ppm. [R1021](../round1021/phase/report.md) counter rotation changes P overlap and projection residuals −7.196/−2.296 ppm. [R998](../round998/arithreturn/report.md) all returns miss joint motion criteria. [R1006](../round1006/screenreturn/report.md) screened even age change matches free-field increment to under 1%. [R1040](../round1040/closure/report.md) motion forecast and [R1048](../round1048/site/protocol.md) opposite-site test. [R1046](../round1046/mixed/protocol.md) coarse M at B active. [R1049](../round1049/cadence/protocol.md) M fivefold denser output queued. Audit198 (`../round494/moving/audit198.txt`) 28 active, cloudml reserved.

[R1039](../round1039/adiabatic/report.md) isolated response predicts preparation-dependent coefficients. [R1042](../round1042/slow/report.md) fixed peak and [R1044](../round1044/area/report.md) equal integrated shift show slowing improves corrected active RMS relative to area for all four profiles over widths 360–1440. [R1050](../round1050/interpolation/report.md) P lookup sensitivity. [R1043](../round1043/cone/report.md) long-wave scalar sensitivity falls quadratically under refinement even for growing periods, conditional on acoustic order of limits.

## Dec 16, 08:24

[R1047](../round1047/longer/report.md) slow equal-area pulse and [R1054](../round1054/common/report.md) six-pair RMS 249.11 → 37.11 microtime with fixed .046, separate refits 35.72. [R1051](../round1051/step/report.md) smaller dt gives 36.99 pairwise, with appreciable shifts of individual clocks. [R1053](../round1053/balanced/protocol.md) opposite lobes and [R1057](../round1057/radial/protocol.md) radial check active.

[R1045](../round1045/phase/report.md) geometric phase accounts for most of M's odd overlap signal. [R1018 P](../round1018/transfer/pilotP.md) preparation shift −1123.32 vs −1127.72 predicted, closure still fails. Audit199 (`../round494/moving/audit199.txt`) 28 active, keep cloudml reserved. [R1055](../round1055/rotation/protocol.md) fine rotation and [R1056](../round1056/screen/protocol.md) screened M queued.

## Dec 16, 08:36

[R1059](../round1059/charge/report.md) fixed cycle action gives energy derivative within .084 ppm of scalar charge in four harmonic profiles. R1058 (`../round1058/action/bound.txt`) all-path scalar gain ceiling violated by raw R947 clocks. [R1062](../round1062/bound/baseline.md) confirms projection also exceeds it while .046 correction puts all six trials below. Wider ramps running. [R1052](../round1052/adiabatic/report.md) forecast, [R1053](../round1053/balanced/report.md) balanced drive three of four halve, [R1057](../round1057/radial/report.md) radial refinement 36.989 → 36.985. [R1061](../round1061/long/protocol.md) width 5760 active.

[R1037](../round1037/restore/report.md) restoration leaves P +9.319 ppm. [R1046](../round1046/mixed/report.md) M detector gap −28.201 coarse B vs +14.965 fine, both below .2 after offline counter-rotation removal. Projected residual changes −6.849 ppm. [R1060](../round1060/slowmove/protocol.md) slower M/P kicks. Audit201 (`../round494/moving/audit201.txt`) 28 active. Keep cloudml reserved. Local disk under 400 MiB, prefer remote volume reductions and compact local results.

## Dec 16, 08:42

[R1058 report](../round1058/action/report.md) two-way pulse ceiling and differential transfer. [R1065](../round1065/consistency/report.md) stationary .046 rule falls inside [.04085,.05098] joint interval across three profiles, two strengths and three motion apertures. Unit prediction off by at most .127% in R970 temporal transfer. [R1066](../round1066/sharp/protocol.md) short-edge stress test queued against R1062 wider ramps. [R1064](../round1064/slow/protocol.md) 11520 duration all four started. [R1025](../round1025/time/report.md) half dt shifts P odd projected residual −.0445 ppm, [R1032](../round1032/radial/report.md) half transverse spacing shifts −.0245 ppm. [Compact transfer](../round1063/compact/report.md) stores exact center trajectories, raw volumes retained remotely. Audit202 (`../round494/moving/audit202.txt`) 28 active, keep cloudml reserved.

[R1061](../round1061/long/report.md) width 5760 six-pair RMS 84.039 raw, 23.209 corrected vs 37.106 previous corrected. All four improve with duration. Same-duration fixed correction slightly worsens M and barely changes P. R1064 pending.

## Dec 16, 09:12

[R1064](../round1064/slow/report.md) 11520 pairwise RMS 13.675 vs forecast 13.688. P individual waveform misses 13.33 microtime despite matching RMS. [R1060](../round1060/slowmove/report.md) slower arithmetic kicks fail timing while motion passes. [R1041](../round1041/return/report.md) compensated P motion passes both signs and apertures, age changes remain large. [R1067](../round1067/inequality/report.md) midpoint contradiction rules out any constant correction for M within the proposed point law, pending dt refinement. [R1069](../round1069/causal/report.md) .046 passes finite irregular ticks, adversarial wide gaps fail.

[R1073](../round1073/direct/report.md), [R1074](../round1074/direct/report.md), [R1075](../round1075/mixed/report.md) direct-center runs active. [R1077](../round1077/midpoint/report.md) time-refined M midpoint active. Audit205 (`../round494/moving/audit205.txt`) all 32 GPUs active including cloudml.

## Dec 16, 09:32

[R1073](../round1073/direct/report.md) direct center replay reduces full-trip RMS to .10–.11% residual after subtracting predicted center jitter. [R1067](../round1067/inequality/report.md) still excludes the uncorrected point-clock law, with M midpoint excess +53.99 after coefficient cancellation. R1066 (`../round1066/sharp/transfer.log`) sharp-edge W misses joint path prediction by 2.44%, while width-200 misses .35%, matching blind finite-response forecast. R1048 (`../round1048/site/latest.log`) site-A P motion has correct sign and magnitude. [R1069](../round1069/causal/report.md) .046 passes finite one/two-frame causal sampling but adversarial gaps fail.

[R1074](../round1074/direct/report.md), [R1075](../round1075/mixed/report.md), R1076 (`../round1076/reunion/report.md`), [R1077](../round1077/midpoint/report.md), [R1078](../round1078/width/protocol.md) remain active or pending. Audit207 (`../round494/moving/audit207.txt`) active GPU processes are still running.

## Dec 16, 09:37

[R1073](../round1073/direct/report.md) direct field sampling reduces W/M/P R947 full-trip corrected RMS to .172/.283/.200% after center-jitter removal, but M coefficient-independent midpoint witness rises to +64.63 microtime under the same direct sample. [R1048](../round1048/site/report.md) site-A P motion reverses sign and matches forecast. [R1066](../round1066/sharp/pilotW.md) width-60 W misses path transfer by +2.29% vs width-200 −.50%, matching blind forecast. [R1079](../round1079/scan/protocol.md) frequency-width scan active across cloudml2/3/4/5. [R1077](../round1077/midpoint/report.md) M dt=.01 midpoint active. Audit208 saw 29 active GPU processes while hosts were transitioning, all four cloudml GPUs are in research pool.
09:38 audit209 verified 32 processes including the width 140 extension. R1073 past-only corrected RMS spans .172–.283%, while .072–.113% refers to predicting the change in projection from wobble.

## Dec 16 research synthesis

[Original goals, claim boundaries and publication plan](../RESEARCH-SYNTHESIS.md). R1049 and R1056 pass cadence and screening forecasts. R1074/75 leave directional errors after past-only tracking. [R1082](../round1082/stretch/protocol.md) doubled-duration test launched including half-step M. Audit214 recorded 32 processes. All five hosts available.

## Dec 16 10:05 allocation change

Reserve all 12 GPUs of cloudml4 and cloudml5 for the user until released. Audit217 verified zero use. R1055, R1078 and R1079 interrupted subsets on these hosts are unscored. R1082 continues on the remaining pool. R1083 proves recovery of up to five exact erasures per band and tests sparse template identification.
