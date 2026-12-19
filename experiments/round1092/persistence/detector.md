# A clock must be sampled on the path used for timing

This [follow-up](causal.md) uses the same finite trajectories after seeing the primary outcomes. Estimate speed by fitting the last 21 peak positions. Build the query position u by adding each latest estimated speed over one time unit. Fix the constant offset by u(200)=x(200), with x the raw peak. Compute accumulated proper time by summing √(1−v²) using that speed. Compare the moving phase with the matched rest phase interpolated at this age. Measure the change in the difference over every trailing 100 units ending at 300…900 and normalize by rest phase advance over the same lab window. This endpoint measure differs from the original slope comparison. It uses only past positions for the speed, but locating a peak still requires an extended spatial snapshot. The initial offset is registered at 200. Only readings after 200 are scored.

The pure boosted control gives an apparent maximum 871 ppm error when sampled at x. The speed defining proper time came from a smoothed trajectory, so x is not the appropriate query position. For a locally boosted plane carrier, ∂xφ=−γωrest v. The [first-order correction](lag.md) therefore adds γωrest v(x−u) to the measured phase, using the reference frequency at 0…200. It reduces the maximum to 89 ppm. No coefficient was estimated from the errors. We then [sampled the original field](query.md) directly at u. The directly measured maximum is 86 ppm, meeting the 150 ppm criterion. The discrepancy between linearized and direct interval readings stays below 7.8 ppm, against a 20 ppm tolerance.

|Pair|Peak sampled at x|Linearized at u|Direct at u|Direct at centroid-based u|
|---|---:|---:|---:|---:|
|PB|871|89|86|87|
|MB|82|30|30|30|
|WB|16|13|13|13|
|PA|1656|677|672|675|
|MA|693|553|552|556|
|WC|282|228|227|160|
|PD|3266|1836|1837|1832|
|MD|1139|1073|1074|1072|
|WD|413|378|378|377|
|PE|3499|2310|2319|2295|

All entries are largest absolute interval errors in ppm. The full table (`query.csv`) includes all cases. Repeating with centroid-derived queries yields the same pass classifications at 500 ppm on the tested grid, despite large differences for some dispersing packets. The two most perturbed P launches differ from direct sampling by as much as 69 ppm (PD) and 31 ppm (PE) at particular intervals after the first-order correction. Directly queried nonboosted pairs meeting the usability and 500 ppm timing criteria on every window are WA, WC and WD. The dispersing WC packet remains a counterexample to necessity of energy retention. The larger errors in PD, MD, PE and ME persist after correcting the phase query. Path mismatch is a source of errors in some controls and cannot explain all of these discrepancies. The original 700-unit slope test is a different operational question and remains the primary score.
