# R470 follow-up — time shifts, w stability and a weak inversion-odd disturbance

For a y-dependent orig background with w uniform, evolve the 125 real lab-frame fields and their tangent perturbation in one w Fourier sector at a time. Differentiating X M(X²)/2 gives Hessian diag(X) M diag(X) + diag(M X²)/2. The w term contributes (2−2cos(2πk/5))X²/8. k=0 includes all y disturbances, k=1,2 span the rest up to conjugation. Physical space remains spherically symmetric. There is no imposed periodic motion.

Measure the tangent in r≤100 as in R470, recording both raw norm and the norm after removing its instantaneous component along (P,Ṗ) for k=0. An infinitesimal frequency shift accumulates phase and can dominate the unprojected result. A targeted odd mode under simultaneous inversion (x,y)→(−x,−y) is already orthogonal to the even background. It is measured independently from the norm of the odd part of the actual field for the finite disturbance.

## Checks

* On the unmixed R466 .394591845 state the pure y=1 variational equation gives .0010108117 over 3000–9000, versus .0010108117 from the seeded R470 nonlinear experiment.
* Along the y-resolved nonlinear evolution with seed ε=10⁻⁶, a random w=1 perturbation stays within 1.413 times its initial core amplitude through t=35000. For w=2 the maximum is 1.611. The w=1 control at zero y seed likewise stays within 1.413. This rules out a similarly fast secondary response in the seeds tested. It does not exclude weaker instability.
* For the R486 mixed initial states N=3, preparation h=1 R=400, random seed 42 over 12000 gives projected maxima 1.326 (.394591845), 1.317 (.407), 1.332 (.412), 1.338 (.414). The first case has unprojected amplification 61.35, most of which is ordinary phase drift. At .394591845, seed 52 through 30000 gives raw amplification 162.18 but projected 1.249 or less.

## R482 targeted test

The R486 four-harmonic mixed initial state at ω=.394591845 with preparation h=.5 R=500 and the R482 unstable.npz tangent are interpolated at .25 by those source scripts. Simulation h=1 dt=.05 and a half dt check. Scale the perturbation to maximum sqrt(dX² + (dP/ω)²) of 10⁻⁵. R482 predicts γ=2.46835907×10⁻⁵ before this experiment. At t=0–5000 the tangent and direct nonlinear norm give matching slopes 2.444337×10⁻⁵. The short interval is only 0.12 e-fold. This sensitivity illustrates why a generic random perturbation and brief evolution cannot establish stability.

## Replay

In /public-tools/r470/mixed run sh check.sh, sh pilot.sh, sh fine.sh, sh odd.sh, then OPENBLAS_NUM_THREADS=1 python3 assess.py. The additional coarse pilot used ./tangent m0.394591845_1.0_400.0_3_0.bin 0 52 .05 1 30000 200 >pilot52.txt. Directory depends on R482 unstable.npz and R486 exported profiles. The local/*.npz files are decimated by 5. Full traces reside on cloudml3. The first seven columns are t, background y-difference norm, E50, E100, E200, tangent norm, projected norm. The odd runs add actual and tangent inversion-odd norms.

## Longer targeted runs

The instability persists. On 30000–60000, the standalone tangent gives 2.440671×10⁻⁵ and the actual odd component in a separately seeded nonlinear evolution gives 2.440670×10⁻⁵. Over 60000–100000 the rates are 2.438960×10⁻⁵ and 2.438954×10⁻⁵, 1.2% below the R482 prediction. The initial unperturbed high-accuracy profile maintains E100 above 18.03784 versus 18.03793 initial over this interval. This weak mode evades a generic brief test. The projected random disturbance at the same point grows by at most 1.691 in 30000, with random w=1,2 sectors bounded by 1.425 and 1.620.

For the weaker mixed state at .407, three fine-profile tangent runs with the same seed give maximum factors 1.317, 1.466 and 1.655 after subtracting time shift where appropriate, through 30000. E100 stays above 11.09967 from 11.1054. This does not establish stability of all directions.

The probe at .414 labeled weak_* uses a different preparation, the R466 pure y-uniform state with R482's targeted y=1 eigenvector. For that specific run use column 7 (1-indexed) as the complete tangent norm. The final column is inversion-odd alone and need not recover the full mode. Copy ../../r482/pure0.414.npz to weak.npz before running sh weak.sh and python3 weak_score.py.

## Strong mixed result at 160000

For the inversion-odd mixed .394591845 test the perturbation reaches 49.65 times initial by t=160000. Over t=100000–160000 the measured log slopes are 2.438521×10⁻⁵ on the unperturbed background and 2.438441×10⁻⁵ for the odd component of the finite nonlinear run. E100 remains above 18.037824 from 18.037932 throughout. At half dt the t=30000–60000 tangent slope is 2.455027×10⁻⁵, closer to R482. This is a weak linear instability. It does not establish breakup.

The pure .414 discrepancy in the parent report is boundary sensitive. With targeted seeds, moving the onset of damping from 200 to 600 changes E200 at t=30000. Compare the intervals in weak_score.log below. Its dependence on radius invalidates a precise physical interpretation of the early 200-onset rate at .414.
