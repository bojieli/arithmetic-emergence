# R1015 · Predicting free signal drift at a second fine site

[Protocol](protocol.md) and initialization audit (`audit.txt`). Both launch signs use the R996 axial solver without matter, h=.02, dt=.01, the nonlinear graph force on 125 labels and physical radius 1080. The clock would sit at word index 224500, with launch-box origin 229500. Both coarse segments match (`match.txt`) exactly over 61109 bonds. Physical bond sizes and corrector centering change with refinement. Fixed ages integrate the mean field m=mean(X−1) at the clock site by unit-step trapezoids. Rates below are slopes of those ages over 480–680. Odd and even mean half difference and half sum under sign reversal.

**Only R1014 was prospective.** Odd prediction (`prediction.txt`) and even prediction (`even.txt`) were calculated during the two-sign run, before inspecting its field values. The other three cases were already known and comparisons with them are retrospective. See odd hashes (`predict.sha256`) and even hashes (`even.sha256`). No waveform coefficients were fit.

| Site | Predicted odd age at 680 ×10⁶ | Measured | Predicted odd impulse | Measured |
|---|---:|---:|---:|---:|
| R969 | −431.646417 | −432.184107 | .007941738 | .007945625 |
| R990 | +207.982837 | +207.444361 | .007882740 | .007881632 |
| R985 | +133.928029 | +133.860554 | .007945184 | .007944167 |
| R1014 | −113.959947 | −114.115059 | .007974459 | .007974086 |

## Predicting the odd shift

The original launch corrector χ₀ has zero label mean at every site. Nevertheless, a scalar perturbation traveling through the graph samples a different, screened static strain. Solve the R1003 periodic cell problem minimizing the spatial and label mean of

    B(1 + Dχ)² + h² χ·Mχ

with M=L_graph/8, D the forward difference without division by h and the graph inner product counted once per label. Here B represents the actual label-dependent axial bonds. [birth.py](birth.py) stores just the label mean χ̄ on 28125 or 50625 sites centered at the probe. Solver residuals (`chi.log`) are below 1e−11 RMS. Use C=.718663485 or .715413873 from the independent coarse and fine R1005 acoustic slopes, while c=.71276819 remains the preparation speed and velocity unit.

Interpret f=Dχ̄ as fractional excess compliance. This motivates approximating the scalar flux by C²(1−f)m_z. This first-order model neglects dynamical screening, finite-wavelength dispersion, and higher scattering orders. It is a hypothesis even when the static solve is accurate. To first order the scattered field solves the homogeneous-speed wave equation driven by −C²∂z(f U_z), with zero initial data. U is the free C-speed evolution of the original scalar data. Its initial displacement U₀ is odd, initial velocity c sign(z)U₀′(z) is odd and g=U₀′ is even. Integrating the retarded Green function over the spatial derivative gives

    δm(t,0) = −½ ∫₀^{Ct} [f(x)−f(−x)] U_z(t−x/C,x) dx
             = −¼ ∫₀^{Ct} [f(x)−f(−x)]
                [(1+c/C)g(Ct)+(1−(c/C)sign(2x−Ct))g(2x−Ct)] dx.

The first term vanishes throughout the late window because the incident ramp has ended. The second samples the spatial contrast along delayed paths. A uniform speed change alone gives zero center drift. The same approximation for the impulse −c∫ m_z dt uses .004(c/C)(1+c/C) times one plus the measured static excess strain, applying the same fourth-order centered derivative of stride 2 to hχ̄. This combines the incoming amplitude obtained by splitting the initial velocity into two C-speed characteristics with the static local gradient correction.

## Measurements

**The fixed-site rate differences shrink under refinement, especially the even component.** The signal produces measurable shifts without any clock present. Site A has a positive late odd rate despite a negative accumulated odd age. A late slope alone cannot determine launch-to-end timing.

| Grid and site | Odd rate ppm | Predicted | Even ppm | Predicted | Odd age at 680 ×10⁶ | Even age ×10⁶ | Odd impulse |
|---|---:|---:|---:|---:|---:|---:|---:|
| R969 coarse A | −1.434318 | −1.433565 | −1.352941 | −1.411575 | −432.184 | −361.472 | .007945625 |
| R990 coarse B | −1.223572 | −1.222885 | −1.392760 | −1.460626 | +207.444 | −371.756 | .007881632 |
| R1014 fine A | +.295388 | +.295426 | −.434560 | −.466771 | −114.115 | −116.721 | .007974086 |
| R985 fine B | +.468765 | +.469046 | −.441358 | −.472321 | +133.861 | −119.081 | .007944167 |

Detailed scores (`scores.txt`). Coarse to fine A−B differences are −.210746 to −.173378 ppm odd, +.039819 to +.006798 ppm even, −639.628 to −247.976 microtime odd age, +10.284 to +2.360 microtime even age and +.000063993 to +.000029919 odd impulse. At every derivative stride tested the impulse gap shrinks, though the precise magnitude depends on probe width. R1014 odd impulse ranges from .007957608 to .007984911 across stride 8 down to h. With stride 2 the prediction .007974459 misses by .000000374. The largest R1014 fixed rate change from Simpson quadrature is below .000011 ppm over the two signs. W₂ RMS at the center is .627 and .585 ppm for the two signs, down from 1.390 and 1.304 at coarse A.

Odd predictions compared with the solver (`comparison.txt`) and alternate windows (`windows.txt`). The R1014 odd age prediction at 680 is −113.960 microtime. Instantaneous mean field RMS error is .0393 ppm over all times and .0526 ppm late, or 6.74% and 11.25% relative. The residual largely cancels in integration. Even the straight late mean differs from the age-fit slope (+.120663 against +.295388 ppm). The model predicts this mean as +.120524. Restricting the age fit to 480–580 gives +.069416 measured vs +.069205 predicted and 580–680 gives +.150175 vs +.149574. Fits on the shorter intervals need not average to the combined fit.

The [even estimate](even.py) uses the R1003 mechanism. The nonlinear scalar source begins with negative graph energy −⟨u M u⟩. Approximate its magnitude by the sum of a moving h²⟨χ Mχ⟩ U_z² and a stationary ½h²⟨(χ₀−χ) M(χ₀−χ)⟩ U_z(0)². The latter assumes incoherent temporal averaging of the initial mismatch. Use two incident gradients with the C-speed travel time and original c amplitude scale and a spatial quadrature stride .16. Integrate the retarded source with weight −1/(2C) to obtain the rate derivative. The R1014 contributions to the late fit are −.354103 and −.112668 ppm. The predicted even age −150.202 microtime overstates the magnitude by 33.48. This approximation misses early dynamics appreciably even though the late sign and scale transfer.

## Secondary checks and limits

On prescribed R945 matched paths the fine A total rates are +.295083 ppm odd and −32.414306 ppm even, including the nominal kinematic rate. The A−B gaps are −.173149 and +.017598 ppm. Integrating the point equation directly in each measured signal using a fourth-order spatial interpolant of stride 2 gives fitted odd velocity .007974634 and rates +.296347 and −32.212480 ppm at A. Corresponding gaps are −.172558 and −.216826 ppm. That larger even sensitivity follows the changed speed. Both paths are diagnostics, without matter, finite-body averaging or backreaction. The free signal contribution by itself is below the R1014 two-ppm threshold in the site comparison. This does not score the physical clock criterion.

Retrospective three-pulse transfer (`extrap.txt`). Applying the same first-order calculation with the full R1003 cell and C=.718650126 to the R998 return waveform predicts an absolute 880–960 mean odd rest age +17.019 microtime. The measured values are +16.845 with original series preparation and +16.993 with R1011 projected screening. With full screening, add the ordinary C-speed d'Alembert evolution of the initially injected scalar means χ̄ times the mesh gradients of displacement and velocity. This predicts +1145.248 vs +1144.824 measured. A scalar injected during preparation and a scalar scattered during propagation have distinct signatures. These tests use two sites, one arithmetic word and two resolutions. They do not establish a convergence exponent or a general error bound.

From this directory, run `sh replay.sh` to score retained traces and projections. `FULL=1 sh replay.sh` reruns both signs and the static correctors with the existing R996 executable. Hashes cover protocol and prediction files. Saved outputs total about 19 MiB.
