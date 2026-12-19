# What a stationary observer can read near an encounter

**A bounded axial interval contains enough information to read the modular product at the scheduled time.** The strongest clock peak is already seven units away and yields no answer. A stationary observer needs to be in a suitable region, resolve the internal degrees of freedom, and know how and when to sample them. This is a statement about available information. We have yet to construct an observer in the equations that performs the measurement.

## What information enters the calculation?

The R136 encounter sends two compact waves from distances D on opposite sides of a central clock. They carry inputs a and b through their transverse support on a five-by-five tile and each has a first harmonic in the five-state counter z. The B wave also has an axial carrier of period five. Twist q moves the counter by qx per transverse row step at column x. Comparing the two waves near the interaction gives a candidate phase $2\pi qab/5$ up to launch phases, sign and propagation errors. Our target is $qab\bmod 5$.

At detector site c, let $j=W-c$, $\delta=2\pi/5$, $\Delta X=1/(5d)$ and $h_R(j)=\cos^{16}(\pi j\Delta X/(2R))$ inside $|j\Delta X|<R$ and zero elsewhere. Let brackets average over all 125 transverse and counter entries at that axial position. In a single simultaneous sample compute

$$
F_j=2\langle u_{c+j}e^{-i\delta z}\rangle,\qquad
(A,B)=\frac{\Delta X}{40}\sum_j h_R(j)F_j(1,e^{-i\delta j}),
\qquad
Z=\frac{2\Delta X}{40}\sum_j h_R(j)\langle u_{c+j}\rangle e^{-i\delta j}.
$$

Require $|A|,|B|>10^{-6}$ and $|Z|>10^{-12}$, also reporting the stricter $10^{-10}$ gate. Return $3\,\mathrm{round}[\arg((ZA\bar B)^2)/\delta]\bmod5$. Any common phase change of both counter projections cancels. Changing the phase origin of the W carrier multiplies B and Z equally and cancels too. Moving the sensor changes the sampled field and can change the answer. The factor three inverts two modulo five after squaring to discard sign. No global sum, supplied W phase, clock pilot or stored initial frame enters this formula.

At d=8, radius four spans 319 nonzero-weight positions out of 1,600 for length 40 or 3,200 for length 80. This is finite along W and still extensive over the internal tile. The sample count grows with refinement. We have not included the physical time to gather and combine samples.

## Fixed location versus moving clock

For D=5 and γ=.001 use all R136/reference trials with the moving clock. At t=6.4 the radius-four stationary observer at the original clock center read all 25 products at each amplitude .25 and 1.5 and another 25 with phases .37, −.82 and a common physical shift of 137 sites. Both thresholds worked and the 33 omissions stayed silent. At ±1 unit the lower gate still recovered the three full sets. This does not imply success at every intermediate position. The smallest neutral amplitude at the center was $2.526\times10^{-10}$. Every active pair was silent at 0 and 2.4 and readable at 4.8 at the lower gate.

Removing the taper with the same radius yielded 21 wrong among 25 and six false positives among 11 omissions in the original .25 arm. The Fourier sum then receives leakage from other modes at the aperture boundary. Dropping both charged references gave 25 wrong in the shifted arbitrary-phase arm. Holding the sensor fixed in the laboratory while shifting this encounter left 15 correct and ten silent at the lower threshold.

The global intensity maximum was at +7 units in all 108 main frames. Centering the radius-four observer there gave no answers. At .25 the largest A coefficient at that location was $1.11\times10^{-14}$ or less, with virtually no neutral product. A second detector that looked for maximum intensity only within ±2 units and read a radius-two window there recovered all 75 active inputs at the lower gate. Its selected local maximum never coincided with the global crest. This test does not locate a distant encounter autonomously.

## Arbitrary receiver locations and held-out launches

For every possible lattice center in each scheduled frame, we scored the same local rule separately. Counts are deterministic site and trajectory pairs. Overlapping windows are highly correlated.

* A single radius four gave 37,437 correct and 231 wrong among 204,000 active positions. All 98,400 control positions were silent. Asking three radius-two observers one unit apart to agree at the strict gate eliminated recorded errors but gave only 8,984 answers and missed 52 of the 108 active central locations.
* In a subsequent test we required the ordinary decisions at radii 1, 2 and 4 about the same point to agree, abstaining if any was absent. All three use data within four units. This returned 27,191 correct, zero wrong, and all 108 central locations. All control positions stayed silent. The three measurements share data and their errors can be correlated.
* On separate launches with a=3, phases −.49 and .67, shift −63 and D=5,11,13, a single radius four yielded 7,102 correct and 47 wrong among 48,000 active positions. The nested rule gave **5,452 correct and zero wrong** with all 15 central locations recovered. It abstained at 88.6% of active positions. All 38,400 control positions were silent. Requiring the largest radius also pass the strict gate lowered coverage to 5,034 with zero wrong.

These results support the use of agreement as an abstention rule on these noiseless trials. They give no independent statistical bound on future errors. Absolute position, launch phases, a and b are absent from the nested detector. The center supplied for scoring measures coverage and does not enter the all-site detector.

## Comparison to the distance study

R136/distance used γ=.25 and an absolute intensity harmonic, with a time scan. We reran D=5,9,15 at that coupling and length 80 for a=2, all five b, three omissions and one zero-coupling case per distance. We used two scheduled times, approximately 1.28D and exactly 2D. The largest difference between our global complex intensity coefficient and 32 available D=9,15 comparisons was $9.77\times10^{-21}$.

The radius-four central neutral detector read all five rows at both times and all three distances at either gate. At D=15 and t=19.2 the weakest neutral amplitude was $2.54\times10^{-9}$. The separately measured intensity contrast depends strongly on normalization. With $m$ the squared projected clock magnitude, define $J=(2\Delta X/40)\sum h_R m e^{-i\delta j}$, $M=\Delta X\sum h_R m$. The absolute gate $|J|>10^{-12}$ yielded zero answers at D=9,15 at the first time, one at D=9 and zero at D=15 at the second time. At D=15 and t=19.2 even the largest $|J|$ was only $2.72\times10^{-13}$. A fractional gate $20|J|/M>10^{-12}$ with $M\ge10^{-6}$ recovered every row at both times in all three cases. Dividing by local intensity changes the effective sensitivity. The absolute signal loss in R136/distance remains. At d=4 the intensity gates can fire even with zero coupling. The measured maximum physical deviation across the initial batches was .231 or less.

## Reproduction

Read protocol.md for the primary choices, allsites.md for the location scan and nested.md for the subsequent held-out test. Run `sh replay.sh` to rescore the profiles or `sh replay.sh --fresh` to regenerate the new trajectories. Older data and source dependencies are hash-checked and left unchanged. Negative radii in score.log denote rectangular windows, including a full-box comparison. Entries there are counts of correct, wrong and false, with abstentions implicit. In nested.log reach is the symmetric interval about the encounter center on which all active trials succeed, with a negative value when any central case failed. The optimized sums matched 5,580 direct Python decisions. Files are hashed for the original numerical environment.

