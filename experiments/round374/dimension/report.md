# Reading the spatial dimension from mutual motion

A force exponent uses the amplitude at several distances. A different test uses the arrival and subsequent motion of a single packet at a known distance. A third test compares entire responses at two distances to suppress uncertainty in source history. All three infer a dimension under stated wave and source assumptions. None selects the dimension of the underlying algebra.

## Derivation

Take wave speed one. A stationary unit source switches on at time zero. Let V be the time integral of the retarded impulse Green function, so that V is the step response. The inward displacement x of a weak stationary probe with zero initial velocity is the double time integral of −∂ᵣV. For t>r put u=t/r and w=√(u²−1). The predictions are

    x₂ = r [u w − acosh(u)]/(4π)
    x₃ = (u²−1)/(8π)
    x₄ = u w/(4π² r)
    x₅ = (3u²−1)/(16π² r²).

Before arrival all vanish. Start with the outgoing spherical impulse δ(t−r)/(4πr) in three dimensions, normalized by unit flux through the source. Integrating over one infinite transverse line gives the two-dimensional impulse Θ(t−r)/(2π√(t²−r²)). The step responses are Θ(t−r)/(4πr) and Θ(t−r) acosh(u)/(2π), respectively. Differentiating the twice integrated responses gives the first two formulas. Integrating a radial Green function in two extra directions gives 2π∫ᵣ^∞ s G_{n+2}(t,s) ds. Differentiation therefore raises the dimension by two via −∂ᵣ/(2πr). For displacement this gives x_{n+2}=−∂ᵣ(x_n/r)/(2π). The fifth-dimensional prediction has a jump at arrival in the ideal point limit. Real packets smooth it.

## One distance, known onset

The archive is known to be three dimensional. We compared four positive amplitude fits separately at each distance. The first 33 late samples determine the amplitude. The next 48 test the shape. We did not fit the distance exponent. The 3D model won on all seven principal trajectories and all 28 choices of trajectory, aperture and density measure. For carrier one the primary prediction errors were .45–.71% relative RMS. The runner-up errors were at least 14 times as large. These are retrospective comparisons on correlated data. Knowing the origin matters. In the late interval x₅=3x₃/(2πr²)+1/(8π²r²). An unknown offset with free scaling makes these two shapes exactly indistinguishable. A launch-time error of 12 model units in the tested positive direction changed six of seven primary classifications to 4D.

## Independent radial controls

We evolved forced radial waves directly, with a finite-volume spatial Laplacian, centered time updates and a Gaussian source. The detector measured the local spatial derivative, integrated twice in time. For immediate launches all 96 combinations of four dimensions, four radii, three widths and two discretizations were classified correctly. The inferred dimension failed when preparation differed from the prediction. A sin² rise over 24 time units gave 30/32 correct. Over 64 units only 8/32 were correct. Every 3D case then resembled a sudden 2D launch. These simulations test the continuum diagnostic independently of the formula implementation. They are not direct higher-dimensional microscopic trajectories.

## Two distances, shared source history

Let Kᵣ be a candidate displacement step response. For a common point-source history with derivative f, linearity gives xᵣ=Kᵣ∗f. Thus

    xᵣ∗Kₛ = xₛ∗Kᵣ

by commutativity of time convolution. This cancels the unknown history for a correct template. It does not guarantee that a competing dimension cannot also fit. We align by the known travel times, include the observed signal starting 100 time units before arrival, convolve on the unit time grid with half weight at the jump and compare 48–128 units after arrival. Score the difference norm divided by the mean of the two norms. The two-distance test uses common units and no fitted amplitude.

All 240 radial comparisons and all 36 microscopic comparisons chose the correct dimension. These counts reuse trajectories at multiple radii, with two resolutions or several closely related readouts. The R373 packets move and radiate, so the point-source argument is only approximate there. A 5% gain decrease at the farther detector reduced the latter count to 34/36. A 5% increase gave 36/36. Normalizing each convolution independently to unit norm removed the relative calibration. The radial score remained 240/240 but the microscopic score fell to 20/36. A detector cannot generally trade away knowledge of both preparation and relative amplitude.

## Replay

Run bash check.sh, bash radial.sh and bash two.sh on a host with SSH access to cloudml. The first and third transfer the R373 records. Results.txt (lowercase filename) gives carrier, separation, diagnostic channel, errors for dimensions 2–5, selected dimension, second-smallest error divided by the 3D error and the four errors when fitting an offset and drift as well. An infinite score excludes negative amplitude. The onset rows use shifts −12,−6,−3,0,3,6,12. Radial rows give dimension, mesh, width, rise, distance, selected dimension, four errors and final measured/predicted displacement. Two-distance rows give true dimension, mesh (zero for packet), width or carrier, rise or channel, two distances, gain (zero means independent normalization), selected dimension and four discrepancies. The initial tar command expanded globs in the wrong directory. It was corrected before scores were obtained.
