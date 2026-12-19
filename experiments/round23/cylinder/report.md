# Can travel times reveal a cylinder’s dimension and circumference?

Among 60 simulated flat cylinders sampled widely enough to allow winding shortcuts, 59 were selected as cylinders at 0.1% relative timing noise. In 58 cases the recovered dimension was correct and the circumference estimate was within 2%. At 1% noise only 29 cases met both criteria. An observer confined to a sufficiently small patch cannot identify any circumference from shortest travel times, even with exact data.

## What the observer knows

Use the product of a circle of unknown circumference L with one or two ordinary lines. For a consistent lift into Euclidean coordinates, the shortest distance between i and j is
$$
d_{ij}=\min_{n\in\mathbb Z}\|x_i-x_j-nv\|,\qquad \|v\|=L .
$$
The direction of v is unknown. Assume calibrated unit optical speed and round-trip time twice this distance. Draw L uniformly between 3 and 9. The score uses relative errors, so a constant change of units would rescale all recovered lengths. With an unknown speed one would estimate a travel time around the circle.

Place an origin, 12 labeled anchors with each coordinate uniform in $[-0.12L,0.12L]$, and 32 further sites with coordinates uniform in $[-0.36L,0.36L]$. The first coordinate is periodic in the simulation. Neither the coordinates nor the periodic direction nor L is supplied to the fit. The observer relies on the existence of a common lift in which **all anchor links are shortest without wrapping**. The largest possible periodic separation on those links is 0.48L. Some other links cross half a circumference and are shorter via another lift. There is no physical seam whose position can be inferred. Only the advantage of changing lift is measurable.

Take 30 seeds per dimension and reuse the same arrays across noise levels. Each measured link has an independent centered Gaussian fractional timing error with standard deviation zero, 0.001 or 0.01. Use 494 links involving the origin or another anchor for reconstruction, 190 mutual links among 20 further sites for model fitting and selection, then withhold all 66 mutual links among the remaining 12 sites. The last sites are localized using the anchor readings. This tests held-out links among already localized sites. It does not predict positions of unseen sites.

## Reconstruction and tests

Anchor dot products follow from the distance identity $x_i\cdot x_j=(d_{0i}^2+d_{0j}^2-d_{ij}^2)/2$. Diagonalize the anchor Gram matrix, ignoring eigenvalues at most $10^{-11}$ of the largest. Project each other point on those principal axes using its anchor dot products. Compare ranks one through five when available. A full-rank noiseless anchor configuration determines the lift up to a rigid frame. Rank deficiency, restricted sampling and noise can prevent identification.

For $u=x_i-x_j$, a one-winding shortcut has
$$
\|u\|^2-d_{ij}^2=2|u\cdot v|-\|v\|^2.
$$
For a given rank, take large positive discrepancies above one tenth of their maximum and a numerical floor. Orient the differences according to their dot product with the largest-discrepancy difference. Estimate v by linear regression with an intercept. Then reassign one-wrap links and perform up to six least-squares corrections on squared distances. When the shortcut labels and signs are correct, d+1 affinely independent differences suffice for the linear stage. Our sign heuristic need not find them. The final predictor rounds the optimal winding number to the nearest integer.

Retain a cylinder only when it respects the unwrapped anchor assumption and reduces normalized distance error by at least 25% relative to the flat fit at the same rank and across ranks. Prefer lower rank within 5% of the best score of the selected type. The error metric is the Euclidean norm of distance errors divided by that of target distances. Model selection uses noisy links. Final errors use the withheld noiseless distances. This is an exploratory heuristic. In an early version dropping the anchor consistency check caused false positives on flat controls. That discovery motivated imposing the same lift assumption during model selection as during reconstruction. The results below use those same seeds, so they are not independent confirmation of selection thresholds.

## Outcomes and negative controls

* At zero noise joint success was 30/30 in dimension two and 29/30 in dimension three. In the remaining case the algorithm selected flat geometry. There is no general guarantee of enough independent shortcut links or correct sign assignment.
* At 0.1% noise joint success was 29/30 in each dimension. In two dimensions median relative error on withheld links fell from 9.91% for the unrestricted flat baseline to 0.242% with model selection. In three dimensions it fell from 8.43% to 0.325%. Median absolute relative circumference errors among selected cylinders were 0.0375% and 0.107% respectively.
* At 1% noise, 24/30 in dimension two and 5/30 in dimension three met the joint criterion. Median errors on withheld links were 2.45% and 6.73%. More coordinates and fewer informative shortcuts relative to nuisance directions make this reconstruction fragile.
* For a small patch use ±0.23L instead of ±0.36L. Every link now has an ordinary Euclidean distance. The same readings are compatible with a plane and every circumference exceeding twice the largest separation along the chosen periodic direction. The algorithm selected zero cylinders on these 60 patches and on 60 ordinary unwrapped arrays at each noise level. A failure to see a wrap leaves the topology open.
* Replacing travel on the cylinder by straight ambient chords gives periodic-coordinate contribution $(L/\pi)\sin(\pi|\Delta x|/L)$ to the distance in quadrature. The points now have an ordinary Euclidean realization one dimension higher. The method selected zero cylinders. It recovered the **ambient** rank d+1 on 60/60 exact and 52/60 mildly noisy arrays. The propagation law determines which dimension is measured.
* A circular cylinder and the extrusion of a rectangle with sides 0.35L and 0.15L have identical intrinsic distances between points matched by arc length and height. Across another 30 arrays with 990 links each, folding the circle into that rectangle and recovering the arc coordinate gave maximum intrinsic error below $10^{-13}$. The median relative change in ambient chord distances was 7.90%. The same intrinsic equality holds for any smooth simple cross section of the same perimeter, since unit-speed parametrization induces the same metric. An observer who only times intrinsic geodesics cannot reconstruct the extrinsic bending.

Run python3 run.py to regenerate results.json using the standard library. The rank reconstruction adapts the Jacobi routine in round22/geometry. Results are synthetic tests of distance geometry, with no assumption that universal gravity or the ambient embedding emerges.
