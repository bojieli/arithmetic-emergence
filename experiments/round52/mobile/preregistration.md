# R52 mobile carrier, tag and clock

Prospective settings, frozen in coordination with the independent product-transport study. Prior evidence from nearest-neighbor-only propagation on unit grids found that arithmetic tags could stay near an axial carrier and failed to follow transverse motion. This experiment changes the dynamics. Its results pertain to the modified graph.

## Graph and preparation

Use the real log field on a periodic graph with p=5 internal residues. The positive Y edge advances r by x modulo 5. X and W do not change r. All six single-step neighbor differences carry coefficient κ = 0.25. Add all six differences along X^5, Y^5, W^5 and their inverses with coefficient 1. These long hops preserve r. Keep the local force −u + 0.1 u log(max(u²,10⁻¹⁰⁰)), and advance by leapfrog with dt = 0.2. Physical spacing h = 0.2. Long-hop physical length H = 1. The neutral long-wave speed is c = √1.01.

For d equal to W, X or (X+W)/√2 and physical coordinates, let q = d·(x,w), γ = (1−v²/c²)^−1/2, S = γ(t−vq/c²), R² = x²+y²+w²−q²+γ²(q−vt)². At t = 0 and −dt use

    u = exp(−0.05 R²/c²) [ f(S) + ε G(i mod 5) cos(2πr/5 + F S) ].

The real oscillator f starts at 1 with zero time derivative and solves f''=(0.1 log f²−1.3)f. The integer i labels the x microgrid site. Use the positive real normalized ground eigenvector of the period-five operator 4−2cos(2πi/5)−X−X^−1 with G(0)=1. Its eigenvalue λ sets F = √(1.3 + κλ). The physical field is real. This prepares one standing cell and a smooth traveling envelope. All subsequent motion is autonomous.

On the same grid and with the same initial conditions remove the long bonds as a short-only control. This changes the low-frequency speed to 0.1 and makes the nominal launch supercritical. It tests bond removal at fixed input. Include a connected flat control in which the Y edge changes r by one on a distant seam only, for both the identical launch and an ordinary launch with G=1, λ=0. The ordinary launch tests preparation effects. The flat seam is crossed correctly by the long Y move.

## Design

Primary grid 300 × 120 × 300 micro-sites, v=0.35 along all three directions, ε=±0.004, T=120. Run stationary ε=+0.01 to calibrate each graph and preparation. Larger arithmetic comparison 400 × 160 × 400, same launch, T=180. A timestep check repeats the primary arithmetic runs with dt=0.1. A held-out speed and amplitude check uses v=0.45 with ε=±0.002 on the primary grid. These checks use every direction. No adaptive speed selection. Report changes over matched windows before extending the horizon.

## Measurements and criteria

Follow the energy centroid in x,w and perform the paired sign contrast test from round 50 within physical radius five. The carrier phase uses the residue average of u−i u'/√1.3 at that center, y=0. Measure the complex first residue harmonic locally projected onto G over five consecutive x sites centered on the nearest x site, interpolating w. Normalize by the unsigned amplitude, using a least-squares projection on G. Use the round 50 three-time positive-frequency readout and stationary calibration for both a constant relative phase and a fitted tag/clock ratio. Select fixed offset only if the stationary phase coherence is at least 0.5. Apply the same rule to held-out speeds. The stationary field is independent of moving input and supplies the phase convention. Report both decoders.

Apply round 51 physical and bit gates, using physical coordinates throughout. In every analysis window, both signs must achieve 75% of nominal projected motion, 95% of samples with at least 70% energy inside the ball, median paired local contrast ≥0.25 of initial total and ≥0.5 of current total, ≥99% correct bit and ≥95% signed margin above 0.25. For a distinct coherent clock candidate use the round 51 gate (frequency separation ≥5%, rest and moving ratios agreeing within 0.01, stationary relative-frequency prediction centered RMS ≤0.5 radians, filtered amplitudes ≥0.25 at 95% of samples, positive slopes, maximum phase step below 2.8). Also report elapsed-rate deviations from the kinematic benchmark using actual energy centroid speed and c=√1.01 in long-bond models. No relativistic interpretation is supplied for the short-only control.

Primary readout times 61–119. On the larger grid report both 61–119 and 121–179 with identical calibration. The finite periodic boxes can have recurrences. Different phases measured on the same tag are correlated and distinct frequencies alone do not establish independent clocks or universal time dilation.
