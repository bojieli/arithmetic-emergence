# The second clock loses localization through selective amplification

**A perturbation calculation predicted the first loss of half the tag weight in every one of 26 weak-tag simulations.** The main growing pattern can be identified on the transverse graph. Removing it from the launch extends the measurement interval. Even near-perfect energy conservation fails to prevent the loss.

## What was predicted

We use the [round 47 real logarithmic wave, moving and rest launches, and centroid phase readouts](../../round47/clock/report.md). A carrier is uniform across five residues. A small oscillating component, called the tag, varies across them. The diagnostic weight adds the squared field and squared centered velocity after subtracting each residue mean. A clock can lose localization when distant components grow, even if there is still a strong signal in the center.

We evolved the carrier alone with its linearized tag. For amplitude squared above the logarithm floor, linearization adds $0.2$ to the coefficient $0.1\log u^2$ in the tag force. Below the floor we used the derivative of the regularized map. At each integer time we measured the weight fraction in a sphere of radius five around the energy center. The first sample below half defines a horizon. This convention measures spatial concentration, with no assumption that the clock stops at that time.

The [internal plan](preregistration.md) followed earlier evidence of instability. We froze predictions (`predictions.json`) before simulating the nonlinear wave with tag amplitude $3\times10^{-5}$. The input parameters and carrier trajectories were known. All 26 horizons agreed at unit sampling, exceeding the planned 10% accuracy criterion. Crossings below 75% and 90% and the central amplitude test also agreed including censoring. These are related deterministic calculations. The match tests a linear approximation within one model. It gives no independent evidence for a physical theory of clocks.

The maximum relative errors in first-pair squared-weight gain at times 240, 480, 720, 960 and 1200 were 0.005%, 0.040%, 0.27%, 5.72% and 28.72%. Log amplitude fits trained on 360–720 extrapolated better to 721–1200 with linear time than with log time in all 26 weak runs, all 26 linearizations and all 22 calibration runs. This favors finite-time exponential amplification over the tested power law. It does not identify an asymptotic growth rate. Local 120-unit slopes and longer fits are in results.json (`results.json`).

## Resolution, volume, phase and conservation

At transverse period 20, axial length 241 and axial spacing 1/4, the rest and moving horizons were 637 and 925 for tick 1/10, 522 and 622 for tick 1/20, then 503 and 600 for tick 1/40. Spacing 1/6 at tick 1/60 gave 503 and 604. At tick 1/20 and spacing 1/4, axial lengths 121 and 481 left the 522 and 622 pair unchanged. Transverse periods 30, 40 and 60 gave rest horizon 477 and moving horizons 574, 574 and 578. Exact timing depends on the mesh, while the loss survives these changes. This is axial refinement with fixed transverse links.

At the original 20 by 20 setting and tick 1/20, the moving carrier and tag rates relative to matched rest through 240 were 0.916928 and 0.916891. The kinematic prediction from the measured center speed was 0.917131. Both launches retained at least 95.3% of the tag weight in the sphere. Later phase fits are diagnostics only. At amplitude 0.01 shifting the launch phase by 0.6 in time changed 522 and 624 to 554 and 623.

For successive frames $z,x,y$ let $K=I-\Delta$ and $V(q)=0.05 q^2(1-\log q^2)$. We replaced the nonlinear force by a secant,
$$
y+\tau^2\frac{V(y)-V(z)}{y-z}=2x-z-\tau^2Kx
$$
with derivative at equality. Multiplication by $y-z$ and symmetry of K give conservation of
$$
2E(x,z)=\|x-z\|^2/\tau^2+\langle x,Kz\rangle+\sum_i[V(x_i)+V(z_i)].
$$
The axial spacing multiplies the sum as a common factor. All ten secant launches lost half concentration by 680, despite relative energy excursions below $4\times10^{-12}$. At tick 1/40 the 0.01 secant run lost it at 503 and 598 versus explicit 503 and 600. An independent small CPU fixed-point test agreed with the GPU Newton diagnostics within $7\times10^{-11}$ absolute. This addresses the tested invariant and the chosen local root.

## Which mode grows

As a supplementary check we built a separated rest carrier $S_x S_y S_w f(t)$ from the positive normalized solutions of $-\Delta_h S-aS\log S^2=\lambda S$ with $a=0.1$. The amplitude satisfies $f''=-(1+2\lambda_x+\lambda_w-a\log f^2)f$. Use the centered second difference for discrete time. At residue frequency $B=2\pi/5$, a Y shift multiplies the transverse wave by $e^{iBx}$. Diagonalize $-\Delta_{XY,B}-a\log(S_x^2 S_y^2)$ with eigenvalues D. For each transverse eigenvector times the axial profile $S_w$, the tangent amplitude satisfies
$$
\eta''=-[1+D+\lambda_w-a(2+\log f^2)]\eta .
$$
The coefficient repeats every half-cycle of a periodic f. Its two-by-two transfer matrix has unit determinant. Absolute trace above two gives exponential amplification in one direction. We used the ideal logarithm in the continuous-time equation. The singularity at a simple zero is locally integrable. The change of variable in [continuum.py](continuum.py) handles this endpoint.

For unit peak, transverse period 20, axial period 32 and spacing 1/4, the continuous-time oscillator period is 5.42908777. Among 100 channels with transverse launch weight above $10^{-14}$, one grew. Index 178 (zero based) had $D=4.332249067$, initial weight fraction $7.62\times10^{-5}$, trace 2.0007710714 and amplitude growth rate 0.01022908. Increasing quadrature from 512 to 2048 steps changed the trace by less than $10^{-9}$. Discrete periods of 54 through 3486 ticks at retuned tick lengths approached this rate from 0.00795 to 0.01022. These are numerical Floquet tests on periodic surrogates with discrete space. Varying the peak instead to obtain 110 ticks at tick length 1/20 selects a different dominant channel, 171.

The [projection study](supplement.md) checked six separated evolutions against independent scalar propagation. Relative discrepancies in total growth were below $10^{-8}$. For the original resting Gaussian at tick 1/20 the squared tangent gain by 1200 was about 241,338. Over 99.99% was in the axial ground projection and about 99.3% of that was in channel 178. The unit separated surrogate overestimated the total gain by about elevenfold. The real launch has no established exact period. Its dominant pattern supports the mechanism, with no claim of an exact Floquet exponent for that launch.

## Can preparation protect the clock?

In a [follow-up intervention](intervention.md), removing channel 178 at launch alone extended the 0.01 horizons from 522 and 624 to 825 and 907. By 1200 the second residue pair carried over 95% of the nonuniform weight in both modified launches. Preparing the discrete transverse carrier product together with the lowest tag eigenvector gave 926 and 1007. No projection occurred during evolution.

With the weak tag and the latter preparation, increasing transverse period to 40 at tick 1/20 increased horizons from the unmodified 477 and 574 to 1337 and 1451. At period 20 and tick 1/40 the corresponding change was from 503 and 600 to 1409 and 1629. All four extended modified runs eventually failed. This intervention requires knowledge of the graph spectrum and establishes a longer measurement interval only.

## Replay

Run `python3 run.py` here with C++ available. It verifies the four internal hash lists, the frozen thresholds and the small CPU check, then rebuilds results from saved histories offline. The plans have no external timestamp. The configuration arrays are transverse period, axial length, inverse axial spacing, duration, launch speed, tag amplitude, inverse tick, scheme and time offset. In intervention histories the final two fields instead select the carrier and tag preparations listed in the intervention plan. Null thresholds indicate censoring. Separate spectral outputs are in periodic.json, continuum.json and projections.json.

To regenerate all data in a scratch copy on the original macOS host with Accelerate and configured SSH access to the GPU machine, use the following sequence. GPU roundoff can affect late instability histories. Keep the original hashes for comparison.

```sh
bash launch.sh tangent.cu tangent.txt > tangent_history.txt
python3 freeze.py
for name in holdout pilot calibration; do bash launch.sh full.cu "$name.txt" > "${name}_history.txt"; done
python3 floquet.py
python3 continuum.py
python3 profiles.py
bash launch.sh projection.cu profiles.txt > projection_history.txt
python3 analyze_projection.py
python3 seeds.py
bash launch.sh intervention.cu intervention.txt > intervention_history.txt
python3 extended.py
for m in 20 40; do bash launch.sh intervention.cu "extended$m.txt" > "ext${m}_history.txt"; done
python3 run.py
```
