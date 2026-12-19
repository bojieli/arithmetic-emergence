# R680 · Active scalar charge during formation and dispersal

**The integrated source tracks the energy much sooner than the field amplitude or gradient does.** In a radial R654 formation test the finite-window prediction of the source closes to about 10⁻⁴ of the regional energy. A run with a larger undamped domain changed the potential-based charge estimate by 3.14 units while the internal source changed by .0017. The absorbing layer produces a large apparent charge bias via an almost uniform background shift.

Active charge here refers to the source of the massless scalar mode in the classical orig model. Neither a passive force law nor a universal geometry follows. The starting points are the [periodic identity](../../round670/boundary/report.md) and [earlier dilation balance](../../round405/mass/report.md).

## Four different measurements

Let m=⟨sX⟩ for vacuum ρs, Y=X−ρs and f=⟨s∇V⟩, with gradient in cell-average units. In a fixed sign sector f is the positive edge sum of R670. After crossings the identities still hold but positivity can fail. Use a stationary radial weight χ with w=−χ′, equal to one in the core and vanishing before damping begins. Integrate over physical volume. Let E=∫χe with the full canonical energy density. Define

    S = ∫χ f                   internal source
    Q = ∫w ∂ᵣm                 Gauss flux
    A = ∫w (ρ−m)/r             potential estimate
    U = ∫w m_t                 outgoing correction.

For a sharp aperture at R, A is 4πR times the sphere-averaged scalar deficit. A purely outgoing scalar monopole m=ρ−a(t−r)/r obeys Q+U=A. Incoming waves, matter overlapping the shell and substituting one point for the entire sphere can spoil the comparison.

Write an overbar for a time average on [a,b] and δ for the endpoint difference divided by b−a. Use

    j = −⟨X_t ∇X⟩
    Π_rr = ⟨(∂ᵣX)²⟩ + ⟨X_t²−|∇X|²⟩/2 − V
    D = ∫χ [x·j − ⟨Y X_t⟩]
    H = ∫w [r Π_rr + ⟨Y ∂ᵣX⟩]
    P = ∫χ m_t
    J = ∫w j_r.

The exact continuum window identities in the unforced aperture are

    ρ bar S = bar E − δD − bar H,
    bar Q = bar S + δP,
    bar E = E(a) − ∫ₐᵇ (b−t) J(t) dt / (b−a).

For the first, apply ∂ₜjᵢ=−∂ⱼΠᵢⱼ to the momentum moment. Subtract the derivative of ∫χ⟨Y X_t⟩ using the field equation and ⟨Y∇V⟩=4V−ρf. The trace terms combine to e−ρf, with the two shell terms collected in H. Using Y isolates the active source. The second identity follows from Δm−m_tt=f, and the third from local energy conservation. The source can therefore be predicted from energy, stress and two endpoint measurements independently of evaluating f. If the measurement volume overlaps damping, extra work and momentum terms are necessary. Incoming disturbances from outside the aperture are already accounted for by the measured interior history.

## CPU checks during formation

Use the R675 seed (`../../round675/open/init.bin`) extracted from [R654](../../round654/formation/report.md) and restore spherical symmetry in physical space. Evolve all 125 fields in the W-independent orig subsector with fourth-order radial differences, leapfrog, radius 800 and damping γ=.5[(r−400)₊/400]³. This uses the width-70 Gaussian, selected initial internal orientation and small second perturbation with no scalar tail. Use h=1, dt=.0625, record every .5 time units and taper χ by a half cosine across R±20. All sampled fields inside 200 are positive, with minimum .7973. The additional outward control rotates each initial (X−1, X_t/.41562694) pair through .1r²/140, imparting outward energy flow. It changes initial energy and illustrates dispersal rather than spontaneous decay of a bound clock.

| Trial | R | Window | Mean E | Mean S | Mean Q | Mean A | δP |
|---|---:|---:|---:|---:|---:|---:|---:|
| Formation | 180 | 0–50 | 13.9314 | 13.9074 | .1912 | .0167 | −13.7161 |
| Formation | 180 | 150–300 | 13.8344 | 13.9026 | 22.3232 | 10.3767 | 8.4320 |
| Formation | 120 | 1000–1500 | 13.3020 | 13.2134 | 12.8525 | 9.5231 | −.3543 |
| Formation | 120 | 3000–4000 | 11.5008 | 11.5561 | 11.5253 | 10.6873 | −.0249 |
| Outward | 120 | 0–50 | 11.8950 | 11.1918 | 1.4156 | .2897 | −9.7756 |
| Outward | 120 | 1000–1500 | .4636 | .4617 | .0760 | 1.0853 | −.3857 |

Across eight windows at R=60,120,180 the largest formation residual |bar S+δD+bar H−bar E| divided by bar E was .0000963. At h=1, dt=.125 it was .000380, and at h=2, dt=.0625 it was .000100. The corresponding worst Gauss residuals were .000825, .000825 and .00329 in the same units. Fine integrated energy balance was accurate to .000409 and the weighted energy prediction to .000165. The five outward windows at R120 had corrected source residuals below .000166, despite an initial .0591 relative raw deficit. Full scores (`summary.txt`) include the uncorrected quantities. These are balance tests on evolved histories.

## Retarded reconstruction and independent boundary control

For radial data Z=4πr(ρ−m) obeys

    Z_tt−Z_rr = 4πr f − γ Z_t.

For a half-line the solution at R is the odd free initial-data solution plus

    ½ ∫₀^∞ dr ∫_{max(0,t−R−r)}^{max(0,t−|R−r|)} [4πr f(r,τ)−γ(r) Z_t(r,τ)] dτ.

For the radial test the source is truncated at 800 and the tiny initial tail continued by zero. Beyond the past cone reaching the outer wall this can miss wall effects. Reconstruct every two time units using graph-averaged forces stored every .25 time units. The damping term can be integrated from endpoint values in the sponge alone.

At R120 for t<200, using the initial data and f gave an RMS error .000092 in Z, against actual RMS 7.046. Coarsening the radial quadrature from one to two increased error to .000368. For 680≤t<1500 omitting damping gave RMS error 3.8491 against actual RMS 10.8635. Including damping reduced this to .000017. For the outward control the corresponding errors were 3.7870 and .000012. Projection results (`projection.txt`) include other radii. This is a check of the force decomposition using recorded sponge data. It does not establish a perfectly transparent wall.

A separate run with radius 1800 and no drag keeps the outer wall outside the continuum past cone through the test window. Over 680≤t<1500, damped minus enlarged-domain averages at R120 were −3.13750 in A, −.02820 in Q, +.00166 in S and +.02987 in E. The damped run's own retarded drag contribution to point Z at R120 was −3.13431 for an almost identical window. Differences include sampling, shell width and feedback on matter. The inferred mean m shifts from the damping integral were +.00209, +.00208 and +.00207 at radii 60,120,180. This is close to a spatially uniform potential shift. For the outward control the shell amplitude shift was −3.11962. See enlarged domain (`freecheck.txt`) and drag decomposition (`sponge.txt`). The comparison does not establish the long-time error beyond this run.

## R675 controls and proposed measurement

The archived [R675 solver](../../round675/open/cube.cu) records the center scalar, a point at (100,0,0) and energy estimates every 50 units. Treating its positive-axis sample as a static monopole gives these values for 30000<t≤40000.

| Run | Apparent A at one point | Temporal SD | E100 | Total solver estimate |
|---|---:|---:|---:|---:|
| Main | 11.508 | .090 | 11.116 | 11.631 |
| Half timestep | 11.498 | .091 | 11.117 | 11.634 |
| Bare | 11.915 | .081 | 11.375 | 12.334 |
| Wider | 11.722 | .107 | 11.258 | 11.958 |

The archived columns cannot determine S, Q, δD or the angularly averaged A. The radial calculation demonstrates one confound, but the Cartesian boundary geometry and damping law differ. The archive alone cannot attribute the differences to the sponge.

[charge.cu](charge.cu) is an instrumented variant generated by [instrument.py](instrument.py), retaining the R675 arguments and input file. It adds a smooth 80–160 taper centered on 120, with w proportional to a fourth-power beta density. The timestep must divide one, the new sampling interval. The first nine columns retain their meanings. The next twelve are E, S, D, H, P, Q, J, A, U, ∫χΔm from the solver stencil, ∫χ⟨1_{X≤0}⟩, and ∫w⟨(X_t+∂ᵣX+Y/r)²⟩. The last diagnostic includes non-scalar excitations. [cartscore.py](cartscore.py) accepts data file paths and computes window residuals. Use matched boundary settings and compare S and Q before interpreting A. Test a finer sampling cadence for high harmonics.

I inserted the diagnostic block in the serial R673 solver and ran a stretched three-dimensional Gaussian with N=22, h=10, layer=180, drag=.06 and outgoing boundary through t=160. At dt=.25 the signed relative residuals were .000393 for source, −.00000053 for Gauss and .0000162 for integrated energy. At dt=.5 the source residual was .001575. CPU controls (`cartcheck.txt`) include shorter intervals. **The CUDA variant was neither compiled nor run** in this CPU-only round.

Run sh replay.sh here to regenerate the CPU measurements and diagnostic sources. The script uses the existing project environment and discards only its large transient radial histories after analysis.
