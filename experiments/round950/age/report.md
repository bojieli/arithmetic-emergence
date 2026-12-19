# R950 · Can a corrected clock keep absolute age through a pulse?

The R941 correction improved the tracked late mean age on 16 of 18 signed records. It still left a species spread of **21.3% of the predicted return gain** in the zero-area experiment. A small late rate error alone gives no guarantee of recovered age. On the full pulse the fixed-site M clock’s rate error fell from −4.49 to +0.071 ppm while its age bias grew from −1,078 to −1,756 microtime.

## Protocol and meaning of age

[Protocol](protocol.md) fixes a launch origin and forbids post-pulse alignment. W, M and where available P provide archived 125-channel measurements at the R36 tracked center and at a fixed site. R941 projects onto the launch k2 clock, maps each reading to a common W coordinate C, and integrates dC/(1+g) causally using the existing shape correction trained on R858 tangent records. No pulse parameters enter this correction. The evaluator separately inverts each readout's monotone trajectory on the isolated clock of the same species and site by cubic interpolation. It measures the accumulated difference from simulation time in millionths of one simulation time unit. This comparison uses a full isolated reference and evaluator times. The tracked trajectory, calibrated clock projection and archived sampling resolution are also inputs.

The point benchmark assumes a prescribed free left-moving field b(u), u=t+X, with the archived launch profile. It integrates X′=v, v′=−(1−v²)(1+v)b′(u)/(1+b) and τ′=(1+b)√(1−v²) from rest. Conservation of (1+b)γ(1+v)=1 gives dτ/du=(1+b)² and dt/du=[1+(1+b)²]/2. Thus the net free point age gain is ∫(b+b²/2)du. Independent quadrature agrees with numerical evolution within 0.0000003 microtime on every sign. A finite, responding clock can depart from this point hypothesis through motion, deformation, or changes to the incident field. Errors below include such departures alongside readout errors.

| Signed pair in archive order | Species | Nominal passage | First point gain | Reversed gain |
|---|---|---|---:|---:|
| R860 pulse, R865 reverse | W M | 270–450 | −379323.84 | 380396.16 |
| R856 negative, positive | W M | 270–450 | −94931.49 | 94998.51 |
| R872 echo, opposite | W M P | 150–540 | −212867.02 | 214650.40 |
| R875 return, inverse | W M | 150–540 | 1072.31 | 1072.31 |

Windows use nominal free edges at the initial center. Pre is the preceding 80 units. Late is the last 80 units through frame N−8, inclusive of both endpoints, hence 81 samples at 992–1072 for full and 632–712 otherwise. The clearance and +80 columns use single readings to test endpoint sensitivity. Late rate is a slope of the age residual over that late window. Each signed record has equal weight, including the two polarities that share a baseline. This is a descriptive comparison on existing records.

## Measured RMS across records

Each entry gives raw → corrected. Age units are microtime. The final column is in ppm. Species differences compare M−W and P−W to zero independently of the predicted point gain.

| Site and metric | Passage | Clearance | +80 | Late mean | Late rate |
|---|---:|---:|---:|---:|---:|
| Tracked absolute, 18 | 1059 → 762 | 1854 → 755 | 1341 → 573 | 944 → 364 | 20.47 → 7.77 |
| Tracked differences, 10 | 1329 → 692 | 2345 → 1088 | 1250 → 733 | 1417 → 397 | 28.56 → 11.78 |
| Fixed absolute, 18 | 1124 → 868 | 1854 → 782 | 1340 → 621 | 944 → 838 | 20.47 → 7.87 |
| Fixed differences, 10 | 1328 → 706 | 2345 → 1116 | 1249 → 787 | 1418 → 872 | 28.56 → 11.87 |

Every individual pre-pulse RMS was below 0.0012. On tracked records the absolute errors improved on 9/18 during passage, 11/18 at clearance, 14/18 at +80 and 16/18 in late mean. The full-pulse fixed-site late mean RMS worsened from 1350 to 1579 while the tracked counterpart improved from 1350 to 321.

The accumulating correction changes sign in some histories. For full-pulse fixed M the corrected minus raw reading was nearly zero at entry, grew by +1371 at clearance and then changed by −1956 through frame 1072. Tracked M on the same pulse changed by +1609 and +325 respectively. For R875 first-sign tracked M it changed by −4231 during passage and +5904 after clearance through frame 712. Clearance bias improved from +5146 to +915 while late mean bias worsened from +691 to +824. Its late slope improved from −51.90 to −13.46 ppm. These changes explain the importance of preserving launch age and reporting both the readout location and the final window.

## Zero-area return is the demanding case

For R875 the odd part is half the first minus reversed reading, and the even part is their mean. The free point odd gain vanishes and the even gain is +1072.31. Tracked W and M give the following late means.

| Clock | Odd gain raw → corrected | Even gain raw → corrected | Corrected even excess |
|---|---:|---:|---:|
| W | 1268.29 → 124.83 | 1146.04 → 1118.19 | 4.3% |
| M | 242.83 → 549.51 | 1520.85 → 1346.53 | 25.6% |

Even averaging suppresses a large sign-dependent component. A one-shot return retains this contamination. The corrected species difference of 228.34 microtime is substantial relative to the predicted even gain. These two pulses test age following passage and do not establish a spatial reunion.

## Reproduction and prospective test

Run `sh round950/age/replay.sh` from the repository root. results.csv (`results.csv`) contains individual residuals, signs and additive increments. Site 1 is tracked, site 0 fixed. The column prefix `fixed` denotes correction at either site. The fields atStart, during and after sum to the correction at the last scored frame. audit.txt (`audit.txt`) checks the point law and summarizes maxima and per-family scores.

The [R947 secondary evaluation](prospective.md) was frozen in prospective.sha256 (`prospective.sha256`) before examining production data. Run `sh round950/age/future.sh` when the R947 archives are available. It tests each species within 15% of the point gain, range below 10%, and reports the high/low gain ratio and late slope separately. Synthetic checks (`synthetic.txt`) warped isolated histories by the R947 point-age path. All site and amplitude combinations passed for both readings. This verifies inversion and accumulation under ideal playback. It leaves the dynamical response and trajectory closure for the production experiment.
