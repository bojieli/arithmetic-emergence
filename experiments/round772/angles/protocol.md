# R772. Does a locally generated neutral signal reach transverse directions?

The 1D tour in R759 and R762 was embedded in physical 3D with a uniform radial coefficient fixed at the series effective c²=.5080384924246152. R762 already finds axial 10% crossings at t257 and 313 on the h=.04 tour grid at 200 and 240, and t258 and 314 on the uniform grid. These results informed the forecast. We now compare three radii and seven directions from the same centered source. A low-amplitude angular difference would test compatibility of the axial effective medium with a supplied transverse speed. It cannot demonstrate microscopic isotropy or derive the transverse law.

## Launch

Use R759 isolated weak ω=.407 data with the entire cell mean removed from both displacement and velocity, compact support of radius 96 and no initial periodic correction. No imposed neutral tail or exterior signal. All 125 components evolve under the original law in the axially symmetric 3D sector. The field is independent of azimuth and the spectator internal label. For a negative control, retain the layered tour operator, remove nonlinear terms and evolve with the same vacuum Hessian. The latter can still generate a cell mean through microscopic stiffness heterogeneity.

Keep the source at z=0. Choose exact grid points at radii 160,200,240 and cos θ=−1,−.8,−.6,0,.6,.8,1 relative to the positive axis. These are Pythagorean triples, so no detector interpolation in space is needed. Save internal mean and standard deviation of the unfiltered real displacement. T440. Domain reaches at least cT+110 transversely and max axial speed times T+110 on both axial ends, with fixed exterior. Outer boundary contact via the initial field's compact support would require a speed above the corresponding continuum maximum. Discrete stencils have tails. Test tour and homogeneous with h=.04, ΔR=2,1 and dt=.02, optional h=.08 dt=.04 and h=.02 dt=.01. The radial discretization is the R744 fourth-order regular-axis stencil. Save every .5 except h=.08, which saves every 1 to retain R762's dt.

## Scoring

Let H be minus measured mean divided by cQ/r, with Q=.8879636367810232 from the original W tail at 400 in unit-speed coordinates. The launched profile has no such tail. At each detector find the first three consecutive samples above .1. Use straight interpolation from the preceding sample for timing. Also tabulate .5 and .9 thresholds, the absolute first qualifying sample for comparison to R762, and the mean H over 390–440. Avoid interpreting a threshold as the exact first arrival. The timing window tests separation-dependent motion of this signal at fixed fractional amplitude.

Primary gates apply to tour h=.04 independently at ΔR=2 and 1.

1. At each radius, the maximum minus minimum 10% time over angles is below 5. At each angle the 10% delays over each 40-unit increment differ from 40/c by less than 4.
2. Every late H differs from unity by less than .10. At each radius the angular range of late H is below .03.
3. At each radius the maximum RMS difference in H from the transverse direction using the entire trace is below .03.
4. At h=.04 ΔR=2 the linear tour control has maximum late |mean H| below .1 and peak absolute H below .2 across all detectors and times.

Report conjunction, uniform and mesh sensitivities. Also report angular dependence of the internal standard deviation. A signal restricted to non-neutral modes is not the tested effect. No change to the R759 evolution kernel or charged profile is intended. The CPU pilots at much coarser h are checks only. No production output has been read.
