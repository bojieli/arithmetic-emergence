# When curvature looks like an extra dimension

A flat model favored four or more dimensions in 25 of 30 three-dimensional hyperbolic arrays at curvature −0.25 and 0.1% timing noise. Adding curved three-dimensional candidates recovered the correct curvature in all 30. The median normalized error on withheld links fell from 1.293% to 0.206%. On flat three-dimensional controls the same selection procedure frequently inferred spurious curvature. The positive result depends on the scale, noise and available candidate models.

## An optical distance experiment

Assume a static isotropic medium whose round-trip time for an ideal return equals twice the shortest optical distance in units with optical speed one. Each link gets an independent multiplicative factor $1+\sigma Z$, with Z standard Gaussian. This is a test of spatial geometry from calibrated timings. It makes no claim to distinguish gravitational curvature from refraction or clock conventions with the same optical metric.

Generate 29 sites. Site zero is the origin. Each remaining site has a direction uniform on the unit sphere of its tangent space and a radius a with distribution $\Pr(a<s)=s^d$ on the unit ball, where d is the simulated dimension. This sampling is uniform in a flat tangent ball. It does not weight points by curved volume. The truth is one of the following.

* Ordinary three-dimensional or four-dimensional Euclidean space.
* Three-dimensional spherical or hyperbolic geometry with absolute sectional curvature 1, 1/4, 1/16, 1/64 or 0.6.

Changing absolute curvature is equivalent, up to common units, to changing the footprint radius in curvature-radius units from 1 down to 1/8. All spherical samples lie in the hemisphere centered at the origin. We generate distances with the ordinary, spherical or hyperbolic cosine law. Direct rays are along geodesics. The simulation omits caustics, finite bandwidth, multipath and time evolution.

The first nine IDs are anchors with unknown positions. Use the 216 links with at least one anchor for reconstruction. Among the remaining sites, use 45 noisy mutual links in a group of ten to choose the model. Compare predictions on the other ten's 45 exact mutual distances, kept separate from selection. Ignore links across the two groups. The error score is the Euclidean norm of distance discrepancies divided by the norm of the vector of distances. Timing errors have the same score because the round trip multiplies both terms by two.

## A common reconstruction for both signs of curvature

Write $S_K(d)$ for $\sin(\sqrt K d)/\sqrt K$ in positive curvature, $\sinh(\sqrt{-K}d)/\sqrt{-K}$ in negative curvature, and d for zero curvature. Define $D_K(d)=4S_K(d/2)^2$. With $a_i=d_{0i}$ and $D_i=D_K(a_i)$, the cosine laws give
$$
G_{ij}=\frac{D_i+D_j-D_K(d_{ij})}{2}-\frac K4 D_iD_j
       =S_K(a_i)S_K(a_j)\,u_i\cdot u_j .
$$
Here $u_i$ is the unit direction at the origin. Thus the reconstructed Gram matrix is positive semidefinite and of rank at most d for the correct noiseless constant-curvature model. A negative eigenvalue at K = 0 on perfect data excludes an exact Euclidean realization at **any** dimension. Noise can also make eigenvalues negative, so a sign test alone is unsafe.

Diagonalize the 8-by-8 block of the noncentral anchors using a Jacobi iteration. For each positive eigenpair $(\lambda,v)$ above a relative threshold $10^{-11}$, project each site's row of the rectangular anchor Gram matrix onto v and divide by $\sqrt\lambda$. The resulting coordinates y estimate $S_K(a)u$. Recover $D_i=2|y_i|^2/(1+\sqrt{1-K|y_i|^2})$, use the same Gram identity to predict the chord variable on a new link, and invert $D_K$. Candidate reconstructions outside the permitted hemisphere receive a large penalty.

Flat hypotheses retain the first one through eight positive coordinates, subject to numerical rank. Each curved candidate retains up to three. The curvature grid excludes ±0.6 to test sensitivity to missing models. This compares specific spectral reconstructions, without attempting global least-squares optimization over every possible embedding or fitting arbitrary spatial curvature.

## Selection and controls

After seeing false detections in a pilot with seeds 3256 through 3285, we added a conservative comparison requiring at least a 10% validation improvement over the best flat model to accept curvature. We retain the original selection as a control. Both use 30 new seeds 4356 through 4385 at each shape and noise level (0, 0.001 and 0.01), for 1,080 runs. Shapes share draws within each dimension. The 10% margin is a heuristic, with no calibrated significance level.

On perfect data all on-grid cases recovered the correct curvature and test errors below $10^{-9}$. Every nonzero tested curvature produced a negative relative eigenvalue below $-10^{-9}$ in the flat anchor matrix on noiseless data. Even the noiseless hyperbolic case K = −0.25 favored four or more flat coordinates 25 times. At K = +0.25 with 0.1% noise, none of the flat fits favored more than three dimensions. The median prediction error still fell from 1.675% to 0.202% when curvature was available.

At 0.1% noise both selectors recovered the exact K = ±0.25 cases. Both retained flat geometry for all 30 flat four-dimensional controls, though only 20 were assigned exactly four dimensions. On flat three-dimensional data the unpenalized selector falsely reported curvature 21 times. The conservative version did so five times. At the smaller footprint K = −1/64, the conservative selector recovered the correct sign only eight times. At K = −0.6 outside the grid it recovered the sign 17 times at that noise level. Coarse hypothesis spacing can mimic weak evidence. In particular, additional measured dimensions alone do not establish an extra physical axis.

Run python3 run.py. The JSON records scores, ranks, chosen curvatures, signs, smallest relative eigenvalues and held-out errors for both selection rules.
