# Concentration from an initially hollow shell

**The four original shells all missed the persistence criterion.** The stronger two produce repeated central concentrations and respond very differently from free waves. The classification of persistence changes with box size. These are deterministic runs with a deliberately prepared coherent shell. They do not establish assembly from generic disordered waves.

## Setup

We used the [R368 seven-node microscopic dynamics](../../round368/envelope/report.md) at d=2,h=.5, all five labels, unit spatial step, dt=.25, 230 sites per side. The mean field and its momentum start at zero. The lowest character-one rest pattern has a common phase over a spherical envelope proportional to sin⁴[π(r−16)/48]/r on 16<r<64, zero elsewhere. Its two canonical velocity and displacement quadratures are initialized as in R368. There is no inward phase gradient. The center starts empty. See the [small link-energy qualification](correction.md). Our unit initial first-character action proxy is 78.396. The four trials multiply this by 1,2,3,4. The free law is linear so one normalized free trajectory covers the four amplitudes.

The outer field is pinned at radius N/2−16. Inside that surface a damping rate rises quadratically from zero to .5 across 20 sites. The measured energy density assigns q M q/2 to its central site, gradient squares to their row origins and P²/2 to each site. This gives a valid total energy. Spatial partitions depend on the placement of link energy. We also record the first-character quadratic proxy. Integrated damping loss is tracked separately. Export can itself influence which objects persist.

## Primary and exploratory results

The [protocol](protocol.md) required mean energy inside radius 16 above 20% of initial energy, over five times the free mean, with minimum above 10% through times 600–800. The normalized free mean was 2.346%. Measured means in order of increasing action were 2.738%, 3.187%, 19.794% and 17.543%. The third and fourth minima were 4.287% and 9.430%. At half step the latter means were 19.670% and 17.388%. The initial peaks alone would have given a misleading result.

The two stronger trials had 26.63% and 20.39% means in a later 3000–3200 interval, compared to 0.54% free. By the end, the boundary had absorbed 40.66% and 42.88% of initial energy respectively, compared to 81.01% free. The total energy plus the estimated export differed from the initial value by less than .1% in those three runs. This budget check alone cannot rule out returning waves. See original (`results.txt`), extended (`later.txt`) and the [larger-box protocol](volume.md).

Over the full final 800 time units the third trial averaged 31.04% inside R and 53.44% inside 2R. The fourth averaged 19.66% and 46.05%. The corresponding free fractions were 0.83% and 5.35%. At this late time the measurement along different axes showed considerable asymmetry for the fourth trial, so the fixed central region can miss displaced concentrations.

## Box dependence

At N=230,290,400,500 the third trial's mean fractions within R for times 600–800 were 19.79%, 21.46%, 21.15% and 13.40%. The fourth trial gave 17.54%, 26.26%, 20.41% and 15.26%. The 290 case passes both trials and the 400 case only the third. Both 500 cases fail the absolute mean threshold regardless of a free comparator. Matched free runs cover 230,290 and 400. The data (`volume.txt`) show a substantial volume effect. No infinite-volume conclusion is justified. The initial R368 prepared central objects were far less sensitive under their tested controls. A check with open outgoing spherical waves is needed to isolate what the boundary contributes to shell collapse.

## Phase dependence

Keeping the action profile fixed at three times reference and N=290, we imposed a smooth angle-dependent phase with zero radial gradient. It is a quadratic form on the sphere with zero angular mean. We used four independent matrices with each of two root-mean-square phases and their respective free controls. At .25 radian the mean interior fractions were 15.76–16.52%. At one radian they were 3.20–4.74%. No perturbed run met the primary persistence criterion. The one-radian free comparisons were .93%. This is sensitivity to changing the angular flow, not a test of Gaussian noise or a complete inventory of off-center objects.

The added phase slightly changes the initial energy. In a follow-up we increased the coherent initial amplitude to approximate the initial energy of the first example in each group. The values 87.82857 and 89.04190 matched their targets to better than 0.001% relative. The coherent central fractions were 21.50% and 22.02%, so the higher energy alone does not explain the reduction. This control changes initial action. See comparison (`comparison.txt`) and matched runs (`match.log`).

## Replay

Run bash gather.sh for CPU summary from archived histories. The raw fields are not stored. The 31-column histories include time, character projections, moments, energy and loss as mapped in score.py. read.py applies the successive fixed time windows. GPU replay uses remote.sh then later.sh, volume.sh and match.sh with the printed remote directory as argument on cloudml device 3. The phase series uses parallel.sh on cloudml2 devices 0,1,3, with per-device temporary copies and seeds. GPU wrappers retain the original session deadline and require a fresh allocation and deadline for future replay. The initial implementation on cloudml was adapted from R368 with no change to the interior propagation. The phase generator changes the initialization only.
