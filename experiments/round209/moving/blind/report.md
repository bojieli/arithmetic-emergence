# Transverse-origin tests on previously prepared moving packets

This archived pilot stopped when the study switched to ordinary collision preparation. The completed d4 L60 records are a stationary reference, imposed boosts .20 and .35, and a translation .20, all at γ=.032. No other planned moving labels were acquired. These imposed boosts assume the transformation under study. The primary ordinary-interaction experiment is now R346/collision.

The receiver compares five candidate second-harmonic templates on a single initial aperture and estimates the motion from the complex derivative relation. It knows the axis and approximate aperture location. See protocol.md and withheld.md for the choices and timing thresholds. The nine sensor positions are repeated observations of the same field. They are not independent trials.

* The template index matches Y modulo five in all 27 moving comparisons. An unknown constant phase changes none of the decisions. The maximum numerical deviation of the tested phase-invariant scalar outputs is 6×10⁻¹⁴.
* With the center stationary calibration, the .20 boosted preparation passes at 8/9 positions. Its far receiver gives a 1.06557 delay ratio and 19/99 accepted durations. The center gives 1.01565 and 98/99. At .35, the center gives 1.01619 and 99/99. All nine positions pass at the endpoint. The translation passes nowhere.
* A colocated reference admits all 18 boost endpoints. A frozen free d4 L60 reference gives 17/18, the finer d8 L120 and coarser d2 L90 references give none. The laboratory frame, matching discretization and stationary library remain substantive assumptions.
* A single-site observation, reverse gauge route and the raw projection each also pass 17/18. The fixed XY route passes 8/18. A five-template search is unnecessary merely to obtain a timing pass here. It does expose the transverse residue.

The central global records reproduce the original evolution exactly. The largest aperture discrepancy is below 1.67×10⁻¹⁶. A separate d2 L40 smoke test was used only for validating the acquisition. Run `sh replay.sh` inside portable for offline timing and the synthetic gauge control. The archive retains all 27 moving pose comparisons plus the matched reference data.
