# R362. Can changing the graph stiffness restore universal free fall?

**Yes, for broad, slowly released waves.** The modified rule predicts the same leading acceleration in every charged band. At the widest preparation, all twenty measured accelerations agreed with the neutral prediction to within 0.017%. Narrower waves exposed differences as large as 22 percentage points between directions.

This addresses the failure in [R361](../../round361/metric/report.md), where two lowest charged bands accelerated transversely at only 19% and 48% of their axial rates. Some excited bands accelerated in the opposite direction. The graph still implements the same arithmetic loop. The change concerns how a disturbance propagates on it.

## Why the change works

Near zero momentum, a massive mode has squared frequency

    ω² ≈ C² [m² + A_X p_X² + A_Y p_Y² + A_W p_W²].

The static field sets the common frequency scale C. The coefficients A determine both the leading velocity change of a moving phase and its acceleration when released from rest. A common clock redshift alone cannot fix them.

A one-step move both translates the field and acts on an internal five-state cell. Five steps translate without changing that cell. We used a finite combination of fifth-step moves to cancel the translation part of the one-step move through sixth order in long-wave momentum. A separate fifth-step term then supplies the spatial curvature. This gives A_X=A_Y=A_W=1 exactly at zero momentum, independently of the rest frequency.

Only the first two moments of the interpolation are needed for the curvature result. Three interpolation nodes suffice. Seven nodes make the different bands agree over a wider frequency range.

## Direct field release

We imposed a static, weak linear background along X or W. We released standing waves with zero initial displacement and a Gaussian envelope of initial velocity. The preparation included no boost or trajectory. The graph dynamics determined the center of energy. All five bands in each of the two independent charged harmonics were tested in both directions.

For width 160, field gradient 0.000005 and time 320, the acceleration divided by the expected slow neutral value ranged from **0.999837 to 0.999856**. For each band, the X and W readings agreed to about the numerical resolution of the test. Their largest difference was 2.37×10⁻¹⁰. The larger common shortfall from one was physical within this preparation. An independent calculation using the initial momentum distribution reproduced the axial acceleration to within 3.0×10⁻⁷ after extrapolating to zero gradient.

At width 40 the largest difference between directions was 5.35×10⁻⁷. At width 10 it was 0.00182. At width 4 it reached 0.22019. Matching the long-wave limit does not establish a single metric for arbitrarily localized probes.

## Which assumptions are necessary?

The three-node control also passed the limiting curvature test. Its measured X/W acceleration ratios at width 160 lay between 0.99921 and 0.99991. The two-node control matched the first moment but missed the second. Its ratios ranged from −0.380 to 0.793. Simply adding fifth links to the old unit-edge rule also failed.

There is a general obstruction for **nonnegative pair springs** on this graph. The short arithmetic moves contribute to the neutral curvature. Their contribution to the curvature averaged over a complete charged cell vanishes because they shift its labels. A trace calculation extends the result to arbitrary homogeneous paths. With nonnegative coefficients, equality in every direction forces all spatially transporting links to act trivially inside the cell. The graph then separates into disconnected spatial classes. The [proof](methods.md) states the precise assumptions.

The successful interpolation uses signed individual coefficients while retaining a nonnegative total quadratic energy. If the original positive pair springs are required, this modification is unavailable. Matching every charged and neutral dispersion over an entire momentum interval is also impossible in this finite straight-link family with nonzero primitive links.

## What remains open

The release tests concern infinitesimal field perturbations about a prescribed static equilibrium. The packets are localized along the gradient and extend across the transverse directions. The calculation does not establish free fall of a self-bound three-dimensional body or create the gravitational source.

The modified law still multiplies every local frequency by C. Clock frequency and signal speed therefore maintain the same ratio, leaving the spatial radar scale unchanged. The [weak light-bending shortfall](../../round361/metric/report.md) remains. Common slow acceleration and the spatial curvature required by general relativity are distinct tests.

[Protocol](protocol.md) · [Follow-up](followup.md) · [Derivation](methods.md) · Field results (`score.txt`) · Independent response (`linear.txt`) · [Cloud replay](replay.sh)
