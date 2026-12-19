# How much does wave feedback change the fast exchange limit?

At amplitude .2 the full trajectory followed the strain-dependent prediction at least 54 times more closely than the constant-stiffness prediction at the highest exchange rate. The time step control confirmed this separation. The difference matters because constant stiffness was the basis for the common linear speed.

The [protocol](protocol.md) compares the same field initial data under three evolutions on 32 spatial sites and 125 labels. For each physical bond write e for its vector of first spatial differences divided by h and P for subtraction of the label mean. Holding e fixed, the bond equation q″=−Ω²M(q+e²/2) oscillates about q*=.95−P(e²)/2. This predicts a specific replacement for q in the field equation. The second control simply fixes q=.95. The measured error is the maximum over 200 samples to T=2 of the Euclidean norm of displacement and velocity differences divided by the initial displacement norm. Velocities use simulation time units.

## Matched time steps

| Initial q | Ωh=8 | 16 | 32 | 64 | 128 | Constant at 128 |
|---|---:|---:|---:|---:|---:|---:|
| Equilibrium | .000133 | .0000325 | .00000807 | .00000200 | .000000501 | .06267 |
| Seed 1181 | .02497 | .00980 | .00479 | .00220 | .001081 | .06275 |
| Seed 1182 | .02593 | .01027 | .00500 | .00231 | .001148 | .06275 |

The original runs (`results.log`) used dt=.01/(Ωh) in the full system and .0025 in both controls. They met both error ratio forecasts, but error for equilibrium data at 128 fell from .00000748 to .00000194 on halving steps. The comparison was sensitive to control integration error. In a second calculation (`matched.log`) all three evolutions used the full step size. Halving it at 128 changed .0000005010 to .0000005011 and the two random errors to .001101 and .001162. The random cases retain rapid velocity oscillations. The maximum sampled relative energy error across all full runs was .001003 or less. Among repeated cases at 128 it fell from .000786 to .000214. The mean drift stayed below 1.1 × 10⁻¹⁴ and the minimum q exceeded .748.

Doubling amplitude from .01 to .02 multiplied the fractional difference between the effective and constant controls by 4.00057. The strain-dependent correction is cubic in field gradients. Even arbitrarily rapid exchange leaves this correction at fixed amplitude. This test keeps h=.1 and a fixed observation time. It measures trajectory agreement, with no direct front measurement.

Run `sh run.sh && sh matched.sh && python3 score.py` here. The scores (`score.log`) use the same criteria on both comparisons. Columns in both archives are amplitude, Ωh, seed (zero for equilibrium), refinement factor, full versus effective, full versus constant, effective versus constant, minimum q, maximum mean drift, and maximum sampled relative energy errors for full and effective systems.
