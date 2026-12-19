# R502 — Transfer to two stronger native clocks

**The additional free-fall slowdown transfers across the held-out clocks.** In the new compact pairs it agrees with R496's retarded prediction within 0.4% of the kinetic contribution at h=2 dt=.05. With B as the source, two clock residuals rise to 13–18% of the target. The heterogeneous results exclude claiming uniform precision.

## Controls and prespecified comparison

Use the same classical orig 25-field axial kernel, readouts, retarded point-source prediction and units as R496. C=.38798 and D=.3894 are new R488 four-harmonic profiles, with independently measured tail coefficients 1.67453551 and 1.62926401. A=.394591845 and B=.407 have 1.45258993 and .90859257. No field is pinned and no velocity or applied force is supplied. Initial separation 220, fitting t=900–1100, recentered 40-unit aperture.

Both new clocks in isolation passed the amplitude and one-radian tests on every grid. At h=2 dt=.1, fit on 150–450 and predict t=450–1100. Maximum errors are .00288 rad C and .00224 rad D, minimum amplitude ratios .9962 and .9962. The instability seen in longer 125-field periodic trials is outside this sector and interval. No general stability conclusion follows.

The ratio below divides the measured rate shift minus the predicted retarded scalar part by the predicted velocity contribution. Unity is the prediction. No coefficient has been fitted. The pair code gives receiver then source, opposite orders are readouts from the same evolution.

| pair | kinetic ppm | residual ppm | ratio dt=.05 | ratio dt=.1 |
|---|---:|---:|---:|---:|
| AC | −757.68 | −.63 | 1.0008 | 1.0063 |
| AD | −714.38 | −.53 | 1.0007 | 1.0063 |
| CA | −570.46 | −.47 | 1.0008 | 1.0060 |
| DA | −568.69 | −1.64 | 1.0029 | 1.0091 |
| CC | −773.42 | −1.87 | 1.0024 | 1.0068 |
| DD | −726.78 | −2.77 | 1.0038 | 1.0094 |
| CD | −729.15 | −1.66 | 1.0023 | 1.0068 |
| DC | −770.84 | −2.77 | 1.0036 | 1.0090 |
| BC | −729.83 | +14.92 | .97955 | .98443 |
| BD | −688.21 | +14.32 | .97920 | .98417 |
| CB | −215.96 | −39.83 | 1.1844 | 1.1898 |
| DB | −213.74 | −28.54 | 1.1335 | 1.1458 |

The phase variation across j=0,±1 at dt=.2 changes the CB ratio between 1.037 and 1.211, exceeding the timestep error. At D=260, dt=.1, CB gives 1.135 and DB gives 1.006, so a larger separation alone does not remove every discrepancy. Changing h=2 to h=1.5 at dt=.1 changes all D220 ratios by less than .001. Sensitivity to 30 versus 50 aperture is less than .005. All pass the stated half-kinetic-term criterion on aligned scaled starts. Unscaled starts shift some ratios by over .1. Model approximations include finite source size and adiabatic mapping of an extended core to one point. A kinematic contribution is resolved, while the residual depends on the preparation and partner.

## Replay and scope

63 initial and 18 convergence simulations. Retained files include compact/ for local trajectory/phase reconstruction, stand.txt, checks.txt, and retarded.csv. The last column in checks.txt is an unscaled control, and the D260 block uses dt=.1 without .05 comparisons. rescore.py independently checks the 448 rows at aperture 40 to within 1e−14 from the downloaded tracks. All GPU jobs ran on cloudml2:/public-tools/r502 using CUDA_VISIBLE_DEVICES=1 or 2 matching the script lane. For fresh outputs copy R488 native profiles and these scripts to a new sibling directory, sh build.sh, then python3 run.py and extra.py with each lane number and its assigned GPU. harvest.sh recovers from the existing directory. Baselines and all clock timing are computed using retarded.csv; the initial scores.csv also contains the older instantaneous windows and is not the primary test.
