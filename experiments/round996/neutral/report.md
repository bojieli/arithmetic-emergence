# R996 · A free signal control for arithmetic clock drift

**The arithmetic walk gives the incoming neutral pulse its own age shift, common to all clocks at the same location. It cannot account for the large opposite odd drifts in R969.** At the coarse origin the measured free scalar gives −1.434 ppm odd drift. Moving the calibration path to the prescribed point trajectories changes this by .002 ppm. The accumulated internal-phase readout on the actual clocks gives −.304, +9.780 and −9.704 ppm for W, M and P. Direct additive leakage from the free charged wave changes those readings by less than .07 ppm.

[Protocol](protocol.md). The free test removes all clock fields while keeping the same plane injection and the complete nonlinear onsite graph at each site. Linearized controls separate multiple scattering of the incident field from production of nonlinear scalar charge. The R998 three-pulse extension tests integrated age on returned paths.

## Preparation and solver checks

The label field below is displacement u=X−1. For each opposite step pair the homogeneous mean is

    m(t,z)=−(ε/2) [F((t+z/c−τ)/d)−F((t−z/c−τ)/d)],
    F(x)=s³(10−15s+6s²),  s=clip(x+1/2,0,1),

with z measured relative to the clock origin, ε=±.008, c=.71276819. Use τ=300, d=150 for a single impulse. Apply the leading spatial cell correction to both initial displacement and velocity with exactly the original centering over the entire launch box. Bond indices at the clock are 32500 in R969 and 65000 in R990 and R985. R969 and R990 use h=.04, dt=.02. R985 uses h=.02, dt=.01. No radial derivatives act on these plane fields, so a one-dimensional evolution retains the whole bulk incoming wave, without radial edge artifacts.

[setup.py](setup.py) and [solve.cpp](solve.cpp) evolve all 125 labels in double precision by the same second-order step as the GPU runs. The force is

    (1+u) ⊙ M(2u+u²)/2,   M=L_graph/8,

or M u for the linear control. Spatial bonds act separately on each label. Computation uses 50-step overlapping tiles and the exact discrete dependence region of the retained output. Fixed endpoints are placed 1080 units from the clock for T=720 and 1430 for T=960, beyond 1.45T+16. The original box supplies the corrector even when the constant end regions are trimmed. This distance is a practical buffer for propagation. The stencil's exact discrete cone is wider. At R969 and R990 early linear pilots at radius 740 had the same center slopes through the reported precision, despite a shorter buffer. Those pilots are superseded by the larger runs.

The direct initialization audit (`validate_init.txt`) uses the frozen scripts with matter omitted and a single radial sample. All bonds match exactly, and the largest difference in displacement or dt times velocity is below 5×10⁻²¹. On a small independent random test, NumPy versus blocked solver (`validation.txt`) discrepancies through 250 steps are below 2×10⁻¹⁶.

## Observables

Record all fields at integer times and axial offsets 0, ±1, ±2, ±4, ±8, ±16 and ±h. The free center scalar m is the mean over 125 labels. Integrate it by unit-step trapezoidal quadrature. The primary rate is the least-squares slope of this integrated age over 480–680, with the ordinary time average of m separately shown. These estimates need not agree on a nonstationary window. For each observable odd and even denote half difference and half sum with respect to the launch sign. At the center in a homogeneous medium m is identically zero. The integrated impulse through 680 is

    −c ∫ [8(m(+2)−m(−2))−(m(+4)−m(−4))]/24 dt.

Its homogeneous odd value is .008 and its even value vanishes. This is an impulse diagnostic at a fixed point. The response velocity of an extended body can differ.

## Three-pulse R998 prediction

R998 uses center 65000 with h=.04, dt=.02 and τ=(240,450,660), step weights (1,−2,1) and d=120. Its corrector is recentered over the T=960 box. For the return observable use **mean integrated excess age over 880–960**, in microtime. The trajectory law is an additional clock model. Given a prescribed trajectory z(t) with dimensionless v=ż/c, evaluate

    scalar = ∫ m(t,z) dt,
    total = ∫ [(1+m(t,z)) √(1−v²) − 1] dt.

Use both trajectories of [R947](../../round947/reunion/point.py), obtained independently in a homogeneous field, and also evaluate at fixed center. The tracked paths are prescribed from that calculation, independent of the free arithmetic evolution. Free m is interpolated by a cubic spline in space. Forecast (`R998forecast.txt`) and checksums (`R998freeze.sha256`) were frozen before inspecting R998 clock results.

| Scalar sign and trajectory | Positive | Negative | Odd | Even |
|---|---:|---:|---:|---:|
| Center at rest | −5464.69 | −5498.38 | +16.84 | −5481.54 |
| Matched paths, scalar only | +15986.42 | +15944.69 | +20.87 | +15965.56 |
| Matched paths, total | +5049.84 | +5008.06 | +20.89 | +5028.95 |
| Opposite paths, total | −37844.19 | −37885.75 | +20.78 | −37864.97 |

The homogeneous predicted total is +10943.14 for either matched path. A free-wave correction this large would put both signs below R998's target. It gives very little common odd age. Over 880–960 the fitted slope of the matched total has odd part −.591 ppm and even part −17.974 ppm. Its endpoint at 960 differs from the mean, with even age +4296.57. Substituting linear interpolation changes the mean even matched age by .92 microtime. The fixed-center mean even age varies by only 13.2 microtime under symmetric averaging over offsets ±16. Impulse and field checks (`return.txt`).

As a secondary test, solve the same point ODE with the **measured free field** interpolated through 0, ±2, ±4 instead of prescribing the homogeneous point trajectories. The resulting odd x450 is 1.4934 in z/c units versus 1.5298 predicted. At 960 the odd displacement is .00198. The mean matched total is +5055.8 even, +17.8 odd. Increasing interpolation stride to 4 or 8 gives +5044 to +5063 even. This sensitivity does not remove the discrepancy relative to +10943. Trajectory estimates (`trajectory.txt`).

The negative sign-independent shift has a direct field mechanism. The neutral component of the graph force is positive to quadratic order in the nonuniform deviations. The homogeneous plane pulse would generate none, but the arithmetic corrector and subsequent dynamics split label amplitudes. On R998 a smooth full-window weighting of the even center acceleration gives −53.86×10⁻¹², with spatial contribution +30.45 and graph contribution −84.31 in the same units. The local decomposition is not an integral over the past light cone. [R1003](../../round1003/screen/report.md) tests a more direct preparation intervention and a retarded-source estimate.

## Single-impulse results

| Launch | Odd age slope ppm | Ordinary odd mean ppm | Even age slope ppm | A680 odd / even microtime | Odd impulse | Late odd k2 RMS ppm |
|---|---:|---:|---:|---:|---:|---:|
| Homogeneous | 0 | 0 | 0 | 0 / 0 | .00800000 | 0 |
| R969 | −1.4343 | −.8360 | −1.3529 | −432.18 / −361.47 | .00794563 | 1.076 |
| R990 | −1.2236 | −1.1231 | −1.3928 | +207.44 / −371.76 | .00788163 | 1.138 |
| R985 | +.4688 | +.2555 | −.4414 | +133.86 / −119.08 | .00794417 | .430 |

Full scores (`scores.txt`). k2 is the normalized complex Fourier coefficient on the last five labels with phase exp(+4πij/5), RMS across time and 25 vectors. It is a charge-channel displacement, not an age. The respective late RMS across all nonuniform label displacements is 2.249, 2.275 and .934 ppm. The linearized slope agrees with the odd slope to .00085 ppm across the three cases. The even part requires the nonlinear coupling. The odd impulse deficits are .68%, 1.48% and .70%. Changing stride to 1,4 or 8 in physical coordinates gives .007927–.007941 for R969, .007878–.007887 for R990 and .007941–.007942 for R985, rounded. At the finest local stencil ±h the estimates are .007972, .007858 and .007934.

On the prescribed homogeneous point trajectories the scalar odd slopes are −1.4320, −1.2214 and +.4683 ppm and the even slopes are −1.3876, −1.3581 and −.4322. Cross-sampling and sensitivity (`forecast.txt`). Moving from R969 to R990 changes the predicted odd slope by just +.211 ppm. The sign changes between R990 and R985 at fixed central bond. These runs simultaneously change spatial spacing, time step, the physical length per walk symbol and corrector centering. This does not measure a refinement order.

[balance.py](balance.py) compares the center's scalar second difference on integer frames with the original microscopic bond divergence minus the full mean nonlinear force, weighted in time by s³(1−s)³ over each normalized window. For R969 the whole-window odd acceleration is +17.872×10⁻¹², with bond +17.886 and graph −.012. The even acceleration is −10.655, with bond +.787 and graph −11.442. The odd signal is predominantly linear and the even signal has the sign expected from graph charge. This is a diagnostic at one site. Integer sampling aliases fast modes of the bond divergence. For R985, for example, the late odd second difference is −392.1 versus −435.9 from sampled forces in the same units. Raw balances (`balance.txt`). The directly integrated age table does not depend on this diagnostic. Switching from trapezoidal to Simpson integration of the same integer samples changes fitted rates by at most .00042 ppm and endpoint ages by .017 microtime across all four jobs (`integration.txt`). That comparison does not exclude aliasing shared by both quadratures.

## Can additive charged leakage explain R969?

Use the R969 R36 phase overlap separately calibrated against the corresponding rest record. At fixed center, or with the free fields interpolated to the measured centroid, subtract the free k2 vector from the measured clock k2 vector before forming phase increments. This tests direct readout contamination. It does not remove scattering of an incident charged component by the body. For comparison, add the free vector to the separate rest waveform. Both operations use the same tracked samples and unchanged centroids.

| R969 clock | Original tracked odd ppm | Fixed-site odd ppm | Tracked raw minus subtracted ppm | Synthetic rest plus free odd ppm |
|---|---:|---:|---:|---:|
| W | −.304 | −.229 | −.034 | −.033 |
| M | +9.780 | −.255 | +.064 | +.063 |
| P | −9.704 | −8.820 | +.035 | +.038 |

Contamination checks (`contam.txt`). The tracked even shifts change by less than .004 ppm after subtraction. M's odd overlap shift depends strongly on tracking, while P's survives fixed-site measurement. Fixed-site phases have large even errors as the clock passes, so this is a sensitivity test only. As [R991](../../round991/direction/report.md) found, internal shape and phase convention matter. A common scalar shift and simple additive leakage leave a large directional gap unexplained.

Run `sh replay.sh` on the stored free histories, or `FULL=1 sh replay.sh` for the local CPU evolutions on macOS with clang++ and Dispatch. The finite R998 predictor uses no clock trajectories. The retrospective contamination analysis additionally requires the local R969 clock histories. All reported times are coordinate times supplied by the experiment.
