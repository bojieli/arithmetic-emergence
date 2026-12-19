# R1091 | Does finite local memory favor a spatial dimension?

**Two and three dimensions both kept this bit reliably.** They passed every selected equal-peak Gaussian test at the finer spacing. Four dimensions also passed at matched spatial RMS size, although its apparent success at width 70 disappeared on refinement. One dimension was boundary sensitive. Five dimensions failed every tested fixed-floor family, including 16 exploratory combinations of width and amplitude. These data reject uniqueness of d=3 for the stated test. They establish neither a universal upper dimension for memory nor a mechanism selecting dimension.

![Correct reads across dimensions](../../manuscripts/visuals/memory/memory.png)

## Protocol

We launched two opposing rotations in each of the supplied dimensions d=1…5. The bit is the sign of initial internal velocity. Energy and radial concentration alone cannot distinguish it. The [frozen protocol](protocol.md) predates GPU dispatch, with code and input hashes (`freeze.sha256`) under SHA-256 d2cc4e1f5033009dd7746642574d8180c78a95e77c4c141f33d49baab8914efd. We then added boundary and refinement controls. The 220 trajectories comprise 90 in the primary, 40 with wider domain, 64 in an exploratory width/strength sweep and 26 in final controls. Several are identical by design, e.g. width and RMS prescriptions at d=3. The numbers are deterministic trajectories, without independent statistical replicates.

The field is the original W-independent internal graph of 125 real components, with uniform unit vacuum, radial symmetry and wave speed one. In terms of X=1+u,

    u_tt = r^(1−d) ∂r[r^(d−1) ∂r u] − X M(X²)/2 − γ u_t .

Products are pointwise. M is the [R649](../../round649/formation/run.py) graph matrix. The linear control replaces X M(X²)/2 by Mu. The [solver](evolve.cu) uses cell-centered flux differences at faces ih with shell weights proportional to ((i+1)^d−i^d)/d. Flux vanishes at the origin and outer face. Damping γ=.5 max(0,2r/R−1)³ acts in the exterior half of the domain. Time stepping is centered leapfrog, with centered damping and centered velocities at the readout. Samples occur every 100 units to 40,000. This finite-volume scheme differs from R654's fourth-order three-dimensional radial transformation.

The selected complex vector Y is the normalized rotating polarization reconstructed from the no-noise R649 Gaussian. It obeys MY=m²Y, m=.41562693777745, with mean |Y|²=1 and internal central frequency 2. For sign b=±1 the real launch is

    u = A exp(−r²/(2W²)) [Re Y + Re n],
    u_t = m A exp(−r²/(2W²)) [b Im Y + Im n].

Here n is the same draw for all rows, with independent real and imaginary normal components of standard deviation .001. A=.0092081510, W=70 give initial d=3 energy 14.00265 including the sphere factor, close to the noise-free target 14. [R654](../../round654/formation/report.md) documents prior retention for this selected launch type in d=3. We also tested an independent complex Gaussian polarization in the same five-dimensional mode space, normalized to unit mean square. The width 50 family keeps A fixed. Equal spatial RMS size uses W=70√(3/d) because the squared Gaussian has mean r²=dW²/2. A separate normalization fixes the integrated squared phase-space norm in units of the gap length by multiplying A by (√π m W)^((3−d)/2). This equalizes the ideal integrated launch norm before perturbation, without equalizing nonlinear energy.

At r=10, average each field from the two adjacent shell centers. For each x,y take the z Fourier coefficient q of u and p of u_t using exp(−4πiz/5)/5. Read

    J = −4 mean_xy Im(conjugate(q) p)/m.

The reference J₀=A² exp(−100/70²)=8.3077174×10⁻⁵ is the unperturbed positive width-70 launch. A read is correct if bJ>.1J₀, opposite if bJ<−.1J₀ and erased otherwise. Passing requires at least 96 of 101 correct reads per sign in t=30,000…40,000 and zero opposites. This local decoder uses internal field and velocity measurements at the same point. It uses no inferred spatial metric, integration volume or phase tracking. The choice of radial location, internal coordinate, sampling time, calibration and signal floor are supplied. This is a finite margin test. It cannot establish bit loss in arbitrarily precise global measurements.

## Results and controls

| Preparation | Outer radius | h | dt | Dimensions passing |
|---|---:|---:|---:|---|
| W70 primary | 800 | 2 | .1 | 1,2,3,4 |
| W70 space only | 800 | 1 | .1 | 1,2,3,4 |
| W70 time only | 800 | 2 | .05 | 1,2,3,4 |
| W70 wider | 1600 | 2 | .1 | 1,2,3,4 |
| W70 larger | 3200 | 2 | .1 | 2,3,4 |
| W70 refined, d=2…5 | 3200 | .5 | .05 | 2,3 |
| W50 refined, d=2…5 | 3200 | .5 | .05 | 2,3 |
| Equal RMS refined, d=2…5 | 3200 | .5 | .05 | 2,3,4 |
| Random polarization | 800 | 2 | .1 | 1,2,3,4 |
| Matched total norm | 800 | 2 | .1 | 3 |
| Linear control | 800 or 3200 | 2 | .1 | none |

The primary (`summary.txt`) main comparison admits every read for d=1 through 4, against none at 5. Initial current ratios are within .00016 of one. But R3200 (`extra/summary.txt`) changes the d=1 result. The inner mean X falls nearly to zero. With the sponge removed and R=44000, outside the continuum causal horizon at the detector for the entire experiment, both signs (`final/scores.csv`) yield zero correct late reads, all erasures. The total discrete energy stays within .0072% of launch at the sampled times. Retained energy within radius 100 drops to about one millionth of launch. The smaller box substantially modified the long-wavelength scalar response.

The refined comparison (`fine/summary.txt`) shows a second failure. At R3200 and W70 in d=4 the median bJ/J₀ drops from 15.4 at h=2 to .00106–.00128 at h=.5 with the time step halved. The energy fraction inside radius 100 drops from .483 to .0032. In the positive run the fine current at t=2000 is still about 349 reference units, then falls below threshold near 10,000. The coarse signal survives. This precludes treating the coarse W70 outcome as resolved. With W=60.62 from matching RMS size, d=4 instead gives 101 correct late reads per sign at both resolutions, fine median 3.87–3.89 and energy fraction .862. These are isolated outcomes. We have no proof of continuum convergence or survival beyond the window.

In d=2 and 3, W70 at h=.5 gives median bJ/J₀ about 4.07 and 16.87 respectively, with E100 fractions .839 and .808. At W50 their medians are 1.73 and .97. A ranking by signal magnitude reverses. Both pass both widths at all tested absolute floors. The exploratory sweep (`sweep/summary.txt`) at R1600, h=2 and dt=.1 gave four of sixteen passes at d=4 and none at d=5, spanning W=60,80,90,100 and amplitude factors .75,1,1.25,1.5. No refined d=5 success is claimed or suggested. The d=4 sweep is sensitive enough to grid choice that pass counts alone should carry little weight.

Only d=3 passed the integrated norm test. At d=4 and 5 the initial currents were already .0194 and .000376 times reference, too small to write at the common floor. At d=1 and 2 initial ratios were about 2659 and 52. These launches entered a strongly nonlinear regime, with many opposite signs at d=2. The apparent selection therefore depends on the supplied resource convention. Floor sensitivity (`levels.txt`) lists passing dimensions for fixed .1, low .01, high .5, sign only, and .1 of each launch. Without the floor, even the linear R3200 reference passes in all dimensions. This distinction matters because phase information in a dispersing signal can remain formally available after reliable finite-margin readout fails.

## Independent check and reproduction

For the noise-free free Gaussian use a continuum radial Fourier integral over u=kW with normalized weight u^(d−1) exp(−u²/2), angular factor ₀F₁(d/2,−(10u/W)²/4), and frequency ω²=m²+(u/W)². Let a and b be the angular-weighted averages of cos(ωt) and m sin(ωt)/ω. The current ratio is (a²−b a′/m) exp(100/W²). [Numerical quadrature](verify.py) versus the noisy free simulation gives maximum absolute error .00031 at R3200 across dimensions and times, versus .0721 at R800. The discrepancy in d=3 late median at R800 is .01563 versus .00020005 predicted. At R3200 the measured median is .00020019. This supports the enlarged free control. It cannot justify arbitrary nonlinear boundary conditions.

Run `bash replay.sh` in this directory for checks and summaries. The archived lane files contain mode, dimension, sign, time, J, local normalized quadratic amplitude, mean deviation, total energy and E100. Energy omits sphere area, is computed every 1000 units and is zero-filled in intervening rows. [setup.py](setup.py) regenerates inputs and lane plans. On an allocated CUDA host compile evolve.cu with nvcc -O3 -std=c++17 -arch=native and redirect each plan into the resulting executable with inputs.bin in the working directory. Use plan0…3 for the primary, large0…3 for [R3200](extension.md), vary0…3 for the [sweep](sweep.md). Use [refine.cu](refine.cu) with last0…3 for the [boundary check](final.md) and check0…3 for the [fine controls](fine.md). The archived dispatch scripts target the original four GPU lanes in an empty temporary directory. No rerun is needed for scoring. [Figure source](../../manuscripts/visuals/memory/draw.py).
