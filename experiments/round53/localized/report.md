# Does the moving label stay compact?

A moving detector can register a small part of an expanding wave. To test that explanation we measured the whole field, including its tails, in every direction and compared the shape of the moving distribution with its launch. The test used the five-site propagation rule introduced in round 52.

On the common physical box (64,32,64), all three directions passed the preassigned localization gates at all three lattice spacings. At the finest resolution, a sphere of radius 5.6 held at least 90% of the input-sign contrast throughout the recorded second half of the run. The maximum transverse RMS width increased by less than 0.35% from launch. The nearest faces of the centered periodic box were 16 units away. The measured profile moves with localized sign contrast over this interval. These observations do not establish an indefinitely stable particle.

## What the measurements mean

Each field lives on a periodic three-dimensional base with five internal residues. X, Y and W moves have length h = H/5 and weight 0.25 in the wave equation. Positive Y also adds the x site index to the residue. A second set of moves takes five steps at once with weight 1/H². All of those moves preserve the residue. At each site the acceleration is the sum of weighted neighbor differences and the force −u+0.1u log(max(u²,10⁻¹⁰⁰)). We use centered time differences with step 0.2H.

Launch a real Gaussian packet with an oscillating carrier and a much weaker internal modulation in the transverse ground profile. Two runs differ only by the sign of that modulation, ±0.004. The preparation follows ../../round52/mobile/preregistration.md at launch 0.35, with neutral speed squared 1 + 0.25h². The three trajectories use W, X and the equal X–W diagonal. Measure both fields at times 0,12,…,120.

* Energy weight averages the two fields' centered velocity squared, weighted squared edge differences counted once and (1.1−0.1 log u²)u². It serves as a position and shape diagnostic.
* Sign contrast sums the squared difference in the two fields and in their centered velocities after subtracting each difference's mean over the five residues. It identifies the part of the internal field that depends on the input sign. This paired measurement does not decode a single record or assert that the contrast is conserved.

Circular energy moments locate each field along X and W. Their midpoint at y=0 is the common center. We use periodic minimum-image distances. The transverse radius is the distance from the line through that center parallel to the **prepared** direction. All RMS widths include the tails. R90 denotes the upper edge of the first 0.1-wide radial bin containing a cumulative share of 90%. The overlap is the sum of square roots of products of corresponding normalized spherical histogram probabilities at launch and at observation. This measures radial shape and is insensitive to some angular redistributions. The transverse and longitudinal moments give complementary checks.

## Refinement and directional dependence

| H | X speed | W speed | Diagonal speed | Max contrast R90 | Max transverse contrast width / initial |
|---:|---:|---:|---:|---:|---:|
| 1 | .331551 | .331551 | .338091 | 5.7 | 1.01283 |
| .8 | .338347 | .338347 | .342450 | 5.6 | 1.01438 |
| .5 | .345498 | .345498 | .347075 | 5.6 | 1.00343 |

Speeds use full displacement divided by elapsed time. Width maxima use the six times from 60 through 120. The directional spread falls from .00654 to .00410 to .00158. Dividing the X speed deficit relative to .35 by H² gives .01845, .01821 and .01801. This is consistent with a second-order effect on this observable. Three grids and a changing short-hop contribution to the neutral speed do not establish a general convergence order. A separate exploratory derivation and cell-operator calculation are in continuum.md.

Refinement changes some quantities more than box enlargement. Between H = 1 and .5 in the common box, the largest matched energy-center difference was 1.676 physical units. The radius-five sign-contrast fraction changed by up to .02592. Mobility and localization survive these changes. The exact trajectory remains resolution dependent.

## Periodic boundaries

All 18 paired launches passed the preassigned compact-profile test. At H = 1 we varied physical sides from (60,24,60) to (64,32,64) to (80,40,80). Across either successive enlargement, the largest change in the radius-five contrast fraction was 0.00117. The measured spherical and transverse R90 values stayed in the same bins.

At H = .5, increasing the box from (64,32,64) to (80,40,80) changed the center by at most 0.000436, the radius-five contrast fraction by 0.00120 and spherical R90 by at most one 0.1 bin. In the largest box 90% of sign contrast stayed within 5.6 units in every late sample, versus a shortest centered half-period of 20. The maximum transverse width relative to launch was 1.00637, the minimum radial overlap 0.99779 and the largest late contrast share in the centered outer 15% of any half-period less than 0.000634.

A strict finite-stencil bound is much weaker. A disturbance may cross one long bond per time step, a maximum of five physical units per unit time and 600 units over this experiment. Even the largest box has a shortest period of 40. The Gaussian initial field also has noncompact tails. The observed changes bound the differences between the simulated boxes. They cannot exclude all periodic echoes or bound the error against an infinite domain.

## Scale and verification

The largest grid uses 800 × 400 × 800 base sites and five residues, or 1.28 billion real values per time slice. The two sign trajectories and two leapfrog slices require 40.96 GB of field storage. The launcher's full allocation check with reserve was 44,038 MiB on GPU 0. Each direction took 1,200 time steps for each sign. GPU kernels reduce full-volume moments and histograms before transfer. The reconstructed original grid agreed with the prior round 52 mean center, contrast share and relative energy to within 4.3 × 10⁻¹⁴. Atomic reduction order can change last digits in fresh GPU runs.

The prospective criteria are in preregistration.md, the full comparisons in tables.md, the per-time observables in results.json, and the sizes and normalized speed errors in suite.json. From this directory run

    shasum -a 256 -c preregistration.sha256
    python3 run.py
    python3 tables.py
    python3 symbol.py

For fresh trajectories first invoke python3 launch.py once per stage in order reference, coarse, wide, middle, fine and finewide. This requires an authorized cloudml GPU 0 with CUDA 13.1 and sufficient free memory. The analysis also reads the stored R52 primary histories for comparison.

Each raw row gives x,y,w site counts, direction index (0 W, 1 X, 2 diagonal), H, time, unwrapped physical X and W centers, then 408 numbers each for energy and contrast. Each group contains the total weight, weighted sums of squared spherical, transverse and longitudinal radii, centered boundary-layer weight, radius-five weight, and two 201-bin histograms for sphere and transverse cylinder. The last bin in each histogram holds all radii above 20.
