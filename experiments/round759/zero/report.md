# The charged profiles generate a delayed scalar field

All six layered cases completed. The initial deviations and velocities have zero internal mean to roundoff. We subtracted the mean separately for each radius and each Cauchy array in the R494 weak profile, removed the material corrector, and tapered everything to zero by physical radius 96. No scalar envelope, companion tail, translational velocity, external force or rate adjustment was added. The packets use a prepared internal rotation. The spatial medium and clock coordinate are supplied.

| Separation | First 10% at h=.04 | Late signal / (cQ/D) | Mean clock shift | Closure at 440 |
|---|---|---|---|---|
|200|257|.9790|−.003174|.96091|
|240|313|.9825|−.002637|.47823|

The delay is 56 at both resolutions. The h=.04 1%, 50% and 90% thresholds also give 56 in each direction. The projected norm stays above .9619 of initial on both grids. At h=.04 removing the cell correction changes closure by less than .000021. The shift is measured against a single-body history in the same medium. All comparisons (`results.log`).

The initial scalar acceleration has an explicit source. In the original potential, summing the two endpoint force gradients on an internal edge gives (Xᵢ−Xⱼ)²(Xᵢ+Xⱼ)/16. With positive fields, a nonuniform internal profile drives the mean down. A layered spatial operator can also mix modes. The [linear control](../../round760/linear/protocol.md) and [detector in vacuum](../../round762/emission/protocol.md) separate these possibilities. The protocol tests finite-time self-sourcing, with a short window after the signal. A front impulse contributes to the closure. The data do not yet isolate the subsequent static force, and they do not derive gravity or time from the arithmetic graph alone.
