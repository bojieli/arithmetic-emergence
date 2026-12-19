# R593 — W-dependent probes of periodic cores

**Linear response around matter distinguishes the R587 comparator. The radial stability tests give the same qualitative result for both models.** In the mixed core at ω=.394591845 a counter-neutral W perturbation produces a counter-2 displacement of .03436 times the input after one period under the native rule and .19244 under the comparator. In vacuum both give zero. A local sign difference survives step and mesh checks.

## Why the split occurs

Let B denote a W-uniform core, P the average over the five central counter labels z and gₖ=(2−2 cos(2πk/5))/8. In the full 625-field problem each W momentum k=0, ±1, ±2 has 125 remaining components. Opposite k give identical real equations. Relative to the common k=0 potential Hessian, the native block adds gₖ B². The comparator-minus-native Hessian is

    (g₂ₖ−gₖ) B (I−P) B.

B acts by multiplication. The other diagonal term K(B²)/2 is common. The k=0 equations coincide exactly. The identity holds on any evolving W-uniform background.

Launch δX=exp(−r²/450) cos(2πkw/5) uniform in x,y,z with zero velocity. In vacuum the two dispersions coincide for this input. At k=1 the comparator-minus-native acceleration at r=0 and x=y=z=w=0 is −√5 B(B−PB)/8. On the archived profiles this gives −.06092 mixed and −.06439 pure at .394591845. It vanishes in vacuum. This immediate response requires no periodicity assumption. It requires coordinated preparation across labels.

## Finite-time conversion

Reconstruct the four time harmonics of [R466](../../round466/native) and [R486](../../round486/mixed). The t=0 field and velocity match the exports to 10⁻¹¹. Freeze the resulting periodic functions and evolve radial perturbations. At one period 2π/ω measure the spatial and internal L² norm of the z=±2 displacement divided by initial displacement norm. The supplementary local readout is (2/5)Σ_z cos(4πz/5)δX_z at x=y=w=0, r=1. Rows at .39459 use 400 time steps per period, .407 uses 100. All have h=1 and R=140.

| Core | W k | Norm native | Norm comparator | Local native | Local comparator |
|---|---:|---:|---:|---:|---:|
| mixed .39459 | 1 | .03436 | .19244 | −.00834 | .31485 |
| pure .39459 | 1 | .03638 | .18621 | −.01689 | .36951 |
| mixed .39459 | 2 | .01086 | .09840 | .01191 | .11112 |
| pure .39459 | 2 | .01523 | .09340 | .01896 | .17182 |
| mixed .407 | 1 | .01381 | .10400 | −.00016 | .07188 |
| pure .407 | 1 | .01405 | .10238 | −.00033 | .08194 |

At mixed .39459 k=1 the h=1 norm pair is .03416/.19290 at 100 steps, .03432/.19253 at 200 and .03436/.19244 at 400. At 200 steps h=.5 changes each by less than 1.1×10⁻⁷. Its local probe at r=.5 has the same signs. Near-zero .407 signs are unresolved. Vacuum and k=0 checks pass. See values (`neutral.csv`) and local probes (`local.txt`).

## Stability

Evolve rδX with fourth-order radial differences, an odd origin extension, centered leapfrog and cubic damping over the outer 28 units. Independent Gaussian displacement and velocity coefficients in each component share the radial envelope. Sample √∫(δX²+4δP²) every period. This positive diagnostic is distinct from conserved energy. Across tested W-breaking seeds, both frequencies, h=.5 or 1, R=140 or 220 and 100–400 steps per period, the sampled gain remained below **1.279**. Initial trials used 160 periods. At .39459 a second seed ran 640 periods (t=10191), h=1, R=140 and 200 steps. The first seed also ran 320 periods at 400 steps.

| 640 periods | Final gain native / comparator | Second-half log slope ×10⁶ native / comparator |
|---|---:|---:|
| mixed k=1 | 1.099 / 1.123 | +.29 / −2.55 |
| mixed k=2 | 1.193 / 1.110 | −.61 / −1.23 |
| pure k=1 | 1.092 / 1.161 | −.58 / −3.22 |
| pure k=2 | 1.194 / 1.071 | −.47 / −1.58 |

A positive control in the common pure k=0 block grows. At 100, 200, 400 and 800 steps per period the second-half slopes through period 320 are .002960, .001473, .000964 and .000978. Coarse steps exaggerate this instability. The refined slopes approach the scale of the R482 y instability. No sustained W-breaking growth appears. These trajectory gains do not bound all Floquet multipliers. Small projections, damping, slow modes, angular perturbations and departures from periodicity remain limitations.

## Checks and replay

Direct verification (`verify.txt`) uses literal 625-site nonlinear forces and tangent arrays. Relative finite-difference error is below 1.8×10⁻¹⁰. Direct ten-step propagation of all fields agrees with sector displacement squared norm at w=0 within 4.6×10⁻¹² relative. The optimized code stores one fifth of a period and shifts z by 2 for each succeeding fifth. See random trials (`random.csv`), model 0 native and 1 comparator, and the [protocol](protocol.md). Run sh replay.sh here using the R408 environment. It reuses cached traces and runs entirely on CPU.
