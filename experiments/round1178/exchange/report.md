# R1178 | Can a reversible local bond dynamics produce a common limiting speed?

**Yes, for linear waves around an unstrained background when internal exchange becomes fast compared with a lattice crossing.** Each spatial bond carries its own set of 125 moving stiffnesses. Neighboring internal labels exchange these values reversibly. The labels keep oscillating, yet all branches approach the same long-wave coefficient. For equal bond means the limiting linear energy cone is sharp at the square root of that mean. The construction requires no spatial walk or prearranged order.

There are two important costs. We added a new dynamical sector and assumed a hierarchy of time scales. We also supply a conserved mean on each spatial bond. Those means determine the limiting stiffness. The calculation gives neither a preferred numerical value nor a mechanism that generates the hierarchy. At a slower exchange rate even positive stiffness can produce a parametric instability.

## What changes in the model?

Keep the 125 real fields X, same-label spatial differences and [R718 internal graph](../../round718/mixing/cell.py). Write M=D*D for its degree-four graph Laplacian divided by eight, with one oriented row per internal edge in D. On every spatial bond introduce a real label vector q and a real internal-edge vector p. For strain e=ΔX/h add the local energy

    (|q|² + |p|² + Σ_g B(q_g) e_g²)/2.

This replaces the old prescribed spring energy. Take a positive smooth B equal to the identity for q≥.1. Every calculation stays in that linear range on the background. Keep the usual kinetic term and X²·M(X²)/8 potential. The local equations for the new variables are

    q_t = Ω D* p
    p_t = −Ω D(q + B′(q) e²/2).

Products and squares inside vectors are componentwise. The field feels the divergence of B(q)e and its original internal force. The new equations are a constant skew Poisson block applied to the same energy, so the total energy is conserved. Reversing velocities and p reverses evolution. Exchange through D uses only internal neighbors already present in the field graph. The field and bonds interact reciprocally. These bonds are continuous variables, a change from [R962's](../../round962/rotor/report.md) fixed permutations of a five-value stiffness table.

At X=1, the field strain vanishes. Each bond obeys q_tt=−Ω² M q. Its mean cᵢ² over labels is conserved because D annihilates constants. All other modes oscillate because M is connected. The zero-mean contrast has a uniformly small time primitive at large Ω for bounded initial q,p. This fact replaces spatial balancing. It requires no statistical cancellation between different bonds. The field linearization decouples from perturbations of the bond variables since the background strain is zero. All dispersion and cone results below concern this linearization.

## Actual long-wave dispersion

For a periodic numerical test cell we define a branch coefficient cⱼ by ωⱼ(k)²=μⱼ+cⱼ² k²+o(k²) for the Floquet frequency continuing the rest mode of mass squared μⱼ. A massive packet's group velocity goes to zero as k goes to zero. The coefficient cⱼ measures the curvature of squared frequency. Define the gap as maxⱼ |cⱼ/c₀−1| relative to the neutral branch.

The [protocol](protocol.md) uses h=.1 and independent random bond orientations within the lowest nonzero eigenspace. The real and imaginary projections produce independent phase data, rescaled to a maximum excursion .45 per bond. The modulation frequency times h is r=Ωh√μ₁. The spatial period is only a numerical device for dispersion. No arrangement was optimized. The [original cell](model.py) and its controls share identical initial q, or identical per-bond multisets after shuffling. The disconnected column is the **fast limit** after eliminating Y edges from the exchange graph only. It retains a separate mean for each X cycle.

| Bonds | Means | Frozen gap | Shuffled frozen | Disconnected limit | r=8 | r=16 | r=32 | r=64 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | .95 | 3.933% | 3.202% | 2.456% | 555.6 ppm | 132.4 ppm | 32.72 ppm | 8.16 ppm |
| 8 | .95 | 3.290% | 1.931% | 2.096% | 258.1 ppm | 61.8 ppm | 15.30 ppm | 3.82 ppm |
| 16 | .95 | 1.697% | 1.708% | 1.118% | 183.1 ppm | 44.2 ppm | 10.96 ppm | 2.73 ppm |
| 4 | Variable | 3.983% | 3.056% | 2.949% | 540.5 ppm | 128.6 ppm | 31.76 ppm | 7.92 ppm |
| 8 | Variable | 3.718% | 2.076% | 2.294% | 268.8 ppm | 64.5 ppm | 15.97 ppm | 3.98 ppm |
| 16 | Variable | 1.642% | 1.647% | 1.074% | 201.0 ppm | 48.6 ppm | 12.06 ppm | 3.01 ppm |

Each row is one constructed sample. Variable means are independently drawn in [.8,1.1]. In the fast limit the mean spatial problem is scalar on the label index. In one dimension its common curvature coefficient is the square root of the harmonic mean of the bond means, here √.95=.9746794345 when constant. The full table (`dispersion.csv`) records errors against this target separately from errors relative to the moving neutral branch. Doubling the highest rates reduced each branch gap roughly fourfold.

The [derivation](derivation.md) uses a time-periodic corrector on each rest eigenspace. An independent integration on a four-bond cell propagated all 1,000 phase-space basis vectors for one period. Extrapolation from two small wave numbers reproduced all 125 branch coefficients (`direct.log`) within 8.7 × 10⁻⁸ in speed units.

### Does exchange work away from a single oscillator frequency?

The [32-bond control](generic.py) excites all nonconstant internal frequencies with random initial displacement and velocity. Connected and disconnected variants use the same initial stiffness and remove only inadmissible zero-mode velocities. The spatial probe combines neutral and massive displacement at wavelength 32 sites. At scaled time 8 the relative energy-norm discrepancy (`generic.csv`) against the common-mean solution is 12.74% frozen. With connected exchange for r=8,16,32,64 it falls through .944%, .449%, .223%, .111%. Halving the time step in the last case gives .1111%. With disconnected exchange it remains 5.65% at r=64. This finite-time comparison does not assign a Floquet frequency to a quasiperiodic signal.

## Why a sharp limiting energy speed also follows in one regime

Long-wave agreement alone cannot identify the fastest signal, as [R934](../../round934/front/report.md) and [R974](../../round974/lines/report.md) illustrate. Here take an infinite line, identical mean c² at each bond, uniformly bounded oscillator amplitudes, and q≥.1 throughout. Assume r tends to infinity as h goes to zero. The proof permits arbitrary spatial organization and all internal oscillator frequencies. The same bound applies to cubic lattices with the same mean on every axis.

The oscillating part of the linear field generator maps gradients into velocity. Its primitive in scaled time is O(1/r) and has square zero. A local change of variables reduces the field generator to the constant-mean generator plus an O(1/r) perturbation. The [energy estimate and lower test](derivation.md) then establish c as the sharp speed in a uniform exponential exterior energy bound with arbitrarily small speed slack. Wave packets may still have small early tails at fixed lattice spacing. The lower test concerns a bound uniform over launch scales and times. The elementary estimate for direct agreement at a fixed macroscopic observation time requires the stronger h r→∞. The proof makes no sharp-front claim for arbitrary spatial means.

## A failure at slower exchange

An exploratory [resonance test](resonance.py) uses the same connected graph and spatially constant bond vector with mean .95 and a sinusoidal contrast in the first massive eigenspace, maximum amplitude .15. At r=4√.95 the alternating spatial mode is parametrically driven. The largest one-period multiplier is 1.13183 at h=.1 (`resonance.log`) and 1.13192 at h=.01. Tightening the integration tolerances changed it by less than 3 × 10⁻⁹. The linear probe can take energy from the moving bonds even though the full nonlinear equations conserve total energy. This is a stability warning. It does not measure a faster signal.

The fast exchange model therefore supplies a sufficient mechanism under a stated hierarchy. It leaves open how the exchange rate would be selected, whether generic bond means acquire spatial isotropy, and whether appreciable strains retain the same cone when the bond oscillations react to the probe.

Run `./replay.sh` in this directory using the R408 Python environment. The summary (`summary.log`) checks all 50 dispersion rows and the archived individual branch speeds (`bands.npz`). The calculation ran on CPU.
