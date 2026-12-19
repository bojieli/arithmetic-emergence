# Distance from the waveform after the first arrival

**Question.** Can a receiver infer word distance from later echoes when the leading pulse is buried in noise? In this synthetic model it can, provided a sufficiently accurate propagation model is supplied. At 4,096 pooled pulses, a matched waveform fit gets **7,077 of 7,078** distances correct. A detector that records the first positive crossing gets 463. A 6.25% reduction in one coupling leaves all ideal causal distances unchanged but causes **940 errors even without noise** if the templates are left unchanged.

## Forward model and inference contract

H is the two-generator free class-two group, with Z = XYX⁻¹Y⁻¹ central. The unknown endpoint lies within the closed unit-word ball of radius 12, excluding the source. Only a 17-sample trace is given to the estimator. No endpoint coordinates or radius are supplied. Source position, unit amplitude, common clock, impulse time, uniform prior over candidate shapes for nearest-template fitting and the allowed graph family are explicit assumptions. The score concerns distance, not localization of a particular endpoint.

Use u(−1)=0, u(0)=δₑ, and R_s u(g)=u(gs). Propagate on the unbounded group according to

    u(t+1)=2u(t)−u(t−1)+Σ_{s=X,Y} a_s (R_s+R_{s⁻¹}−2I)u(t).

Baseline coefficients are 16/64 on both axes. The alternative keeps X fixed and takes a_Y=15/64. Each leading pulse remains strictly positive at the distance tick, by summing the products of positive coefficients along shortest paths. Changing a coupling affects amplitude and the tail but does not open or close an edge.

Distances come from independent breadth-first search in matrix coordinates with right Y step (x,y,z)→(x,y+1,z+x). The signal solver instead updates normal coordinates w=z−xy with right X step w→w−y. It propagates integer 64ᵗu(t) through tick 16. Waveforms are converted to binary64 for inference. The code checks that the first exact nonzero sample on both forward models agrees with the distance of every site in the ball.

At each site and tick the pooled noise is Gaussian with standard deviation s=2⁻¹²/√N, independent across sites and ticks. One realization of the pooled vector is drawn per site using seed 93119. Methods and scenarios reuse standardized noise for paired comparisons, so their outcomes are dependent. No individual billion-pulse or laboratory experiment is implied. All scored endpoints lie at radii 9 to 12. The first-crossing estimator selects the earliest tick with observed amplitude ≥5.5s, counting misses as wrong. The waveform estimator minimizes Euclidean residual over all distinct allowed traces, returning the radius of the closest trace, with smallest radius breaking exact ties. Under the stipulated noise this maximizes likelihood over individual candidate shapes. It does not marginalize a prior over sites. A lower bound using the final coordinate prunes searches, with spot checks against exhaustive fitting.

**What was held out?** The matched bank has 697 exact predicted shapes across 8,870 non-source sites. The noisy observations are held out. Their ideal shapes are explicitly present in this bank, so a matched result alone tests recovery under a known simulator. For a stricter control we omit 180 of the 538 distinct baseline outer shapes, chosen by shuffling with seed 730 and taking every third. Every copy of each omitted shape is removed. We evaluate only its 2,374 corresponding endpoints using the 517 remaining shapes. This still uses graph and simulator knowledge for the other endpoints. In a separate calibration control, measure the X and Y neighbors at tick one using a single independent noisy pulse (seed 7121). Rounding the observed 0.250133 and 0.234345 to a stipulated 1/64 coefficient grid identifies the alternative. Then regenerate a 1,287-shape bank before outer-site inference. The same grid and two coefficient degrees of freedom would need justification on hardware.

## Quantitative results

All fractions below use the full row population before any residual rejection. "Flag" means the minimum residual norm exceeds 8s. A flag calls the model or acquisition into question. It is not an adjustment to the raw accuracy.

| True signals and bank | N | First correct | Fit correct | Mean absolute fit error, ticks | Flag |
|---|---:|---:|---:|---:|---:|
| Baseline, matched | 1 | 0.00% | 73.11% | 0.2922 | 0.00% |
| Baseline, matched | 4,096 | 6.54% | 99.986% | 0.00014 | 0.00% |
| Baseline, matched | 262,144 | 39.40% | 100% | 0 | 0.00% |
| Alternative, stale | 1 | 0.00% | 67.59% | 0.3488 | 3.83% |
| Alternative, stale | 4,096 | 4.07% | 86.72% | 0.1334 | 59.71% |
| Alternative, stale | 262,144 | 31.90% | 86.65% | 0.1341 | 92.91% |
| Alternative, recalibrated | 1 | 0.00% | 69.57% | 0.3466 | 0.00% |
| Alternative, recalibrated | 4,096 | 4.07% | 99.929% | 0.00071 | 0.00% |
| Alternative, recalibrated | 262,144 | 31.90% | 100% | 0 | 0.00% |
| Baseline, omitted shapes | 1 | 0.00% | 68.45% | 0.3243 | 4.84% |
| Baseline, omitted shapes | 4,096 | 5.81% | 91.28% | 0.0880 | 55.69% |
| Baseline, omitted shapes | 262,144 | 37.78% | 91.32% | 0.0876 | 77.38% |

**Statistical checks.** When the true template is present, the squared minimum residual divided by s² cannot exceed the contribution from the true template, distributed as χ² with 17 degrees of freedom. The Chernoff bound at 64 is exp[−(64−17−17 log(64/17))/2] < 4.88×10⁻⁶ per site. A small residual does not certify the radius, as the single-pulse matched result shows. For paired correctness differences in [−1,1], Hoeffding and a union bound over all 12 comparisons give simultaneous 95% margins ±√(2 log(480)/k), with k the number of independent sites. These are 4.18 percentage points for all outer sites and 7.22 for omitted sites, conditional on the fixed banks and calibration. They concern mean accuracy differences over noise for these specific sites. Dependence across sites would invalidate that bound. The matched 4,096-pulse improvement of 93.44 points far exceeds this margin. No generalization to unmeasured dynamics follows.

## Failure witnesses and scope

Without noise the stale dictionary mislabels matrix position (−7,−2,−7) as radius 12 instead of 11. The residual is 2.27×10⁻⁵. Overall it fails on 940 of 7,078 exact traces, despite perfect agreement of the two models' mathematical wavefronts. The omitted dictionary fails without noise at 206 of 2,374 points including (−10,0,0), fitted at radius 11. Both complete, correctly parameterized dictionaries have zero noiseless errors. This is expected because two noiseless signals of different candidate distances must differ at least at the earlier leading tick.

A late echo can constrain an earlier, unseen arrival only through model-dependent extrapolation. Increasing the repeat count exposes a poor fit but cannot by itself decide whether the discrepancy is caused by the coupling, a missing dictionary entry, a shortcut or the detector. A useful physical test would freeze the response model after local calibration, blind the receiver to remote endpoints, and require both residual compatibility and correct labels on distant probes. Any timing offsets, unknown gains or temporally correlated noise would require separate controls.

Run `python3 run.py` in this directory with Python 3.9+ and the standard library. The generated `results.json` contains confusion matrices, joint correctness counts (fit then hit), residual rejections, the wrong-and-accepted fraction over all sites, exact-signal counterexamples and calibration values.
