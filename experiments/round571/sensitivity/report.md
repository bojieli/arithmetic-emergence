# R571 — The carrier is mostly sensitive to the charged propagation speed

## Prediction

The mixed .394591845 static core predicts a weight of .062835 for the neutral speed and .937165 for charged speed in the moving/rest clock ratio. The *rest frequency itself* is more sensitive to neutral speed, with logarithmic derivatives .188504 neutral and .084395 charged. Both statements concern conditional perturbations of an imposed continuum kinetic law.

I used the original harmonic profiles and their linearized equations. R545 and R557 neutral results were visible. The predictions in freeze.py and frozen.txt were fixed before reading R567. The rest formula was also fixed before the first R567 traces became available. See protocol.md for later exploratory controls.

## Derivation

Write the cycle-averaged action variable as Q = ∫⟨π ∂θX⟩ d³x, θ increasing with time, and let E be the energy of a member of the rest family. Then dE/dQ = ω. In the truncated harmonic calculation Q = ω ∑ₙ n²∫|Aₙ|² using both signs of n. This is the action conjugate to a common time phase, with no requirement of continuous counter symmetry. It is only approximate for a radiating real solution. The R486 quantity I uses folded charge weights and is distinct when higher harmonics are present.

Let G₀ = ∫|∇A₀|² d³x. The neutral component is the static harmonic for truncation through n=4. The physical sector indexed by counter zero would include n=5 in a higher truncation. At unit speed the reduced energy E−vP of the boosted orbit at fixed Q is E_rest/γ, so its action derivative is the lab phase rate measured along the core, Ω = ω/γ. Change neutral speed c₀ at fixed v,Q. Stationarity of the reduced energy at fixed action removes first-order shape terms. Differentiating the kinetic stiffness c₀²/2 gives the integrated neutral gradient on the boosted orbit. Volume contracts by 1/γ and the longitudinal derivative grows by γ. Spherical symmetry assigns one third of G₀ to that direction. Consequently

    ∂₀(E−vP)|Q,v = G₀ (1+γ²v²/3) / γ
    ∂₀ ln Ω_rest = G₀′(Q)/ω
    ∂₀ ln(Ω_move/Ω_rest) = α v²/(1−v²)
    α = (dG₀/dω) / (3ω dQ/dω).

A common change of both speeds rescales all three spatial coordinates. For unchanged Q the intrinsic frequency becomes ω(Q/c³). The kinematic factor is sqrt(1−v²/c²). Subtracting the neutral result gives the charged rest sensitivity −3Q/(ω dQ/dω)−3α and the moving/rest sensitivity (1−α)v²/(1−v²). At finite split the saved formula uses exact charged units and the linear neutral perturbation in c₀/c_ch−1. It predicts the change in the ratio after dividing by sqrt(1−v²) at the measured v. Paired measurements also divide by the equal-speed normalized ratio, thereby removing its initial bias.

These identities apply to nearby stationary moving orbits of equal action. A sudden gradient kick may change the core state or the amount of cycle action lost to radiation. Finite-duration phase estimators can be affected by oscillations. Neither stationarity nor exact Q conservation was assumed as a measured fact in the moving tests.

## R494 harmonic estimates

predict.py differentiates the R486 sparse system with respect to ω. Write U=r(X−1) in radial coordinates. Integrating its squared radial derivative includes the analytic static 1/r exterior. For outgoing harmonics the finite-radius action and flux are approximate. I used R=500 with h=.5, held the remote radiation impedance fixed in the derivative and retained the R486 phase constraint. All action and gradient integrals omit one common normalization. G₀/G is the fraction of *rest spatial gradients* in the neutral sector. It would give a misleading speed sensitivity.

| Profile | G₀/G | Q | dQ/dω | α | ∂₀ ln ω | ∂ch ln ω |
|---|---:|---:|---:|---:|---:|---:|
| mixed .394592 | .68213 | 88.567 | −2467.43 | .062835 | .188504 | .084395 |
| pure .394592 | .69197 | 88.927 | −2271.79 | .068916 | .206747 | .090857 |
| mixed .407 | .67366 | 53.795 | −3587.50 | .024974 | .074923 | .035606 |

At R=250 with the same input cropped to three harmonics, α changes by less than .000016. This is an operator check only. Solving again at fixed Q under small speed variations is stronger. See check.txt and small.txt. At ±.0001 the recomputed mixed N=3 rest slopes are .188559 and .084447. For weak N=4 the full R=500 calculation gives .0749231 and .0356059 at ±.00001. The weak R=200 results differ and sometimes fail to converge. The smallest 1e−7 changes can fall below solver tolerance and give spurious zeros. The outer weak harmonic matters.

## Rest frequency tests

Using the same peak phase readout and t=200…2050 as R557, the mixed neutral centered slope from ±2% is .188791. The pure and mixed ±8% neutral slopes are .207062 and .191391. The charged ±2% mixed result from R567 is .084764. The later start t=400 gives .188316 neutral and .084321 charged in the ±2% trials. At ±2% both measured rest slopes are within .5% of the static predictions.

As an independent test I differentiated the full radial orig PDE at unit speeds. The speed derivative adds 2ΔX projected onto the appropriate sector to the tangent acceleration, with zero initial perturbation. R513 supplies the radial solver with outgoing internal mean and damping on the orthogonal complement. The boundary rule itself is held fixed. At the center I differentiate the unwrapped phase built from consecutive k=2 complex inner products. See dynamics.txt. The h=1 dt=.05 R=400 mixed slopes in t=200…2050 are .188880 neutral and .084813 charged. With t=1000…6400 they approach .188417 and .084411. Halving dt or enlarging R to 750 changes these late sensitivities by less than .000007. The corresponding long-window pure slopes .206469 and .090739 are within .14% of prediction. Weak has a slower response examined separately below.

## Moving neutral tests

All paired shifts below are ppm of the normalized moving/rest ratio. The reference is the matched equal-speed R557 mixed run or R503 pure run. The table uses the peak and start t=200. Both tracks and starts are in scores.csv.

| Profile | Neutral speed | Observed | Static first order | Gradient fraction |
|---|---:|---:|---:|---:|
| mixed | .98 | −251 | −293 | −3176 |
| mixed | 1.02 | +192 | +293 | +3185 |
| mixed | .92 | −1245 | −1158 | −12571 |
| mixed | 1.08 | +610 | +1174 | +12747 |
| pure | .92 | −1284 | −1267 | −12725 |
| pure | 1.08 | +500 | +1286 | +12914 |

The neutral effect has the expected sign and order of magnitude. The mixed ±2% centered weight is about .0475, 24% smaller than the equal-action prediction. Varying detector and start changes the one-sided weights by less than .001 in this pair. A model using the raw gradient fraction overpredicts the effect by more than an order of magnitude.

A secondary spherical approximation solves new static profiles at fixed rescaled Q. The neutral stiffness in charged comoving coordinates has spherical mean d²+(d²−1)v²/[3(c_ch²−v²)], d=c₀/c_ch. The quadrupole is discarded. This predicts −324 and +265 ppm at ±2% neutral, within about 73 ppm on each side. At ±8% it predicts −1773 and +766 mixed, −1997 and +799 pure. Direct continuation near .398 failed in the positive branch. Solving the final point directly from both the unmodified and dilated profile gave consistent values (restart.txt). At the negative split the finite calculation made agreement worse. In another post-hoc check, using the measured mean central norm to estimate action loss did not reliably improve the predictions (core.txt, correct.txt). A changed mean norm during a kick does not uniquely identify the action of a nearby equilibrium.

## Moving charged test

The R567 launch speeds changed measurably when the charged stiffness changed. I used the measured speed in the frozen formula. Peak results for t=200…2050 are paired shifts in ppm as above.

| Charged speed | v | Observed | Frozen model | Charged kinematics only | Gradient fraction |
|---|---:|---:|---:|---:|---:|
| .98 | .419812 | −4073 | −4134 | −4421 | −1306 |
| 1.02 | .450099 | +4536 | +4621 | +4921 | +1670 |

The static formula is within 89 ppm across starts and detectors, about 2% of the measured change. Charged kinematics alone misses by 347 and 385 ppm, so the small neutral share is detectable at this scale. The remaining error has the same sign as the corresponding R557 error. For both single-sector experiments the sign of the residual reverses between the negative and positive changes.

**Exploratory difference between perturbations.** Write y = log[(moving/rest rate)/sqrt(1−v²/c_ch²)], k = (c₀/c_ch−1)v²/(c_ch²−v²), and Δ for half the signed difference at ±2%. With the equal-speed bias removed, Δy/Δk gives .047537 in R557 and .078455 in R567. Their opposite errors motivate a diagnostic that cancels any equal additive shift in Δy across the two families.

    (Δy_neutral − Δy_charged) / (Δk_neutral − Δk_charged) = .062998

Across both tracks and both starts this lies between .062968 and .063237, within .64% of the static .062835. The common residual in Δy is −72 to −74 ppm. This diagnostic was chosen after seeing both data sets. It assumes equality of the residual and gives one fitted nuisance term. No symmetry of the launch forces this equality. A fresh ±1% pair in each sector could check whether the cancellation persists. If the residual is locally linear in both changes then perturbing both speeds by ±2% at the same fixed preparation should give about −144 ppm in the half-difference, even though a properly prepared moving equilibrium has zero common-speed residual. That separate prediction includes the empirically inferred bias.

The R578 contracted boost supplies an independent preparation check. Taking the direct R571 neutral tangent at comoving times and multiplying its instantaneous response by 1+γ²v²/3 predicts effective weights .06027 and .05812 at starts 200 and 400. See boost.txt. This supplementary approximation neglects the tilted initial slice and assumes v=.5. These predictions were communicated before reading R578 results.

## Weak outer response

For the .407 core the long 1000…6400 neutral and charged tangent measurements are .079534 and .037703. Both exceed the static predictions by about 6%. At t=200…2050 the neutral result .081532 is 8.8% high. This discrepancy led to a test of a second, much slower internal response.

The radial decomposition in lag.txt shows that r=100…300 contributes just .007 of 53.795 to Q, yet contributes −234 of −3588 to dQ/dω. Almost the whole contribution comes from the second harmonic. Its real linearized operator with the other harmonics held fixed has several nearly degenerate states at RMS radius 154. Their eigenvalues near −.000115 imply a rough beat period 89000. These modes carry about −295 of the total derivative (pole.txt). This is an unusually large derivative of a very small occupation.

With all four harmonics coupled, the linearized envelope obeys the quadratic pencil

    P(z) = H − 2z B + z² I

where H is the stationary Jacobian without the phase penalty and B generates each nω rotation. For a step of speed, b is the projected force 2ΔX. A simple imaginary pole z with vector v contributes to the center fractional rate via twice the real part of

    − (phase projection of v) ⟨v,b⟩ exp(zt) / (ω ⟨v,P′(z)v⟩).

This uses the harmonic inner product and approximates the pencil as self-adjoint on the imaginary axis. Outgoing boundary terms, the missing n>4 terms and fast contributions limit its accuracy. I used the full N=4, R=500 operator in coupled.py. Smaller N or R without resolving equilibrium can spuriously lift the zero mode. In particular the anomalous 422569 period of the cropped N=3 system contributes almost the whole static slope. I excluded these cropped operators from the prediction.

For the full input the dominant period is 69720. The residues of three modes at periods 69720, 55633 and 50416 add .005143 and .002437 to the neutral and charged initial sensitivity. The resulting t=1000…6400 predictions .079722 and .037880 explain the sign and size of the discrepancy. The pre-read predictions for later windows are stored in longpred.txt. They predict a neutral minimum around 30000…40000 of .07027 followed by a rise.

Discrete time dispersion is important. At a fixed fundamental frequency represented on the leapfrog grid the second harmonic squared frequency symbol has an extra −ω⁴dt². At dt=.05 this changes the detuning by +.0000686, comparable to its magnitude. I recomputed the discrete equilibrium using the sine time symbol, fourth-order spatial stencil and the action with n sin(nωdt)/dt weights. I then projected the same low modes on this new equilibrium. With dt=.05 the predicted neutral stationary response falls to .06203 and the slow residues rise to .01798, leaving their sum .08001 almost unchanged. The dominant period grows to about 104500. The dt=.025 stationary estimate is .07350. These are approximations using a radial h=.5 harmonic grid and the original cycle action. The actual PDE starts at h=1 with the R494 profile and without re-equilibration.

**Long-time failure.** The radial neutral sensitivity did drop through its stationary value, but the anticipated late recovery did not occur by t=50000. The bare prediction fails to describe the long response. The discrete-symbol control explains part of the difference.

| Time | Bare prediction | Corrected dt=.05 | R400 dt=.05 | R750 dt=.05 | Corrected dt=.025 | R400 dt=.025 |
|---|---:|---:|---:|---:|---:|---:|
| 1000…6400 | .07972 | .07946 | .07953 | .07954 | .07965 | .07953 |
| 10000…20000 | .07572 | .07230 | .07511 | .07474 | .07518 | .07553 |
| 30000…40000 | .07027 | .05205 | .05469 | .05371 | .06755 | .06290 |
| 40000…50000 | .07265 | .04647 | .04098 | .04237 | .06918 | .05798 |

At dt=.05 the charged sensitivity is .01985 in the last window versus the discrete estimate .02221 and bare .03453. The much stronger change on halving dt than on enlarging R warns against treating the late discrepancy as a physical instability. Even the extra post-hoc launch projection in launchscore.txt, which allows mode frequency to change with the perturbation and the fixed R494 launch to differ from the equilibrium, gives .06720 at dt=.025 in the last window. The low-frequency response is established on finite times. We have no resolved continuum period for this slow response.

## Common-speed preparation crosscheck

A separate calculation using existing R526 and R536 measurements supports a preparation effect. Changing both speeds to c and replacing x by x′=x/c maps the continuum equation back to unit speeds. The same physical launch has charged harmonics q(cr′), including momenta, at fixed central height. Their derivative at c=1 is the negative of the R536 norm-preserving width derivative minus 1.5 times the R526 amplitude derivative. Evaluate both slopes on the normalized moving/rest residual using ±.005 and scale by .02 to predict the charged-profile contribution to the common half-difference.

| Mixed peak start | Width slope | Amplitude slope | Profile contribution ppm | Inferred common ppm |
|---|---:|---:|---:|---:|
| 200 | .0026435 | .0030877 | −145.50 | −144.18 |
| 400 | .0028994 | .0031486 | −152.44 | −148.00 |

The comparison uses independent traces, with the mechanism chosen after examining the discrepancy. The coordinate transformation also changes the neutral spatial profile, kick slope and grid spacing. Their individual contributions are unknown and can cancel. The pure charged-profile term predicts −217 and −240 ppm in the two windows. An equal-speed change with matched transformed data would distinguish these terms. See common.txt.

As a diagnostic, assign half that independently estimated preparation term to each single-sector experiment. Then the predicted log half-differences at t=200 are 220.23 and 4303.66 ppm, compared to observations 221.65 and 4303.56. At 400 the predictions are 216.79 and 4300.72 versus 220.88 and 4301.07. See dual.txt. The equal assignment is post-hoc. A direct test at altered common speeds is R580. If it agrees, the two single-sector residuals still require fresh tests of their separation. At ±1% the hypothesis predicts roughly −36 and −38 ppm common corrections per experiment in the two windows.


## Replay

Run sh replay.sh in this directory with Python, NumPy and SciPy. The script reuses the stored radial traces and the R494, R503, R518, R526, R536, R545, R557 and R567 inputs. RECOMPUTE_RADIAL=1 sh replay.sh reruns the C++ radial tests using the R501 input files on cloudml3. The R567 duplicate copies fetched for the early check match the final R567 files byte for byte. All aggregate comparison quantities are reproducible from local data. The longpred.txt and frozen.txt files preserve predictions and are independent of moving observations. R578, R575 and R580 are follow-up tests and are outside the reported fit sample.
