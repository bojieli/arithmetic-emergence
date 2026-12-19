# R1208 | Nonlinear preparation from local spatial derivatives

Keep the original rigid stationary calibration of R1206. At each point of the moving launch slice s=γx, t′=−γvx/B, use only F(s) and its first three spatial derivatives, the center coordinate, graph mass, graph force, v and B. Evolve each five-component site independently under uₜₜ=−f(1+u). Differentiate this site ODE with respect to s at fixed t′ through order three. Then solve

    ηₜₜ = −f′(1+u)η+B uₛₛ

with zero correction and initial derivative. Take its first spatial derivative with its own zero data. Launch u+η and γ(∂t′−v∂s)(u+η) on the tilted slice. Initialize the edges with y=p=0. This uses an internal integration per point, no spatial evolution or rest histories outside that point. The five-site oscillator already couples graph labels and allows a changing mean. It is more information than a linear carrier rotation. Controls are site-only u, and the linearized site plus derivative correction which must reduce to R1206 tilt2. No parameter adjustment.

The omitted derivative terms begin at fourth order in inverse width for bounded time on bounded domains. Expect this local correction to improve over R1206 tilt2 at W=18 and 24, especially for the heavy clock, and at 4A,W=12. At W=8 the derivative expansion may be inaccurate. At A/64 the nonlinear and linear local corrections should agree. Test all three against the R1206 original controls. Report any failures and 500 ppm status for both clocks and the signed common-interval rate gap.

Use R1206 equations, grids and diagnostics, K=1,2 in separate exact five-cycle evolutions. T=60, h=1/8 and 1/16 for A=.009208151015845567, W=8,12,18,24. W=12 also uses 4A and A/64. Use h=1/32 at A,W=12. Query at nominal path every .125 and score every interval of proper duration ≥20. Test site integration convergence by halving its step and comparing a linear site run to the archived R1206 data, and check the lab timestep and edge sensitivity. No spatial detector tracking. The ODE and trajectory are assumed known.
