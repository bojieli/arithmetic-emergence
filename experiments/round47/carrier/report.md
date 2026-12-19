# The clocks disagree even in larger boxes

On a graph with 160 by 160 transverse sites, 961 axial positions and five residues, the launched pulse travels about 179 sites in 480 time units. The energy centroid implies a relativistic rate of 0.927916. The carrier reads 0.924528 and its internal tag reads 0.923427 relative to their respective rest readings. Doubling the axial length from 481 to 961 changes the difference between the clocks by less than two parts per million. The tag centroid shifts substantially. These two measurements test different properties of the pulse.

## Shared dynamics

We evolve the real scalar from round 43 in double precision. A site has coordinates (x,y,w,r) with periods (m,m,n,5). X and W move one step in x and w respectively. Y moves one in y and adds x to the residue. Use all three steps and their inverses. Every 0.2 units of time apply

    next = 2u − previous + 0.04 [sum(neighbors) − 7u + 0.1u log(max(u²,10⁻¹⁰⁰))].

With B = 2π/5, b = √(0.01 + B²/4), F = √(1.1 + 2b), R² = x² + y², γ = 1/√(1 − v²), W = γ(w − vt) and S = γ(t − vw), the two starting slices at t = −0.2 and 0 use

    u = exp[−0.05(R² + W²)] f(S) + ε exp[−(bR² + 0.1W²)/2] cos(Br + FS − Bxy/2).

The launch oscillator obeys f'' = (0.1 log f² − 1.3)f, f(0)=1, f'(0)=0. We set ε = 0.01 for the box sweep. The dynamics evolves all residues with no imposed carrier motion or independent tag forcing.

The axial center X is the unwrapped argument of the first spatial Fourier moment of the energy weight, converted to sites. That weight sums the centered velocity squared, (1.1 − 0.1 log u²)u² and half the sum of squared differences to all six neighbors. The tag weight is the sum over residues of squared deviations of both u and centered velocity from their residue means. Its core share is the fraction inside a ball of radius five around (0,0,X). Neither weight is assumed conserved.

At unit intervals we use cubic interpolation on the axis at X. The carrier phase comes from the residue mean of u − i u'/√1.3. The tag phase comes from the first Fourier coefficient over residues. Unwrap each angle, fit a straight line against time and divide the slope by the corresponding rest slope in the same box and window. The prediction P averages √(1 − ΔX²) for consecutive samples with benchmark wave speed one. For highly dispersed fields this centroid and the clock sampled at it can lose their interpretation as one moving observer.

## Changing one dimension at a time

| m | n | Launch | End time | P | Carrier | Tag | Minimum moving tag core |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 121 | .4 | 120 | .927828 | .924954 | .924155 | .9634 |
| 80 | 121 | .4 | 120 | .927830 | .924944 | .924044 | .9636 |
| 80 | 481 | .4 | 120 | .927834 | .924949 | .924050 | .9636 |
| 160 | 481 | .4 | 120 | .927834 | .924949 | .924050 | .9636 |
| 160 | 481 | .4 | 240 | .927851 | .924658 | .923576 | .9320 |
| 160 | 241 | .4 | 480 | .927881 | .924494 | .923392 | .8683 |
| 160 | 481 | .4 | 480 | .927901 | .924515 | .923414 | .8688 |
| 160 | 961 | .4 | 480 | .927916 | .924528 | .923427 | .8688 |
| 160 | 481 | .5 | 240 | .897544 | .892363 | .889635 | .8241 |
| 160 | 481 | .6 | 240 | .888538 | .887324 | .878833 | .1302 |

At launch .4 and T = 480 the maximum tag centroid gap grows from 1.27 to 4.96 to 7.66 sites as n increases from 241 to 481 to 961 at m = 160. A small remote fraction can have a large effect on the circular centroid. At launch .6 and T = 240 the local tag amplitude reaches only 0.00374 of the initial amplitude at its minimum. The last row is a failure diagnostic. A phase measured close to zero amplitude cannot establish a precise clock law.

Varying the box keeps the lattice spacing, time step and launch fixed. This tests sensitivity to period and tracking conventions. It leaves spatial and temporal discretization errors unresolved. Since signals can travel up to one edge per tick, even the widest box does not guarantee causal isolation for this entire experiment.

The largest transverse check used 320² × 481 × 5 = 246,272,000 real sites, evolved for 2,400 steps. At launch .4, doubling m from 160 to 320 with n = 481 changed the two T = 480 rate ratios by less than 3 × 10⁻⁹ each. The smallest *stationary* core share had already fallen to 0.482 in this window. The rates describe local phase measurements even when the rest reference is spreading.

## A distinguishable tag

Does a falling core share mean the original information has disappeared? We extended the experiment to T = 720 and changed the tag amplitude to 0.001, 0.003, 0.01 and 0.03. In the 80² × 481 box, with ε = 0.01 the core share first fell below half at t = 467 at rest and t = 654 moving at launch .4. During t = 661–720, the moving packet's average core and exterior weights were 0.936 and 1.711 times the *initial total* tag weight. At rest those values were 6.42 and 11.38. At launch .4 the average core weight in this late interval remained between 0.93 and 0.95 times the initial total across all four amplitudes. The growing exterior can lower the share even when the core signal remains strong. The tag weight can grow because the nonlinear dynamics couples components and this quadratic diagnostic has no conservation law here.

We then used the sign of ε as one binary label. For each speed and box separately, fit a straight line to unwrapped internal phase from times 0–120 of an independent +0.01 reference. Freeze the slope and intercept. In separate launches at +0.003 and −0.003, take the real projection of the measured complex first harmonic on that predicted phase at times 121–720. Positive projections decode as plus and negative as minus. The field readout divides by the magnitude of ε so it retains the sign. The energy centroid uses the full field and has no sign input.

| Box | Launch | Correct plus readings | Correct minus readings | First error |
|---|---:|---:|---:|---:|
| 40² × 241 | 0 | 590/600 | 590/600 | 647 |
| 40² × 241 | .4 | 600/600 | 600/600 | none |
| 40² × 241 | .6 | 489/600 | 488/600 | 215 |
| 80² × 481 | 0 | 590/600 | 590/600 | 647 |
| 80² × 481 | .4 | 600/600 | 600/600 | none |
| 80² × 481 | .6 | 290/600 | 290/600 | 151 |

At launch .4 the smallest signed projection across both boxes was 0.682 in units of the nominal initial amplitude. The sign therefore remained readable even when less than half the nonuniform weight lay inside the core. At .6 a different decoder with access to the simultaneous +0.01 reference got both signs right throughout. Its minimum signed projection in the larger box was just 0.0037. Failure of a fixed phase forecast does not prove that the sign has been erased.

There is one bit per initial state. The 600 time samples reuse that bit and are strongly correlated. The protocol supplies the launch time, launch class, reference calibration and an energy tracker with access to the entire box. These tests establish recoverability for this preparation. They do not measure an information transmission rate or guarantee localized particle identity.

## Reproduction

Use this directory as the working directory. Local analysis needs Python 3 and the existing round43/sameobject/results.json for CPU comparisons. The run.py analysis compares both clock ratios, speed and minimum core fraction with the CPU calculation at m = 20 and 30, n = 121, v = .4, T = 120. Differences were below 1.1 × 10⁻¹³ for all four quantities. The large and baseline runs agree sample for sample where their input parameters overlap. Raw records list m, n, launch v, time, energy center, signed tag center offset, energy weight, core share, carrier angle and amplitude, tag angle and amplitude, and total tag weight.

    python3 run.py
    python3 analyze_amp.py
    python3 analyze_bit.py

The three summaries are results.json, amplitude.json and binary.json. In binary.json the predictive field holds the frozen linear forecast. The windows field uses simultaneous full-reference phase. The optional robust count means normalized signed projection above 0.1, a descriptive threshold.

To rerun all 61 trajectories with the same SSH alias and authorized GPU 0, use the following loop. The remote launch compiles carrier.cu with CUDA 13.1, C++17, native GPU architecture and -O3. It creates a unique temporary directory, removes its own temporary program and source on exit, and streams observations back to local files. The CUDA runtime exposed one device. Exact final digits can depend on hardware and compiler.

    for sweep in baseline fast large amp1 amp3 amp10 amp30 bit10 bit3 bit-3
    do
        python3 launch.py "$sweep" || break
    done

