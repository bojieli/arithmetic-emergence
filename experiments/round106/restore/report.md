# Separating the product and local gradient in one noisy recording

**Under independent random phase errors of ±.01 radians on both plates, the revised receiver recovered the product and gradient on all 1,000 active recordings.** The original detector recovered both on 16. All 440 missing-input recordings stayed silent. This follow-up used more sensors and a calibrated model. The first design fell short of its forecast. Accuracy also declined with stronger jitter, a smaller aperture and model mismatch.

The detector receives no operand values, launch masks, timing metadata or extra field trajectories. It infers two arrivals from the same central plane, predicts how each plate alone would affect one channel, and subtracts those predictions from the **current** measurements. It uses the original product-axis test. The gradient target enters only during scoring. 

## Experiment and first attempt

Use the [R104](../../round104/coherence/report.md) separated plates, force, shell, timing, gradient stencil and reading precision. Each condition has 25 input pairs and eleven missing-input combinations at each of eight unknown starts. One mask is shared across the labels of a given start. The source-detector distances are 16, 18, 20, 22 and 24 in physical units. One gradient sample averaged over eight frames is tested at the announcement time. Joint success requires a correct product and a gradient within 2% of the prescribed value $0.4/(4π×1.01r^2)$.

The [initial design](protocol.md) detects B when the counter range first exceeds .0005 at a comb site. It detects A when a local counter mean differs by more than .01 from its value eight ticks earlier. From B's first arrival it takes the complex first counter harmonic. From A's it takes the counter mean minus that earlier sample. Each is approximately the launched field times $h^2$ after a single vertical hop. The neutral difference suppresses the background checker and retains its slowly changing part as a source of error.

A uniform linearized filter propagates these observed disturbances to the two scalar channels. The estimates use the checker magnitude measured in the first eight frames, extended periodically. The corrected charged signal is the actual projection minus predicted B. The corrected gradient is the measured left-minus-right difference minus predicted A. Keep the $10^{-8}$ amplitude threshold, $π/20$ angular tolerance and two consecutive qualifying frames. Require detection of both arrivals before the primary announcement.

At N=400 and radius 20, ±.01 errors restored all 200 gradients at the matched clean times, yet only 143 of 200 joint decisions passed, below the forecast 180. The unperturbed case also dropped to 140. At 40 fixed-range bits instead of 32, both conditions passed all 200. At 32 bits the same ±.01 test gave 153 and 169 joint successes at the two other primary locations. Without requiring both arrivals, the first 32-bit design raised 31 false alarms at N=400 with ±.01 errors. The first-frame subtraction also failed when only part of a plate arrived late. See results.json (`results.json`).

## Physical filter

The visible linearized operator is the sum of a transverse operator $5H$, a vertical operator $2.5J$ and a diagonal term $-7.5I$. H and J are the corresponding weighted hopping matrices normalized by the sum of their weights. In the first counter harmonic a unit Y hop of sign r includes $e^{2πirx/5}$. The neutral channel has no phase. With $h=.19671567867310397$ and the checker derivative from the measured eight-frame reference, put $d_j=2+h^2(f'_j-7.5)$. The impulse response polynomials are

$$P_{-1}=0,\quad P_0=1,\quad P_{j+1}(s)=(d_j+7.5 h^2 s)P_j(s)-P_{j-1}(s).$$

The transverse and vertical matrices commute. Substitute $s=(2H+J)/3$, binomially expand, and apply the requested detector weights. The vertical response is known from displacement five and the unit or smoothed W measurement. Its constant-power term vanishes. Thus 26 vertical propagation ticks need transverse moments only through degree 25. [detector.py](detector.py) applies this linear combination to the projections of $H^k$ acting on measured arrivals, dividing by $h^2$ for the first-hop gain. No counterfactual nonlinear simulation enters the receiver.

### Using more than one arrival frame

The [second protocol](refine.md) followed the first failure. A one-tick partial delay splits B into early and late supports. Select early sites by measured first harmonic magnitude at least .0005. Write X and Y for the early and late first-hop amplitudes, with disjoint supports. For the third charged frame the model predicts

$$
\begin{aligned}
Z_3={}&[d_2d_1+d_2d_0+d_1d_0-2+3.375h^4\\
&+10h^2(d_0+d_1+d_2)H+75h^4 H^2]X\\
&+[d_2+d_1+10h^2 H]Y.
\end{aligned}
$$

The 3.375 comes from three vertical hops with net displacement five. Two vertical hops cannot have that displacement. Solve this system on the measured support by 18 fixed Jacobi iterations. For the independent CPU case the row-sum contraction bound after diagonal rescaling is .310. The use of a stronger third sample reduces the sensitivity of the inferred input to rounding. Apply the projected filters separately to both components.

For A the second arrival minus its eight-frame history, less the predicted second A response, is a candidate late impulse. Retain its inversion-odd part where opposite points differ by more than .0005. The gradient stencil annihilates the even part in the homogeneous approximation. Begin the two-frame decision no earlier than the third B and second A arrivals. The charged model also has a control that does not require an A trigger. A globally delayed B can cause the third frame to contain a mixed contribution. The separated linear model is approximate and the data retain such cases.

The [GPU implementation](refined.cu) computes both filters from measured central-plane samples. An initial attempt to broaden the domain left stale edges and triggered the force guard on the first blank. [domain.md](domain.md) records the correction. The final calculation evolved the exact union of the original and enlarged sensor predecessor cones. All 26 repeated configurations agreed bit for bit in their 204 recorded raw statistics per trajectory.

## Revised results

The second experiment used 32 fixed-range bits. It repeated N=400 at center 100, N=500 at 80 and N=600 at 120. Two new holdouts used N=400 at 110 and N=500 at 90, with new deterministic masks. These are five paired tests, not five independent universes. Random uncertainties are drawn separately per visible site and plate. The mixed tests add independently selected one-tick delays on each plate with probability .01. The continuous phase distribution is uniform with RMS .01 radians.

Condition | Raw joint | Corrected arithmetic | Corrected joint | Joint, 101×141 | Joint, 51×91
---|---:|---:|---:|---:|---:
Both ±.01 rad | 16 | 1000 | 1000 | 1000 | 581
Both continuous | 13 | 1000 | 1000 | 1000 | 578
Both ±.1 rad | 4 | 908 | 908 | 908 | 515
B delay 1% | 73 | 996 | 996 | 997 | 578
B delay 40% | 80 | 749 | 749 | 749 | 462
A delay 1% | 116 | 978 | 974 | 974 | 530
Both ±.01 and delays | 18 | 950 | 935 | 936 | 535
Continuous and delays | 16 | 956 | 940 | 938 | 530

Each row covers 1,000 active trials. All these settings had zero alarms in 440 missing trials each, including the control that does not require A. For the main ±.01 case every one of the five settings passed all 200. In the two new holdouts the 1% B timing case passed 199 and 198. At N=400 center 100, imposing simultaneous ±.01 errors and 10% delays reduced joint success to 81/200. Full scores and decisions are in refined.json (`refined.json`).

The large aperture has 221×251 visible sites and five channels per site. At the medium aperture this falls to 14,241 visible sites, still well beyond the original 100 comb positions plus the local gradient stencil. Temporal storage, synchronization, the communication network and filter computation all have costs. Frame times here exclude those costs. Restricting the original first-frame filter to the original comb and gradient sites yielded just 9/200 joint decisions on the N=400 ±.01 test. No claim of sufficiency of the inherited detector or of minimum aperture follows.

## Cross-checks and limits

* [validate.py](validate.py) compares with [direct.cpp](direct.cpp), a counter-resolved CPU propagation of the homogeneous linear model on a separate torus. It includes 187 early and 63 late charged sites. The largest inversion error was $1.64×10^{-14}$, and both scalar response errors were below $4×10^{-15}$. This checks the linear arithmetic and its signs. The nonlinear tests establish its range of usefulness.
* In an additional audit (`audit.json`), retaining the active gate times but replacing the charged observations with the corresponding B-only control produced zero decisions across 2,000 comparisons in the ±.01 and 1% B delay groups. Those controls are separate validation records. The receiver uses one record. In the ±.01 test the announcements ranged from 2 to 23 sample ticks after A first reached the detector.
* Changing the timestep only in the projected impulse filter, leaving arrival inversion unchanged, reduced joint performance at N=400 center 100 from 200 to 198 for a relative increase of .0001 and to 89 for .001. Without the A gate, false alarms rose to 3 and 35 respectively. Model calibration matters.
* The method separates two known disturbance families. It relies on the structure of the launch planes, counter-resolved measurements, bounded timing offsets and a calibrated wave law. It does not guarantee unique inference under arbitrary disturbances. It tests measurement of a local forced gradient during modular arithmetic, with no evidence of an emergent gravitational law.

## Replay

Run `python3 run.py`, `python3 refine.py`, `python3 audit.py`, `python3 validate.py`, then `shasum -a 256 -c checksums.txt`. The last Python script needs C++17. The first and second designs use `python3 gpu.py` and `python3 rgpu.py` for fresh cloudml GPU 3 runs. The archives contain native little-endian doubles, eight delays then A and B from −1 to 4. Each record has 34 groups of six observed numbers followed by three apertures of 26 projected moment triples, repeated for the late components in the revised case. The first and second records therefore have 438 and 672 doubles respectively. Hashes refer to the saved outputs.
