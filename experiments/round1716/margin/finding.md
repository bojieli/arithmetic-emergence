# When a single sensor phase cannot keep time

A clock can stay readable and still lose information about elapsed time. On two coarse directions of the [paired pulse experiment](../../round1692/pair/protocol.md), reversing the pulse signs gave a longer time interval inside a shorter one when measured by the first sensor phase.

## A numerical counterexample

Take the normalized, unwrapped first sensor phase averaged over 49 samples, spanning 24 time units. Use the spacing 1695 between opposite pulses. Both intervals below begin long after the incident lapse returned to its undisturbed rate. The averaging windows also lie entirely in that region.

| Order of pulses | Start | End | Elapsed |
|---|---:|---:|---:|
| Negative then positive | 17396.5 | 18027.5 | 631 |
| Positive then negative | 17398.5 | 18030.5 | 632 |

In the second row the phase starts higher and ends lower. On direction 4401 the endpoint margins in normalized units were .001308 and .004318. On 4407 they were .004695 and .001319. See the [independent phase calculation](remote.py) and witness measurements (`snapshot.txt`).

Any shared nondecreasing function of this averaged phase must assign the second interval at most as much elapsed time as the first. For relative error at most ε this requires

$$632(1-ε) \le 631(1+ε), \qquad ε \ge 1/1263.$$

That is **at least 791.77 ppm** on one of the readings. At the 500 ppm target, the second interval must read at least 631.684 and the first at most 631.3155. No amount of tuning the shape of a shared monotone calibration can reconcile those two requirements.

## What this establishes

The example applies to the specified sensor, phase convention, averaging procedure, launch family, and numerical grids tested. The two records use the same spatial and temporal steps of .5 and .125. The [search over all eligible intervals](../../round1714/order/protocol.md) also found a contradiction without averaging. It did not establish one for a reading using both phases or for durations of at least 1200. The example leaves open additional observables, history-dependent estimators, other averaging schemes and the continuum limit.

The original endpoints (`../../round1715/witness/snapshot.txt`) from 4401 failed to reproduce the ordering on 4407. The common intervals above were chosen using both records and then frozen for later directions. This is a numerical construction on two records. Independent replication needs the subsequent results.

## Connection to the article

[Section 7](../../manuscripts/04-x-article.md) asks whether clocks can agree under any disturbance. Here a single clock preparation under two histories defeats a particular readout. The test is stronger than the failure of a fitted curve because it uses only endpoint ordering. It does not rule out a better clock. A useful next test is whether a second local observable distinguishes the two histories without access to pulse sign or elapsed simulation time.
