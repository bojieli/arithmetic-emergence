# The box changes how much survives and where the losses go

## Fixed controls

The original unforced, undamped periodic wave in [round 103](../../round103/periodic/report.md) developed a sizeable second counter harmonic late in the run. We retained the same amplitude 70, width 9.5, axial phase gradient .16 per site, spacing .2 and 14,464-tick duration. The [protocol](protocol.md) compares the original 500×500×1000 spatial grid with three others. The first extends only the propagation axis to 1600. The second extends only the transverse counts to 640 each. The third raises both to 560×560×1320. Each spatial position carries five counter values.

Through T=180.8 normalized central signal and enclosed action differ from baseline by less than .000083 for every comparison. The later differences are much larger.

![Changing the axial and transverse sizes of the same periodic simulation](volume.svg)

## Which conclusions survive the change of volume?

Every run passes the predefined test of delayed conversion. Whole-volume contrast in the second harmonic rises above 5% of launch contrast at T=2416.0 on the original grid, 2227.2 with only the propagation axis extended, 2380.8 with only the transverse axes extended and 2220.8 with both enlarged. At the end this second harmonic contributes 13.94% to 17.10% of initial contrast across the four boxes. Between 80.1% and 88.7% of that contribution lies inside the moving aperture of radius and axial half-length 19.

The common counter component carries 45.1% to 47.6% of initial axial momentum in the one-site diagnostic. Only 0.60% to 2.27% of its signed contribution lies inside the aperture at the end. Changing these volumes does not remove the contrast between the spatial extent of the common component's momentum and that of second-harmonic contrast. The two quantities have different definitions and cannot be added.

## Which conclusions remain sensitive?

The final enclosed first-harmonic action is 39.72% of launch on the original grid. Extending the propagation axis alone lowers this to 19.30%, extending the transverse directions alone gives 35.80%, and extending both gives 26.30%. The first and third changes exceed the .05 sensitivity threshold. In contrast the largest difference in final-quarter speed is .00488, below .01.

The nonlinear contribution to the late core-action decrease is 85.94% on the original grid, 52.02% on the longer grid, 84.65% on the wider grid and 66.41% on the jointly enlarged grid. All exceed half, but only narrowly in the longest box. The signed net outward transport rises from .04592 of launch on the baseline grid to .22098 in the longest one. Quoting a single fraction for the mechanism would overstate its robustness.

An additional retrospective check asks when the core-action disagreement first exceeds .01 for 32 consecutive observations. This occurs at T=1636.8 with only the propagation axis extended, 2424.0 with only transverse extension and 1620.8 with all axes enlarged. In all three comparisons the largest absolute core-action discrepancy through T=1446.4 is at most .00304. Those earlier measurements alone would have understated the later finite-size effect.

The direction of sensitivity is clear for these choices of size and duration. The waves evolve in periodic volumes, and changing the lengths also changes the allowed axial and transverse frequencies. The experiment does not uniquely identify returning waves as the cause, and it gives no converged infinite-volume lifetime. Run sh replay.sh using Python 3 and shasum. It recomputes the classifications, divergence times and figure from archived GPU detector outputs and the round 103 reference.
