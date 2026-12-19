# R533 • What the live 3D experiments add

Read-only snapshot on 2026-12-15 at 13:22 Singapore time. Cloudml2 (`cloudml2.txt`) and cloudml3 (`cloudml3.txt`) contain the compact scores. No new simulation, queue edit or stop. N counts sites per spatial side. The four queues use pinned periodic 3D evolution. NY=5 allows 125 fields and still suppresses variation in w. NY=1 allows 25 fields. The strongest new result concerns a prepared clock in a localized core.

## Forecast and localization

[R492](../../round492/mixed3d/protocol.md) tests amplitude ≥0.5, absolute phase error <1 rad and minimum E50 ≥0.8 of initial core energy. Fit the central z harmonic 2 phase at t=0,2,…,998 and forecast to 18000. Local means x=y=0. Vector uses the incremental phase of the overlap across all x,y. The last column measures minimum absolute normalized overlap with the initial orientation. Rows use N96 and dt=.2 unless marked. The frequency is .394591845 except the final row.

| Prepared core and seed | Min amplitude local / vector | Max error in rad local / vector | Min E50 ratio | Min overlap |
|---|---:|---:|---:|---:|
| Pure y1 .001 | .666 / .920 | 3.55 / 5.10 | .994 | .401 |
| Pure y1 .0005 | .662 / .920 | 3.46 / 4.76 | .994 | .401 |
| Pure y1 .001 dt=.1 | .631 / .932 | 3.50 / 4.90 | .995 | .429 |
| Pure y1 .001 N144 | .642 / .938 | 4.06 / 5.58 | .995 | .425 |
| Pure y2 .001 | .651 / .935 | .328 / 1.089 | .996 | .390 |
| Mixed even, odd, y2 or zero | .955–.957 / .966–.967 | .039–.041 / .016–.019 | .998 | .99996 |
| Mixed even .407 | .768 / .773 | 1.013 / 1.038 | .891 | .99996 |

The pure core retains energy while the clock loses predictability. Mixing at .394591845 preserves both in the measured window. The .407 mixed case narrowly fails despite almost unchanged orientation. Its larger volume check matters. The .39459 mixed half step passes through t=18000 (.04059/.01818 rad). The N160 mixed checkpoint gives .01609/.00628 through 9000. The N192 pure checkpoint already fails through 13000 at 2.20/2.86 rad, with minimum E50 ratio .996 through 13300. A slow odd instability at γ≈2.47×10⁻⁵ would have only 0.44 e-folds by 18000. The odd sine seed also need not align with that mode.

For [R487](../../round487/clock3d/protocol.md), a post hoc common threshold on transverse RMS times (N/96)^(3/2) of 10⁻⁴ gives first crossings at 4750 and 5400 for full and half y1 seeds. The 650 delay agrees with the predicted 686 to within the 50-unit sampling interval. The dt=.1 crossing is 4900 and N144 and N192 both cross at 4700. y2 crosses only at 11650. The volume factor compares integrated perturbations in the same spatial mesh. The mixed background already exceeds this threshold at launch.

## Other controls and progress

| Queue | Finished / planned | In progress at snapshot |
|---|---:|---|
| R477 cloudml2 | 9/21 scheduled | half steps t=6120–6130 of 20000, single 11730 of 20000, wide .407 2090 of 30000 |
| R452 cloudml3 | 11/11 including short cadence | complete |
| R487 cloudml3 | 5/6 | large 13300 of 18000 |
| R492 cloudml3 | 7/14 | wide .39459 9300 of 18000 |

[R477](../../round477/sector3d/protocol.md) at .39459 reaches 10× initial y RMS at 12080, peaking at .00126 from 8.94×10⁻⁷. Symmetric RMS stays below 7×10⁻¹⁷. Minimum relative E50 is .993 in both. At .407 and .412 the weak noise never crosses, with minima .993 and .944. Small projection of white noise onto the growing mode limits sensitivity. The .414 NY=1 case falls from .344 to .011 of total initial energy in radius 50 (last 5000 mean), making the wide box check especially useful. At .39459 the NY=1 N320 run completed t=30000 with minimum relative E50 .99591 and final 5000 mean fraction .97845. The exterior preparation differs from R487/R492.

[R452](../../round452/core/report.md) confirms detector bias and substantial time step dependence. J44 N256 misses 115 of 201 samples, with 106 retaining >25% of initial energy in radius 25. Halving dt yields 25 misses, all 25 retaining >25%. Mean E25/E0 across [15000,20000) shifts from .3144 to .4295. Clean gives .3148, rev .9061, J38 orig .6852. At N192 the two J44 channel counts agree to .0001 in the late fraction (.28251 and .28241) with identical 130 misses. Precise lifetimes from charge dropouts remain unjustified.

Direct comparison (`blocks.txt`) against the N192 NY=1 reference gives identical detection counts at all 201 samples for both NY=5 controls. Maximum absolute E25 difference is 3.51×10⁻¹² for the symmetric run and .00123 for the noisy run. J44 at dt=.4 gives mean E25/E0 over the last block of .28251, .31438 and .26950 for N192, N256 and N384 respectively. First blocks agree to .004. Late variation is nonmonotonic, and the spread is smaller than the .11508 change at N256 upon halving dt. Of 131 N384 misses, 100 retain >25% of E0. The detector bias persists across volumes, but late retention lacks precision.

## Queue priorities

1. Prioritize mixed volume and timestep tests, especially .407. The late N192 pure forecast already fails. For long stability, target the predicted odd eigenvector and w-dependent modes. These are direct checks on whether an internal observer could keep time.
2. R477 driver on cloudml2 schedules **bigger** and **wideY0.394591845** with identical profile, N256, NY5, dt=.2, T=30000, noise and default seed 1. Both were still pending. The existing duplicate watcher PID 857994 was alive with empty log, waiting on driver PID 829923. Its check requires matching settings and the exact bigger command. No intervention made. The queue count includes both labels and represents 20 distinct planned cases. R492 pure .39459 repeats R487 first with identical center samples (SHA256 prefix 0747b7ab3f6f3b54). Count once.
3. Further R452 detector replays and untargeted weak noise at .412 have low marginal value. R477 wide .414 still addresses volume dependence. A wider mixed test and direct symmetry breaking better address the matter and clock goal.

These tests assume a space, time evolution, initial profiles and pin constraint. They cannot establish spontaneous formation, selection of three dimensions, relativistic universality, gravity or the underlying arithmetic derivation.

[read.py](read.py) and [blocks.py](blocks.py) score remote logs and center arrays in place via [fetch.sh](fetch.sh). The energy triple records initial core fraction, mean over up to 50 full samples preceding the last full sample, and minimum core energy divided by its own initial value. Short and in-progress windows have different endpoints. Center checkpoints are saved every 1000.
