# R843 | What a dilation can predict about the transient

**Main result.** A radial variational equation with a scalar incoming field predicts the R835 clock reversal, including the held-out D300 waveform. There is a precise source of a differential age at first order. The configuration responds to the spatial variation of the wave over the receiver. The accumulated response can persist when the local field is already constant. A field-independent coefficient multiplying the instantaneous value cannot reproduce the reversal. Neither this calculation nor the tests establish permanent differential rates or an equivalence principle for arbitrary waves.

## Prospective D300 and known D200, D240

All ages are M minus W in microtime, subtracting the value at τ=0, τ=t−D/c. Slopes in ppm are least squares in τ=0–100, 100–200 and 200–280. RMS is against the R36 record over all 281 samples. R835 and the R836 protocol were known. The D300 R36 answer was unavailable when protocol.md, pred.txt and the pilot were frozen in forecast.sha256. No amplitude, lag or offset was fitted. The D300 forecast uses the W profile at launch and the same dynamics as at D200 and D240, independently of those measured waveforms.

| D | experiment or prediction | early | middle | late | age at 120 | age at 280 | RMS |
|---|---|---:|---:|---:|---:|---:|---:|
| 300 | R836 | −8.557 | 1.726 | 18.249 | −753 | 676 | — |
| 300 | frozen scalar h=2 | −8.326 | 2.135 | 17.992 | −782 | 916 | 113 |
| 300 | scalar h=1 | −8.528 | 1.750 | 17.713 | −804 | 850 | 109 |
| 300 | all channels h=1 | −8.463 | 1.784 | 18.089 | −814 | 862 | 109 |
| 300 | R836 empirical distance transfer | −7.336 | 1.715 | 18.867 | −847 | 846 | 255 |
| 200 | R791 | −10.548 | 1.940 | 27.845 | −1371 | 1160 | — |
| 200 | scalar h=1 | −10.964 | 4.380 | 28.516 | −1274 | 1645 | 185 |
| 200 | all channels h=1 | −10.922 | 2.049 | 30.009 | −1222 | 1606 | 165 |
| 240 | R811 | −9.549 | 2.669 | 23.963 | −974 | 1148 | — |
| 240 | scalar h=1 | −9.417 | 3.388 | 23.491 | −1040 | 1204 | 126 |
| 240 | all channels h=1 | −9.680 | 2.936 | 24.607 | −1026 | 1230 | 124 |

The co-located ideal point difference is zero, RMS 808, 686 and 622 at D200, D240 and D300. Using each launch packet's fixed spherical counter-k2 intensity to average the scalar and integrating gives RMS 4264, 3566 and 2684. Its D200 early/late slopes are −54.8 and nearly zero. The improvement requires a changing receiver state. Charged channels improve the middle window at D200, with little effect on D300. The difference between the predicted and measured terminal ages is substantial. Aperture changes to R28 or R42 perturb the curves by at most 8 RMS. Full results are in score.txt.

## Symmetries and their scope

Use y=x/c, r=|y|, c=.712768189823743, and write the full 125-vector including vacuum as F. In the homogeneous continuum model,

    □F + f(F) = 0,    □ = ∂tt − Δ_y,
    f(F) = F M(F²)/2,    M = four-neighbor graph Laplacian / 8.
    J_F Y = Y M(F²)/2 + F M(F Y),    J_F F = 3 f(F).

Products and powers are componentwise. The vacuum is the all-ones vector 1 and a neutral external perturbation multiplies it. The scale family ρF(ρt,ρy) gives precisely proportional rest frequencies for consistently scaled preparation. In three spatial dimensions total energy scales as ρ for an isolated finite-energy configuration. A common Lorentz cone and an adiabatic point approximation then give the action −m₀c²∫ρ√(1−v²/c²) dt, a rate ρ/γ and

    dv/dt = −γ⁻² (c² ∇_x log ρ + v ∂t log ρ).

These are conditional. Dilation by itself gives no worldline for an inhomogeneous field. A stronger check uses the 3+1 conformal symmetry of this cubic force, with a direct linearized verification below. This differs from the time-affine transformations of R501 and the static shell averages of R785. Spatial lattice corrections, additional mass terms and unequal characteristic speeds need separate treatment.

### Monopole identity

For a regular free scalar radial incident perturbation B set b(t)=B(t,0), a′=b,

    ξ = r B = [a(t+r)−a(t−r)]/2,    η = [a(t+r)+a(t−r)]/2.
    U = B(F+rF_r) + η F_t.

Let L=□+J_F. Then exactly

    L U = −2r B_r f(F).

Indeed u=rF solves the 1+1 wave equation with force f(u)/r² and rU=(η∂t+ξ∂r)u. The operator commutator contributes 2ξ_r times the 1+1 wave operator, and differentiating the explicit r⁻² contributes 2ξ/r. Their difference is the stated residual. Thus the incident perturbation at first order is U plus a response ψ solving Lψ=2rB_r f(F). Use zero initial ψ and derivative when the incoming packet starts clear of the receiver with vanishing primitives there. Otherwise boundary and preparation terms must be included.

At r=0 the U contribution is bF+aF_t, a common amplitude and local time displacement. A positive scalar amplitude leaves the counter phase unchanged. A continuous phase defined from Im⟨z,z′⟩/⟨z,z⟩ for the projected vector z changes by the common time displacement after inversion. The first nonuniform driving factor is 2rB_r=(2/3)r²b″+O(r⁴ b⁽⁴⁾). Fast signals need the full expression b(t+r)+b(t−r)−2B. These formulas express the spherical mean of a free incoming field, not an acausal signal processing rule. A sourced field crossing the receiver or an initially overlapping packet can invalidate the free reconstruction.

### Dipole identity and free fall

Take a radial F, select coordinate z along the external gradient, and let g(t)=∂zρ at the center in y units. Define H″=g with vanishing incoming primitives, S=zF+(r²/2)F_z. A trial perturbation is

    V = g S + H′ z F_t + H F_z,
    L V = g″ S + g′ (3z F_t + r² F_zt).

Directly L F_z=0, L(z F_t)=−2F_zt and L S=−2z F_tt−F_z. For a static affine background V with H=gt²/2 is the spatial infinitesimal special conformal transformation of a radial field. The inverse image of its origin moves by −H and physical acceleration is −c²∂xρ to linear order. This describes a conformally prepared trajectory. An operational centroid can shift under the amplitude and time deformations in V, even for this solution. Arbitrary initial states admit extra homogeneous solutions.

For a variable free field the incoming dipole is zG with G_tt=G_rr+4G_r/r and G(t,0)=g. In vacuum V gives only zg. Add z(G−g)1 to V and its residual becomes

    g″(S−z1) + g′(3zF_t+r²F_zt) + (J_F−M) z(G−g)1.

Here G−g=r²g″/10+O(r⁴). This gives explicit finite-size corrections driven by changes of the gradient. It also explains why adiabaticity involves derivatives and the receiver's susceptibility. Near a weakly restoring mode a small source can accumulate a large response.

## Calculation and controls

wave.cpp evolves independent W and M launches from the R791 taper and R494 profiles on a radial grid with fourth-order spatial differences and leapfrog dt=h/8. The region extends beyond the center's past cone. The W field on each receiver-centered sphere is averaged by a radial primitive of distance times displacement. With separation d=D/c and isolated source displacement w this is ∫[|d−r|,d+r] s w(t,s) ds/(2dr). For either its scalar mean or the whole vector B the scattered perturbation obeys

    L Y = −(J_F−M) B,    δF = B + Y.

This prescription treats the isolated source as given and subtracts its independent evolution. It is exact at first order for a free incoming field. Using a finite isolated nonlinear source as the incident field is an approximation. Angular separation about an isolated radial receiver makes only the monopole visible at its center at first order. The baseline has zero spatial derivative there, so a moving readout introduces no additional term at that order. For the k2 projected vector z the phase increment is arg⟨z_t,z_{t+1}⟩, as in R791. Its variation is the imaginary part of the varied inner product divided by the baseline product. Multiply accumulated phase variation by the derivative of the inverse isolated phase spline. This retains nonstationarity without a constant-frequency fit.

### Independent D200 reconstruction from the R791 empty-site trace

curve.py uses only the empty scalar trace for the incoming wave. The h=.5 results are in curvehalf.txt. Late here means τ=200–280.

| driving term | early | middle | late |
|---|---:|---:|---:|
| direct free B | −11.037 | 4.250 | 28.420 |
| curvature only | −10.978 | 4.404 | 28.467 |
| leading r² term | −4.429 | 2.904 | 27.986 |
| curvature applied only for abs(τ)<90 | −11.575 | 1.336 | 26.807 |
| curvature restricted to r<80 | −18.856 | −3.659 | −25.439 |
| curvature restricted to r<32 | 28.769 | −43.724 | −2.225 |

The time gate removes all later driving and leaves 94% of the late differential slope. The internal response retains information from the front. Abrupt spatial cuts badly disrupt the answer and show grid sensitivity. Such cuts sever cancellations and generate extra radiation. The leading Taylor term captures the late slope while missing much of the early one.

A separate numerical identity audit in gauge.py computes the sampled age response to bF+aF_t on the isolated histories. Direct minus curvature differs by about 60 RMS microtime, consistent with the discrete segmented phase and spline inversion. Subtracting that independently calculated term leaves RMS 59.68, 14.02 and 3.51 as h decreases from 2 to 1 to .5. Changing the temporal spline derivative from order 13 to 17 changes each residual by under .001. This tests the identity inside the radial linearization. The discrepancy from full R791 is larger and survives grid refinement.

### Motion from the same incoming field

dipole.py uses the measured R791 empty gradient (a centered spatial difference), g=c∂xρ, with no fitted scale. For A″=g and I′=A,

    G = 3 [ A(t+r)+A(t−r)−(I(t+r)−I(t−r))/r ] / (2r²).

This is the free regular dipole obtained by integrating g(t+rs) against 3(1−s²)/4 over −1≤s≤1. dipole.cpp solves for the scattered coefficient multiplying z using the 5D radial Laplacian and source −(J_F−M)G1. The neutral incident wave has zero k2 projection. For k2 baseline amplitude Z, power P and scattered coefficient U, the axial R36 aperture centroid variation in physical units is

    c ∫₀ᴿ 2r² Re⟨Z,U⟩ dr / [∫₀ᴿ P dr − R P(R)],    R=36/c.

The denominator accounts for the moving aperture in the converged-centroid approximation. R791 uses six recenterings. At h=.5 the predicted M−W displacement at t=380 is −.03553 versus measured −.04621, RMS .00420 versus the point prediction's .01176 over 0–380. Through t=660 the RMS is .01567 versus .02210. At t=720 the model gets the difference's sign wrong, −.01473 versus +.00803. W and M themselves end at 1.800 and 1.785 versus 1.817 and 1.825, while common point motion gives 1.769. Use t≤660 for the cleaner test since the empty trace is extended as constant outside [0,720] and the finite aperture samples a wider domain. See dipole.txt for refinements. Monopole timing is better explained than differential motion. Charged waves, finite amplitudes, source response, different spatial discretizations and centroid modeling remain possible contributions.

## Prospective independent front test

R848 replaces W by a planar neutral quintic step centered at t=300 with amplitude −.0031655. front.md and planar.sha256 freeze the separate h=1 forecast for widths 60 and 320. The analytic primitive was used throughout the causal region. Pure curvature predicts late slopes +33.35 and +29.01 ppm over 480–720, +35.42 and +31.01 over 540–720. At h=.5 the four values are +33.32, +28.99, +35.39 and +31.00. Thus even a curvature-driven mechanism predicts only about 13% reduction. A 30% cutoff would miss this mechanism. See planar.txt for the direct comparison including the endpoint artifacts of differentiating the inverse spline.

## Reproduction and limits

Run `bash replay.sh` here with clang++ and the R408 Python environment, or set PYTHON to a NumPy/SciPy interpreter. It validates the frozen archives, replays in separate names for frozen files and runs the comparisons. Inputs are local shared project artifacts from R494, R741, R791, R811 and R836. The R848 forecast requires only its analytic pulse definition.

This is a continuum, weak, one-way response calculation with the common speed already supplied. It does not derive that speed or the dimensionality of space from arithmetic, identify a unique internal eigenmode, or establish a universal gravitational law. Its positive result is a specific dynamical source for the clock difference, including the sign reversal and measurable dependence on the arrival history.

## Closed pulse R850

A second prospective test in pulse.md and pulse.sha256 subtracts an identical 60-wide step at 420 from the first at 300. The free incident field at the center vanishes after 450. The h=1 curvature forecast gives +16.6230 and +8.5737 ppm over 540–720 and 600–720, with final differential age +4722 microtime. At h=.5 the corresponding values are +16.6324, +8.5722 and +4715. The direct h=1 tangent gives +16.6940 and +8.8516. Both formulations predict measurable response at these finite times. Run `bash pulse_replay.sh` to repeat this extension.

An additional estimator sensitivity check, `python inverse.py`, combines an exactly time-shifted isolated phase curve with first-order curvature phase before inverting at finite amplitude. This gives +33.39/+35.48 for fast, +29.04/+31.06 for slow, +16.61/+8.56 for the pulse. Using a linear approximation for the *whole* phase and then inverting nonlinearly gives spurious large oscillations. The common time shift is comparable to one sample interval. Higher-order phase terms can be relevant even when the field perturbation is small. This partial correction serves only as a diagnostic, with the first-order forecasts retained.

The replay of the main solver, curvature, dipole and planar calculations completed successfully (replay.log). The independently rerun fast contribution inside the R850 pulse calculation was identical to its R848 counterpart at all three spacings. Run `python checkpulse.py` to compare frozen curvature predictions with each full R848/R850 record when it becomes available. It omits records absent locally.
