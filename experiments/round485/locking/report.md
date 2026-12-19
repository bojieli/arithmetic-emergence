# R485 • Do unequal limiting velocities lock after mixing?

**No such locking appeared.** Weakly perturbed waves retained the imposed difference. In the strongly mixed regime the observed channels lost temporal coherence. Their fitted velocities cannot be used to establish either locking or its absence in a hypothetical low-frequency collective sector. A short-time measurement still recovers the unequal gradient coefficients even in this regime.

## Which theory and which speeds?

Take the original nonlinear 25-cell potential in the one-axis reduction of R410 and replace the identity multiplying its spatial gradient by

    C² = Π₀ + c₁²Π₁ + c₂²Π₂ .

Π selects the real pair of counter Fourier sectors of given absolute index. This matrix commutes with counter translation and preserves the complete quartic arithmetic. Unequal c changes the kinetic assumptions. In particular independent microscopic sign reversals of cell components need not remain symmetries of the gradient. The vacuum gaps .35943567 and .41562694 are unchanged.

About any smooth trajectory the tangent equation has local Hessian H(X), with terms ü = C² Δu − H(X)u apart from the uniform pin. The continuum local principal polynomial has factors ω²−cᵢ²k² at all amplitudes. Local potential interactions therefore cannot dynamically equalize the microscopic characteristics. A coupled channel can still inherit an early signal through faster fields. A single arrival time does not identify all characteristics. The global mean pin is spatially nonlocal, and a discrete integrator has its own stencil domain of dependence. I make no front-speed claim from the simulation.

The experiment tests whether the **long-wavelength, finite-frequency response** behaves as if speeds had locked. The distinction matters even in vacuum. With both c=1, the two measured group-velocity secants over spatial mode numbers 6…10 on the fine mesh are .4768 and .4252 because the masses differ. Comparing these velocities would reject a common gradient coefficient when one was actually imposed.

## Experiments

Use L=256 periodic, pinned mean X=1, fourth-order stencil and leapfrog. Start with X=1 and P in the lowest ±2 internal eigenpair with 1% random internal contamination. Spatial harmonics 1…12 have identical physical coefficients across meshes. Match initial energy exactly in each speed comparison. After age 400 inject separate tangent velocity pulses for each counter species. A single pulse superposes modes j=1,2,3,4,6,8,10. Project positions onto the same internal and spatial modes every time unit for 200. The longest wavelength is 256 and shortest 25.6. Fit a free sine and cosine per frequency. Estimate c² as the slope of

    [2 sin(ω dt / 2) / dt]² versus 4 sin²(k dx/2) [1+sin²(k dx/2)/3] / dx²

with a free intercept. The low fit uses only j≤6. The frequency search is for oscillatory modes above .04. It is insensitive to diffusive or very slow modes. The preregistered qualification requires positive slopes and all RMS residuals at most 20% relative to the measured curve. Require at least six of eight individual seeds qualified before accepting an apparent speed equality. Unqualified slopes in the raw fit files are diagnostics only.

At E/L=10⁻⁵, dx=1 and dt=.05, each setting qualifies in 8/8 seeds. Values are fits to the mean waveform.

| imposed c₁,c₂ | full c₁,c₂ | low c₁,c₂ | largest mean residual | group secants |
|---|---|---|---:|---|
| .8, 1.2 | .79655, 1.19933 | .79165, 1.19466 | .0384 | .3190, .5885 |
| 1.2, .8 | 1.19951, .80139 | 1.19796, .79214 | .0520 | .6542, .2877 |
| 1, 1 | 1.00121, 1.00349 | 1.00350, 1.01896 | .0385 | .4766, .4230 |

Vacuum reproduces all imposed c within 10⁻⁶. Halving dx from 2 to 1 at dt=.05 changes weak-bath full c by less than .00005. Halving dt from .1 to .05 at dx=2 changes it by at most .000051. The observed speed difference near .40 far exceeds these sensitivities. Total energy deviations at sampled times on the fine runs stay below .000113 relative. This verifies the finite-grid response against refinement. A fixed-duration, fixed-length study does not test asymptotic renormalization flow.

At E/L=.001 the median kinetic share in ±1 over the last five pre-probe observations reaches .321, .383 and .346 respectively, up from about .00004 initially. Yet **none of the 24 fine-mesh runs qualifies**, including the equal-speed control. Mean-curve maximum residuals are .886 to .892. At the intermediate density .0001 with imposed 1.2 and .8, the coarse full fit seems to indicate 1.030 and 1.021. Its relative residual reaches .816 and the low fit gives 1.087 and 1.532. This apparent locking fails. At .00003 only 3/8 and 1/8 qualify for the two unequal settings. With mode 6 excited separately every strongly mixed trial still fails the mode-6 coherence check, even in the first 50 units. At 10⁻⁵ all pass that test. The high-density multiplexed fit does suffer substantial cross-talk, so the separate-mode test matters.

## A short-time observable valid in mixed states

Use a normalized internal probe e in sector i, spatial profile φ = e cos(kx) or e sin(kx), and two copies of the same arbitrary background, differing only in initial velocity by ±εφ. Let Y be the difference of positions at step two divided by 2ε and define

    Rφ(k) = [2 dt − ⟨φ,Y⟩ / ⟨φ,φ⟩] / dt³ .

After the first step the position difference divided by 2ε is dt φ. The second leapfrog step therefore gives

    Rφ(k) = cᵢ² k_lattice² + ⟨φ,H(X₁)φ⟩ / ⟨φ,φ⟩
             + ε² dt² ⟨φ,∇V(φ)⟩ / ⟨φ,φ⟩ .

X₁ is the unperturbed midpoint. This is exact for the homogeneous quartic because the force is cubic. The uniform pin is orthogonal to each nonzero spatial mode. Averaging cosine and sine removes the spatial bias of the Hessian term by cos²+sin²=1. The last term is independent of k for nonaliased cos⁴ or sin⁴ sums. The difference of these averaged measurements at distinct momenta, divided by the difference in lattice momentum squared, returns cᵢ². In continuous time the analogous moment uses the third derivative of the tangent response at injection.

For seed 1 at .001 I recomputed this using nonlinear kicks with ε=.02 and .20 on both coarse and fine grids at modes 1,6,10. Across 48 coefficient comparisons the largest absolute error was 1.07×10⁻⁹ or less. A cosine-only estimate on the fine mesh gave .03171 for true .64. This tests a microscopic parameter via a controlled intervention. It assumes reset, access to both quadratures, a known time standard and sufficiently resolved measurements. It does not identify a late-time collective velocity.

## Replay

Run `sh replay.sh` in this directory for cached analysis and fresh nonlinear moment tests. Set `R485_REBUILD=1 sh replay.sh` to rebuild all 39 batches. The C++ solver uses local CPU and the Python scripts use the R408 NumPy environment. `fits.csv` records all single-seed and mean (index zero) fits. `direct.txt` gives isolated-mode checks, `moment.txt` the nonlinear impulse measurements, and `traces/` the responses and background energy diagnostics. Files use lo for .8,1.2, hi for 1.2,.8, and eq for 1,1. The final numeric fields in each filename are N, dt, probe index (4 means j=6) and age. No GPU or remote queue.
