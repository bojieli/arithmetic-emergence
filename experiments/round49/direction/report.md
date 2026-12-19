# Can a pulse carry a clock and a readable bit in different directions?

**Only motion along W on the arithmetic graph passed the joint test in this experiment.** At launch 0.4 the center traveled 134.24 sites by time 360. At least 90.5% of the internal weight remained within radius five during the test window. Both binary signs were read correctly at all 300 held-out times per sign. The shortest signed projection was 0.480 in units of the prepared tag amplitude. The two normalized rates were 0.92452 and 0.92339 against a prediction of 0.92787. This met the selected tolerance, leaving a measurable discrepancy.

Changing the direction of the same launch construction to X or the X–W diagonal left the carrier moving at 0.373 or 0.384 sites per time unit, respectively. At time 360 the internal fractions in the moving core were about 1.1 × 10⁻⁶ and 1.3 × 10⁻¹¹. Carrier motion and transport of an internal pattern are distinct observations.

## One real field and two readouts

Use coordinates x,y,w on a periodic grid and a residue r modulo five. A Y step adds x to r on the arithmetic graph. X and W shift their own coordinate only. An a by b rectangle in X and Y changes the residue by ab up to orientation. All four tests evolve the same single real field using the six steps and their inverses, at time step 0.2.

    next = 2u − previous + 0.04 [sum(neighbors) − 7u + 0.1u log(max(u²,10⁻¹⁰⁰))]

The setup uses X and W as directions of motion. The carrier is a boosted Gaussian times a nonlinear oscillator. The tag adds a small first Fourier harmonic across residues, with a signed amplitude. A negative sign differs by π in initial phase. The exact two-frame launch, directional transformation, controls and preassigned criteria are in preregistration.md and the common launch equations in ../../round47/carrier/report.md. The graph comparison holds the two starting fields fixed for the arithmetic, irregular noncommuting and connected flat graphs. A fourth test also adapts the field shape to the flat graph.

The detector tracks both X and W using circular energy moments, unwrapping crossings of the periodic seams. At y = 0 and the interpolated center, measure the carrier angle from the residue mean of u − i u'/√1.3, and the tag angle from the first Fourier coefficient of u across the residues. The two phases share the same moving center. Rate ratios divide the fitted slope by an independent rest slope for the same graph and input sign. The benchmark averages √(1−ΔX²−ΔW²) at unit intervals. The packet's energy weight includes centered velocity squared, the field term (1.1−0.1 log u²)u² and half the sum of squared differences to neighbors. Internal weight sums squared deviations of the field and centered velocity from their residue means. Both are diagnostics.

Each decoder learns only slope and intercept from the tag phase of a separate +0.01 trajectory through time 60. A sign is read from the projection of an independently launched ±0.003 tag onto the predicted phase. The sign never enters the projection normalization. Sample times share one input bit per run and are correlated.

## Prospective decisions and limitations

The 80 × 40 × 80 screen comprised 120 trajectories. During times 61–120, 15 of 36 moving configurations passed transport on both signs. Two passed all gates, both arithmetic W, at 0.2 and 0.4. The locked ranking selects one speed per graph and direction plus 0.4 in every case. Tied high-scoring W results selected 0.4. The 0.2 W result therefore has no larger-grid confirmation here.

The validation used 50 fresh trajectories on 200 × 60 × 200 grids, each with five residues. During 61–360, 10 of 21 configurations passed transport on both signs. Only the arithmetic W case passed the two additional gates. All original forecasts were transferred without refitting. A pass requires a rate error ≤0.01 and clock separation ≤0.005 plus the motion, localization, amplitude, phase continuity and decoding conditions in the protocol. The joint W pass would fail a stricter 0.001 clock-separation threshold. Fixed spacing and periodic boundaries preclude claims of continuum isotropy or indefinite stability.

The connected flat ordinary preparation transported in every larger-grid case tested. Its primary angular readout had large phase jumps. An exploratory detector used the first harmonic D and neighboring time samples to form [D(t) + (D(t+1)−D(t−1))/(2i sin 1.3)]/2. This preserves the positive-frequency component at the chosen reference frequency and suppresses its conjugate. It uses times 1–59 for calibration and 61–359 for validation. All four flat ordinary cases then passed the clock gate, while the fixed linear phase forecast still failed to recover the bit reliably. This dependence on readout limits causal claims about the arithmetic operation. Only arithmetic W passed the combined test under either readout.

## Numerical checks

The W arithmetic comparison against round 47 agreed within 2.1 × 10⁻¹² in eight time series. Exchanging X and W for the ordinary flat graph reproduced measured positions, core fractions and tag phase to 1.4 × 10⁻¹¹ or better. The original variance calculation subtracts two large terms. It can give spurious negative fractions of order 10⁻¹¹ in nearly empty cores. A secondary six-trajectory GPU replay summed squared deviations directly, changing the core fractions by at most 1.23 × 10⁻¹¹. The tiny fractions reported above use this direct computation.

For all 36 and 21 decisions see screen.md and validation.md, respectively. Per-sign fits and margins are in the corresponding JSON files. Raw columns are x period, y period, w period, graph index 0–3 in protocol order, direction index 0–2 for W/X/diagonal, speed, signed amplitude, time, X, W, energy weight, internal weight, core energy fraction, core internal fraction, carrier angle, carrier magnitude, tag angle and normalized tag magnitude.

From this directory run the following to reproduce the analysis of recorded data.

    shasum -a 256 -c preregistration.sha256
    python3 check.py
    python3 run.py screen
    python3 run.py validation
    python3 check_variance.py
    python3 summarize.py
    python3 detector.py

For new CUDA runs on the authorized cloudml GPU 0 insert python3 launch.py check before the reference comparison, python3 launch.py screen before screen analysis and python3 launch.py validation after screen analysis. The comparison itself reuses the prior GPU series that was checked against CPU reference runs. For the precision replay use python3 check_variance.py --gpu after validation. Launches use CUDA 13.1, temporary directories, double precision and C++17. The decision record is locally hashed and was shared with the coordinating agent before the screen, without an external registry.
