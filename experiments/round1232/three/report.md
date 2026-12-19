# R1232 | A focused three-dimensional pulse clock

None of the six launches puts half the energy inside radius 24 at launch. The inward chirp does concentrate both frequencies around midflight. It also amplifies transverse timing errors. Both pulse contrasts pass every timing interval only for the broadest transverse width tested, with less than 4% of launch energy inside the sphere.

## Experiment

Use the [R1223](../../round1223/combined/report.md) ordinary and central masses .415627 and .359436. Use [R1229](../../round1229)'s width w²=c²·256/m, giving 24.18967 and 26.01185. For each mode launch a free incoming waveform with displacement proportional to

    exp[−(1+ia)(x²/w² + R²/W²)/2]

and velocity −im times that displacement. Here R is transverse radius and a is 1 for inward chirp and 0 for no chirp. Both modes have equal integrated squared envelope. W=w for the isotropic runs. The wider controls use W=48 and 96 for both modes. The primary data are untapered incoming Gaussians in the exact [R1228](../../round1228/transverse/report.md) linear continuum solution. This includes the mapped initial tails. A separate test restores the longitudinal taper.

The quintic pulses, their predicted detector paths, reference calibration, sampling and endpoint tests are as in R1223. Test every pair through time 256 separated by at least 32 predicted units, both individually and for the central minus ordinary rate. In scores.csv (`scores.csv`) and taper.csv (`taper.csv`) the inherited labels light and heavy mean ordinary and central respectively, independent of physical mass ordering. W=0 denotes W=w.

## Timing and energy

Worst absolute ppm across both r=.8 and 1.25. Post uses only endpoints from time 200. The age column gives the largest absolute error at time 240, in time units. Energy entries give the fraction of current nonconstant-mode energy inside a sphere of radius 24 at the detector, as percentages. Each slash separates the lower and higher pulse contrasts.

|Chirp|W|Full individual|Full pair|Post any|Age|Launch %|128 %|256 %|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Inward|w|7239|939|1837|.2316|39.26|63.32 / 75.54|40.61 / 42.16|
|Inward|48|1574|445|171|.0938|13.73|19.01 / 23.37|21.96 / 20.68|
|Inward|96|313|83|12|.0165|3.71|4.33 / 5.40|4.36 / 4.15|
|None|w|2925|415|456|.1042|39.45|26.28 / 37.24|18.11 / 18.55|
|None|48|1106|273|34|.0530|13.77|10.46 / 14.85|10.02 / 9.86|
|None|96|286|72|.85|.0143|3.72|2.86 / 4.08|2.87 / 2.81|

For the isotropic focused packet at r=.8 the two age discrepancies are +.13330 and +.15494. At r=1.25 they are −.19886 and −.23159. Every one of 4753 post intervals for either contrast fails the individual 500 ppm timing test in at least one clock. The isotropic unchirped pair passes every post interval while failing the full timing test. All six primary launches have relative signal above .454 and quarter-unit phase steps between .070 and .130 radians. A timing failure here cannot be attributed to unresolved phase turns.

## Why the radius matters

In paraxial free propagation an isotropic Gaussian of initial width w has squared envelope width w²(1−aD/w²)²+D²/w² at time 256, D=c²·256/m. The larger of the initial and final widths is therefore at least √D for any common isotropic quadratic phase, with equality for w²=D and a=1. In 3D the fraction of squared envelope in radius L at width w is erf(L/w)−2(L/w) exp[−(L/w)²]/√π. At L=24 this already falls below .5 for either optimum width. This bound is limited to the free paraxial Gaussian family. The exact continuum energy check independently excludes sustained half retention for the tested launches. At rest the isotropic focused sphere fractions are 39.26%, 69.91% and 41.26% at 0,128,256.

The chirp also concentrates transverse momentum contributions at the detector around focus. Each transverse momentum experiences a different null shift, m²/(m²+c²p²) times the nominal shift. In paraxial propagation the transverse factor of the field is proportional to [1+i(1+ia)c²(t−δ)/(mW²)]⁻¹ at the detector. Its reference at mapped age t+δ has t+δ in place of t−δ. A rapid change of this factor near focus gives larger phase-rate errors for an inward chirp. The numerical values above use the complete relativistic dispersion and both temporal frequency signs.

## Numerical checks

Integrate longitudinal and transverse radial Fourier momenta by Gauss–Legendre quadrature. The envelope transform has complex Gaussian weight proportional to exp[−(w²q²+W²p²)/(2(1+ia))]. Use the full [R1228](../../round1228/transverse/report.md) sector transfer with negative and positive frequency components. Refining from 112×56 to 144×72 nodes changes signals by less than 2.4×10⁻¹⁰ and peak rates by less than 10⁻⁸ ppm. Replacing the incoming longitudinal Gaussian by the tapered (`taper.csv`) R1229 profile on 72…96 for chirped launches changes peak timing scores by at most 3.03 ppm. This taper test uses a finite frequency cutoff of .8 with 160 and 192 longitudinal nodes. It does not change a timing gate.

For energy (`energy.csv`), use the pointwise sector coordinates T_p=t+(1−β)Δ/2, X_p=x−c(1−β)Δ/2 where β=c²p²/(m²+c²p²). If F is the longitudinal sector solution and A=(1−β)(ρ²−1)/2, its physical derivatives are

    F_t=(1+A) F_T − c A F_X
    F_x=(1+A) F_X − A F_T/c.

Integrate radial Fourier modes with J₀(pR) and radial derivative −pJ₁(pR). Sum |F_t|²+c²(|F_x|²+|F_R|²)+m²ρ²|F|² after reconstruction in each mode and then sum over the two orthogonal internal modes. Integrate the sphere in cylindrical coordinates. For total energy use transverse Parseval and x from −210 to 210 with quadrature split at the pulse knots. The ratios to incoming energy are recorded separately because the prescribed background exchanges energy with the linear perturbation. For example, at 128 the isotropic focused energy in the aperture relative to the initial total is .556 and .913 for the two signs.

The unperturbed initial integrated energy for unit envelope norm is 2m²+c²(1+a²)(.5/w²+1/W²). Integrating the initial Gaussian over the sphere independently gives fractions agreeing within 2×10⁻¹⁴. Increasing momentum and longitudinal coordinate quadrature changes energy fractions by less than 10⁻¹² with fixed radial order 16. This checks numerical resolution at the sampled instants. It does not bound a possible minimum between samples or an arbitrary alternative family.

[Protocol](protocol.md) · [Replay](replay.sh) · Checks (`replay.log`)
