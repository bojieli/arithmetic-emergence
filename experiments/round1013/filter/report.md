# R1013 · Fixed causal filters and absolute clock age

**No tested filter halved both paired and individual age errors on both restored holdouts.** The equal two-edge average reduced late odd RMS from 297 to 45 microtime on R1008 and from 936 to 159 on R999. The corresponding individual signed RMS remained 530 and 878. Exact frequency rejection also distorted the age of an ideal point clock during the pulse.

## What the detector sees

Use one regularly sampled central k2 vector history, projected on its launch axis and unwrapped by successive phase differences. A precomputed cubic inverse maps this phase to age on matching isolated data of that clock, preparation and step. This raw phase clock uses no feature correction or common W coordinate. It assumes known regular cadence, species and prior calibration. It sees no drive, pulse endpoint, external age or companion sign. Matching stripped isolation is required for stripped runs. The [filter design](design.py) itself uses only the restored R1002 first variations, before scoring the full histories.

For an output at sample n the estimate is Σ hⱼ A(n−j), j=0…300. It reports age for n−150. Unit DC and symmetry give Σ hⱼ=1 and Σ jhⱼ=150, so an affine age is delayed exactly. Taking differences gives the same FIR applied to increments. The detector needs 301 readings to initialize. Prefix consistency and exact raw indexing are asserted in [score.py](score.py). All observed outputs were monotone. The primary signed notch is not guaranteed monotone for arbitrary inputs.

From 1557 compact translates of the restored raw derivative, take the strongest nonconstant frequency ω of the demeaned response with eightfold FFT padding. For delay D=150 let c=cos(ωD). The predicted period, edge weights 1/[2(1−c)] and central weight −c/(1−c) are as follows.

|Clock|Period|Each edge|Center|Independent noise gain|
|---|---:|---:|---:|---:|
|W|1779|3.649|−6.298|8.14|
|M|692|.631|−.262|.93|
|P|733|.695|−.390|1.06|

This extrapolates a frequency from delay to real time. W has less than one training cycle. Controls are a nonnegative two-edge mean, a uniform box, an average of signed notches with half widths 130–150, and a signed symmetric ridge fit to the translated kernel with L1 budget 3. Method details (`design.txt`). All have delay 150 and the same historical access. The loaded first-order R1002 recovery traces, evaluated at 150–215 after clearance across three launches, give raw→notch RMS 1827→333 for M and 3164→214 for P. This is a related tangent check.

## Nonlinear transfer

The [protocol](protocol.md) fixes emitted 2096–2176, delayed ages 1946–2026, with all FIR taps after drive support. Values are microtime, RMS of window means across W/P for R1008 and W/M/P for R999 at h=1 dt=.0625. Odd is half the difference of the two polarities. Signed pools the two individually. Historical results were known. The first draft scorer used incorrect delayed indices and averaged multiple readouts. I discarded those outputs, implemented the specified raw phase detector, asserted the untreated output matches the delayed input and verified prefix invariance. The filter weights were unchanged. Hashes (`freeze.sha256`) are final integrity checks.

|Family|Raw odd|Notch odd|Edge odd|Box odd|Raw signed|Notch signed|Edge signed|Box signed|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|R1008 restored|297|392|45|89|590|665|530|524|
|R1008 stripped|384|385|87|132|654|677|554|552|
|R999 restored|936|681|159|322|1273|1104|878|918|
|R999 stripped|322|1178|627|696|951|1485|1096|1132|

The notch improves R1008 restored P odd from +410 to −72 while W degrades from +88 to −550. The bounded signed ridge gives restored R1008 and R999 signed RMS 538 and 910. At dt=.04 restored R1008 raw/notch/edge odd values are 302/393/49 and signed 593/665/530. Per case (`scores.csv`), pooled (`scores.txt`).

## Cost and limits

During the pulse the evaluator uses the delayed point prediction A(t)=t±.0031655 H(t), where H integrates the nominal incident center waveform. Apply the filters to this ideal age alone to isolate distortion even for a perfect clock. The target remains the *unfiltered* ideal age at exactly the delayed sample. Frame RMS in microtime at 155–1795 follows.

|Family|Raw|Notch|Edge|Box|
|---|---:|---:|---:|---:|
|R1008 ideal|0|217616|41423|29614|
|R999 ideal|0|831620|191139|90045|
|R1008 restored observed|479|217718|41472|29607|
|R999 restored observed|2017|832731|191873|89761|

Even at delayed 1800–1900, some taps reach back into the pulse. Restored R1008 signed frame RMS then rises from 630 to 96993 with the notch. Recovering an unbiased endpoint by waiting for clearance requires knowing when the pulse ends or a separate means to detect it.

Two bounds clarify the scope.

* For any **fixed nonnegative** taps on lags 0…300 with unit DC and first moment 150, the window mean even offset is a convex combination of lagged even offsets. The two equality constraints give extremal mixtures on at most two lags. [Enumeration](floor.py) allows different weights per species but the same weights for both signs. Lower bounds on individual signed RMS from the even part alone are 510 and 530 microtime for restored and stripped R1008, 854 and 887 for restored and stripped R999. They exceed half of the respective untreated errors. This bound does not cover signed or adaptive filters.
* At the fitted frequency all centered lag cosines lie in [c,1] with c>0. Nonnegative weights cannot attenuate below c. With negative mass N, the real gain is at least c(1+N)−N. An exact zero needs L1 ≥ (1+c)/(1−c), attained by the primary notch. A true sinusoidal perturbation of age at this frequency would be eliminated along with ringing. For arbitrary input histories, exact delayed point-age preservation requires the identity delay by testing individual impulses. This argument does not bound recovery on a more restricted physical family. Checks (`checks.txt`).

Run `bash round1013/filter/replay.sh` to recompute the scores. The archive is under 1 MB. The filter test leaves nonlinear history inference and extra state measurements open.
