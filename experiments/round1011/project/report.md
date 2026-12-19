# R1011 · Remove only the incoming scalar change

[Protocol](protocol.md), prediction hashes (`pred.sha256`). The R1003 screened neutral launch reduced even age loss but added an odd age at rest of +1144.82 microtime. The label mean of its displacement corrector varies with position. The original R998 series corrector has zero label mean at every site. Here we restore that property without changing the screened nonuniform component.

## Intervention

Write P for the projection onto equal internal labels, D for the forward difference in lattice units and B for the actual positive bond stiffnesses. Let χ be the screened periodic solution of

    (D* B D+h² M) χ = −D* B 1.

Use χ′=(I−P)χ for both the incoming displacement and velocity. The launch is a common scalar profile plus the corrector times its centered difference. Thus the initial mean field and velocity match the original prescribed neutral profiles exactly in real arithmetic. The initial graph-transverse correction agrees exactly with the R1003 one. This leaves both imposed incident histories and all evolution parameters otherwise unchanged.

The projected corrector is no longer stationary for the uniformly imposed strain. Write J for the R1003 cell objective and A=.9495. Its exact penalty follows from stationarity of χ, M P=0 and the constant arithmetic mean per bond,

    J(χ′) − J(χ) = ⟨(DPχ)ᵀ B DPχ⟩ = A mean |D mean_label χ|².

Cell measurement (`project.txt`) confirms .5165258406−.5164580035=.0000678372. The RMS residual after projection is .01298, with .00810 in nonuniform labels. Hence χ′ is not even the constrained minimizer with zero pointwise label mean.

For the positive incident pulse the initial energy (`energy.txt`) per transverse area, in 10⁻⁶ units, changes from 1.643451 to 1.643571, while the integrated graph force changes from .01467423 to .01467419. The initial nonuniform acceleration RMS rises from 3.68 to 7.76 and the neutral acceleration RMS from .823 to 8.85 in the same scaling. This intervention therefore tests whether removing the incident scalar change can succeed despite exciting additional accelerations.

## Direct test

Use the same one-dimensional nonlinear solver as [R996](../../round996/neutral/report.md), with R998's .04 spacing, .02 timestep and pulse signs ±.008. The body is absent. All predictions on moving trajectories use the original homogeneous R947 point paths. The [GPU launch helper](init.py) applies the projection only on the neutral wave and uses the unmodified series corrector on the body. The initialization check (`audit.txt`) passes at 2.2×10⁻²¹ or better for the incoming wave. Screening is performed once on the original box and the same χ is shared across the two signs.

## Result

**All prospective thresholds passed.** In microtime the projected resting odd age differs from the series preparation by +.149. Its even age differs from the screened preparation by −.111. The prescribed moving trajectory totals give the same separation to within four microtime.

| Mean over 880–960 | Series R996 | Screened R1003 | Projected R1011 |
|---|---:|---:|---:|
| Odd scalar age at rest | +16.845 | +1144.824 | +16.993 |
| Even scalar age at rest | −5481.537 | −2537.504 | −2537.616 |
| Odd age on matched paths | +20.887 | +1148.698 | +20.977 |
| Even age on matched paths | +5028.948 | +7976.675 | +7972.793 |

Scores (`score.txt`), hashes (`forecast.sha256`). Positive and negative matched ages are +7993.770 and +7951.816 microtime. The nonuniform late 800–960 RMS displacements are .120 and .126 ppm, below the .5 ppm threshold. The first signed impulse magnitude is .00788317, within .03% of the screened reference. At 960 the odd residual impulse is −2.98×10⁻⁷. Re-solving the point ODE in the projected signals with three interpolation widths gives even +7988 to +8007 and odd +16.76 to +18.47. Details (`full.txt`).

In a secondary window check (`delta.txt`) over 760–840, 800–880, 840–920 and 880–960, the largest absolute odd age difference from R996 is .149 and the largest absolute even age difference from R1003 is .117 microtime. Agreement in integrated age need not imply identical pointwise rates. Across 0–960 the odd rate trace differs from R996 by .251 ppm RMS, while the even rate differs from R1003 by .00181 ppm RMS.

This confirms the interpretation of the [R1010 launch moments](../../round1010/moment/report.md): a varying neutral displacement corrector accounted for the additional directional age. Keeping the screened nonuniform correction while removing that neutral change retains the common age improvement. All estimates refer to independent free waves or prescribed trajectories, without clock backreaction. The projected result still differs substantially from the homogeneous moving-age target +10943. This experiment does not establish an invariant clock law.

Run `sh replay.sh` for the analysis or `FULL=1 sh replay.sh` to repeat both solver runs. Use the local R408 Python environment, the retained R996 solver and R1003 χ array. All work used local CPU.
