# R697 · Passive response to a detached vacuum wave

**A neutral incident wave yields late centroid speeds within .1% of the point prediction on both prepared clocks.** Two forming profiles miss by about 3%. Applying the same centroid measurement to a unit boost of the evolving profiles predicts most of that discrepancy. The fitted translation speeds are within .3% of unity on all four preparations.

## Experiment

The control input is an incident neutral solution of the same unforced wave equation as the vacuum. No force is applied directly to the core. All internal components receive an identical field. There is no calibration to object energy, charge or size. Compare the two 25-component [R466](../../round466/native/report.md) native clocks A and B with the selected and random66514 125-component forming preparations from [R686](../../round686/charge/report.md). This is an infinitesimal experiment in canonical smooth 3+1 orig. It assumes a prepared object, controlled vacuum wave and laboratory time, direction and spatial probes.

Use p(t) of unit integral with shape (315/256w)(1−x²)⁴ for |x|<1, x=(t−260−w)/w, zero elsewhere. Take w=50 as primary, w=100 as the wider control. With μ=z/r use incident field ε μ b(r,t),

    b=−(3r/4)∫₋₁¹ (1−u²) p(t+ru) du,
    −mean_sphere ∂z(μ b)= [1/(2r)]∫ₜ₋ᵣᵗ⁺ʳ p(s) ds ≡ g.

The wave equation follows by differentiating and integrating by parts in u. Equivalently superpose plane waves integrated in time with a dipole weight. At the origin the z gradient is −εp. At launch the input vanishes through r=260. Its integrated gradient is −ε at every sampled radius. It has left all primary apertures by t=560, or t=660 for the wider control at the outermost aperture. An object modeled by point acceleration −∇ρ at unit vacuum amplitude acquires velocity +ε. A stationary spatial source has the same integrated force per unit charge for arbitrary size. Time-dependent sources can retain a dependence on pulse width.

The expression for b used here has a 1/r tail at large radius. A globally compact Cauchy preparation can multiply both the field and its time derivative by a smooth cutoff equal to one through r=1100 and zero beyond 1200. This leaves the continuum data in the entire past domain of the measurements unchanged. A compact finite pulse also has later compensation. All results concern the first impulse through 820, without a claim of permanent velocity at infinity.

## Field evolution and measurements

Write X=X₀+εμ(Y+b)+O(ε²), X₀ the unperturbed evolving orig solution, and set Y=Y_t=0 at launch. With U(X) the original quartic potential and F its field gradient using internal averaging, the linearized equation is

    Y_tt = Y_rr + 2Y_r/r − 2Y/r² − F′(X₀)(Y+b).

The graph force is X times the sum of four directed differences of X² divided by 16. The derivative is evaluated on all internal components. This dipole equation is exact at first order by spherical symmetry. It assumes neither rigid translation nor a relation between scalar charge and rest energy. The code advances r(X₀−1) and rY by fourth-order radial differences and leapfrog. The former extends oddly through zero and the latter evenly with value zero at the origin. The exterior is held fixed near r=1140, outside the tested continuum domain of dependence. It differs from the sponge used on the long R686 evolutions.

The primary position is the z centroid of internal variance, the average of (X−mean X)². Use the smooth R694 aperture χ. Define the centered fields x=X₀−mean X₀ and y=Y−mean Y where the means are over the internal cell. To first order the position per unit ε is

    Z=(2/3)∫χ r⟨xy⟩d³x / ∫χ⟨x²⟩d³x.

Fit an ordinary linear slope on t=640…820 at .5 spacing. For an independent diagnostic, project y at each time by least squares onto −Zfit x_r − Vfit r x_t under the same aperture. A rigid infinitesimal translation and boost about the measurement time give this profile by [R694](../../round694/boost/report.md). The measured centroid uses no such model. Compare the slope of Zfit, mean Vfit and fractional L² residual. A separate zero-drive boost control uses δX(0)=−z X₀,t and δX_t(0)=−μ(X₀,r+rX₀,tt) with the acceleration taken from the evolution. A launch with neither boost nor drive has exactly zero first variation.

For the momentum budget define Ψ=X−εμ b. Use the kinetic stress of Ψ and the full U(X) in its scalar pressure term. Under this split the force per volume on Ψ is −⟨F(X)⟩ ε ∂z(μ b). The known incident momentum and the incident kinetic cross terms are omitted. This is a specified separation of the incident wave from the system, with no free coefficient. Define the momentum and outward stress flux per ε, wχ=−χ′, P=X₀,t and G=X₀,r,

    J=−∫χ⟨P(Y_r+2Y/r)+Y_t G⟩d³x/3,
    H=∫wχ⟨G(Y_r+2Y/r)+P Y_t−F(X₀)(Y+b)⟩d³x/3,
    dJ/dt=∫χ g⟨F(X₀)⟩d³x−H.

Only the last line's source term is predicted from the unforced history alone. Its integral is the impulse. Neither the measured J nor the independently integrated H uses that force prediction to advance a trajectory. Trapezoidal integration tests the balance at all times. A finite aperture can gain momentum through its shell even when the incident force has ceased.

## Results

For the primary wave and R120, h=1 and dt=.03125, the clock recoil tracks the point prediction to .1% in the raw centroid. The forming configurations move appreciably less by this definition. All slopes, velocity averages and RMS residuals use t=640…820. No adjustment for the observed passive velocities was applied.

| Preparation | Slope 400–560 | Primary slope | Slope of Zfit | Mean Vfit | RMS shape error |
|---|---:|---:|---:|---:|---:|
| A | 1.00066 | 1.00033 | .99960 | 1.00042 | .167% |
| B | 1.00056 | .99908 | 1.00002 | .99979 | .167% |
| Selected | .86220 | .96708 | 1.00282 | 1.00273 | .096% |
| Random | .85835 | .96818 | 1.00176 | 1.00263 | .109% |

The shape error is the RMS of the relative norm of the fitted field residual at each time. It is dominated in the denominator by the total translation, so small values need not imply an equally precise velocity. The first slope can include the passing field in the outer aperture. The centroid's internal variance cancels a common additive field exactly.

| Preparation | Source impulse | Integrated H | J(820) | J(820)−J(640) | Worst budget discrepancy / mean E |
|---|---:|---:|---:|---:|---:|
| A | 18.25423 | .07443 | 18.17896 | −.00046 | 46 ppm |
| B | 11.41376 | .02908 | 11.38465 | +.000003 | 9 ppm |
| Selected | 12.26375 | −.82726 | 13.08929 | +.31982 | 140 ppm |
| Random | 12.25793 | −.81968 | 13.07584 | +.32114 | 144 ppm |

The clock impulses track their time-mean active sources 18.25418 and 11.41376. For the forming objects mean sources 12.42551 and 12.41710 over the full 820 differ from the pulse-weighted measurements. Even late, when the drive has vanished, momentum enters R120. For selected the ingress during 640–820 changes from 1.446 to .0294 when the aperture moves from 80 to 160. At R80 the late B centroid slope is .98235 and at R160 it is .99927. The same change in aperture moves the fitted B translation slope from 1.00027 to 1.00003.

### Controls

* At h=1 dt=.0625 the unforced boost returns R120 fitted translation slopes within .000084 of one on all four profiles. Its raw centroid slopes are 1.00001, .99983, 1.02782 and 1.03446. This rules out treating the raw centroid as an exact velocity meter, even for a known boost. The zero-input control leaves the dipole identically zero.
* At h=1 halving dt from .0625 to .03125 changes the primary slopes by at most .00017. At fixed dt=.0625 the h=2 to h=1 change reaches .00049 for A and stays under .000020 for the others. On A and B a further halving of h at dt=.03125 gives slopes 1.00036 and .99908. The A and B momentum budget discrepancies there are 17 and 9 ppm. For selected and random the budget discrepancy falls approximately fourfold with each timestep halving on these meshes.
* At h=2 dt=.125 changing w from 50 to 100 moves the two raw clock slopes by under .00044. The forming slopes move from .96777 and .96896 to .95743 and .95850. The centroid of the driving impulse also moved later by 50 in this comparison. A simultaneous change in arrival time and duration does not isolate the effect of frequency.

### Predicting the apparent velocity bias

This diagnostic was added after seeing the baseline slopes. For a rigid unit kick centered at t*=310, the simple expected trajectory is t−t*. The variance centroid of that trajectory through a fixed aperture has its own prediction. Set

    D=∫χ⟨x²⟩,  M=−(2/3)∫χ r⟨x x_r⟩,  N=−(2/3)∫χ r²⟨x x_t⟩,
    Zpred=[M(t−t*)+N]/D.

D, M and N use the unforced orbit alone. The M term accounts for truncating a translating object. The N term captures relativity of simultaneity in a changing profile. The last column below estimates speed and a position intercept by fitting the measured Z to v Zpred + c M/D. This is a diagnostic conditional on translational motion, independent of the direct shape fit.

| R120 | Predicted raw slope for v=1 | Measured raw slope | Fit v |
|---|---:|---:|---:|
| A | .999997 | 1.000332 | 1.000335 |
| B | .999758 | .999079 | .999321 |
| Selected | .964274 | .967081 | 1.002729 |
| Random | .966482 | .968176 | 1.001428 |

Most of the 3% shift in the forming profiles is predicted even for unit velocity. The sign reverses in the unforced boost control because the effective kick time changes from 310 to zero. Predicted raw slopes there are 1.02774 and 1.03436. This is a reason to avoid reading a raw centroid discrepancy as a composition dependence of passive mass. A few parts per thousand remain in multiple fitted velocities. Those residuals can contain physical distortions, pulse history, outgoing radiation and variation of the fitting aperture. This pilot does not bound a universal equivalence principle violation, establish the behavior of a separately forced microscopic graph or address nonlinear recoil.

## Replay

Run `sh replay.sh` in this directory with clang++ and the local round408 clocks Python environment. The CPU calculation uses the archived R466 native profiles and R686 sel.bin and rnd.bin launch coefficients. results.txt contains the full aperture and mesh table. Halfwidth −1 is the unforced boost and zero the null test. The intermediate archives in a full replay total about 11 MiB and can be regenerated. The trailing fields of those arrays are the translation, boost, fractional shape residual, M and N. In results.txt ZcorrectedSlope refers to fitting the slope of (DZ−N)/M assuming unit coefficient on the boost time tilt. The joint fit v_cenFit also estimates that coefficient by tying it to the velocity. Those auxiliary corrected quantities are intended for the impulse and unit boost cases.
The four h=1 dt=.03125 primary archives are retained alongside all 90 summary rows. Full replay regenerates every auxiliary archive.
