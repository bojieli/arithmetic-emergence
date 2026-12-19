# Two separated operands produce a neutral product phase at first contact

This test uses the original six-neighbor rule, with no background carrier or sustained drive. The previous field is zero. The present field contains two disjoint inputs, with the common phase convention of [the two-wave calculation](../../round88/minimal/report.md). The first occupies x=a, y=0. The second occupies all x at y=2s, where 1≤s≤5 and 2s=b modulo five. Each waveform extends around W. Thus a is a column and b is encoded in a row separation. Neither preparation needs the other number. The receiver reads the sum over transverse positions of the counter averages, keeping w. This is a global measurement with no communication time assigned to the detector.

## Prediction

The visible periods are 10, 25 and 5L. Up to tick s the nonlinear solutions from the two separate inputs add exactly. The first and only common transverse position at tick s is x=a, y=s. There the shortest paths have only forward Y steps for the first input and only backward Y steps for the second. Each step contributes .04. With t=2πw/(5L), δ=2π/5 and q the counter-shift multiplier, the two arguments at contact are

    P = 4t + δ(z−qas),   Q = 3t + 2δ(z+qas).

Their common amplitude is .25(.04)^s. The pure inputs produce no signal in the first two measured harmonics. For example translating by L/4 on the first wave is a counter relabeling. Translating by L/3 is a relabeling on the second. The rule commutes with either common relabeling. Because L is divisible by twelve, each separate solution's neutral average keeps its short period. Their first nonlinear interaction is the only contributor to these harmonics at tick s+1.

The harmonics from 2P−Q and P+2Q have leading phases −4qas and 3qas in fifths of a turn. Twice the first phase minus the second gives −11qas, congruent to 2qab. Multiplication by three inverts the factor two modulo five. Translation along W cancels in this phase combination. The launch phases, calibrated weights and orientation still matter.

## What passed and what failed

For each of L = 12, 24, 36, 60, all 25 products were first detected at s+1 at every origin. All 11 omissions stayed silent. Reversing the twist reversed the decoded product. Removing it left zero. The worst phase error was below .029 radians. The [primary](protocol.md) 1% amplitude tolerance failed. Relative discrepancies from the leading amplitude reached 4.30%. We used the leading term for this comparison, despite the wording “bare.py neutral-wave formula” in the protocol. The exact finite sum in [secondary analysis](second.md), retaining all sampled harmonics and both phases, agreed within 0.000148% in complex relative error. In the designated local test only x=3, y=2 detected the signal at tick 3, yielding 2 for inputs 3 and 4.

The initial frequency search over a 360-sample aperture succeeded in all four periods. On [new periods](hold.md) it succeeded for 72, 120 and 360 but mistook a single input for a product at 180. Delaying the second write by two ticks also caused failures. These failures are retained. The later [wavelength estimator](../../round90/identify/report.md) uses the first reading before mixing.

Run run.py, secondary.py, local.py and hold.py with Python 3 and C++17. The binaries are re-created by the first step. The counts in hold.json are silent controls, false controls, missed inputs, correct first decisions, correct values at the wrong time, and other incorrect decisions. Repeated origins are deterministic translations. Neither the detector nor the input planes were generated autonomously.
