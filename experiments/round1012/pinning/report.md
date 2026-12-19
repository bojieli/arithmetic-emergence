# R1012: translation energy and rest drift

## Question and protocol

This test asks whether rest drift after separated-body launches can be interpreted as a force from the initial energy's dependence on continuous translation. The arithmetic bond array, graph labels, radial quadrature and target profiles are held fixed. Only the physical axial argument of the body profile is shifted by x. The scan uses x=0, +/-0.01, +/-0.08, +/-0.2, +/-0.8, +/-1.6, +/-3.2 at the launch phase. A separate ±.4 scan uses 17 equally spaced internal phases. The production scalar mean is removed at every radius. At phase zero the Python samples agree with R969 within 1e−12. The origin energies agree with R1001 to 1e−6 absolute quadrature units. The radial gradient uses the positive R1001 diagnostic, which differs from the higher-order evolution stencil. R969, R990, R985 and the R1004 weighted-centering prescription are included. C++ scan.cpp evaluates kinetic, quartic graph, radial-gradient and axial-bond terms. The restored control replaces the stripped mean with the static R494 harmonic mean before tapering. The coordinate control also evaluates this restored profile at z−x+D−b directly, where D=hχ and b is the optional per-label offset.

With reference inertia M=E_ref/c^2, a rigid coordinate with zero initial velocity would give M x''=-dE/dx. Assuming constant force through the midpoint t=580 of the 480–680 slope fit the diagnostic prediction is v/c = -580*c*(dE/dx)/E_ref. This is a force estimate only. It becomes a recoil prediction only for a stationary constrained family with conserved internal action.

## Results

E′ is the centered ±.01 slope normalized by the uniform scalar-stripped target energy E_ref in ppm per physical length. All velocity estimates use the ±.4 difference and this same inertia scale. Measured speeds use the demodulated R36 centroid divided by c. These measured cases were known before testing.

|run, profile|E' ppm|predicted v/c from E|predicted v/c from phase-averaged V-K|measured v/c|
|---|---:|---:|---:|---:|
|R969 W|−7.21|+0.00298|−0.000117|−0.00000276|
|R969 M|−25.87|+0.01067|−0.001391|−0.000398|
|R969 P|−23.50|+0.00969|−0.001975|−0.00001184|
|R990 P|−170.53|+0.07037|+0.002756|−0.00092595|
|R985 P|+12.70|−0.00527|+0.000384|not available|
|R1004 P|−170.25|+0.07025|+0.002810|not available|

The full energy gradient has the wrong sign for every available measured case, and its magnitude is tens to thousands of times too large. Using potential alone gives the correct launch sign only for R969 P (−.02324) and overestimates that drift by roughly 2000 times. R969 phase-averaged V-K has the measured sign for W, M and P but fails the independent R990 P sign.

For a deliberately restored scalar-mean control, phase-averaged V-K gives R969 W/M/P −0.000557, −0.003510, −0.003397, R990 P −0.000967, R985 P +0.000240 and R1004 P −0.001268. It happens to reproduce R990 P within about 4%, while failing the three R969 profiles and changing R1004's sign. This control changes the initial state and is not evidence for a production pinning force.

The direct coordinate restored control yields −.000956 at R990 P and −.003220 at R969 P. Repeating the production R969 and R990 P at radial spacing 1 and a smaller +/-0.08 interval changes predicted V-K values by below 4e-6 in absolute velocity. The restored R990 P refinement moves −.000967 to −.000957. See fine*.txt.

## Effective-potential interpretation and limitation

For a constrained family X(x,theta) with conserved internal action J, the averaged Hamiltonian is H_J(x)=Vbar(x)+J^2/(2 Ibar(x)), where Ibar is the integrated phase-averaged squared phase derivative. At the reference point J=ω Ibar and Kbar=ω² Ibar/2, differentiation at fixed J gives H'_J=Vbar'−Kbar'. With fixed box centering the profiles have harmonics ≤4, hence the quartic has degree ≤16 and the 17-phase quadrature is exact. For R1004 we recompute the R1001 weighted shift b at each translated profile and phase, so even that identity is only a proxy. The prescribed velocity omits a term from differentiating b in phase. This produces the V-K column. It presumes a stationary family, negligible radiation and no shape-mode excitation. The prepared launches violate these conditions. The scalar-stripped profile is not an exact stationary solution, the arithmetic corrector changes local bond slopes, and internal and radial modes exchange energy during readout. V-K is therefore a diagnostic decomposition rather than a valid force.

The negative result is that no tested fixed-bond translation energy gradient, with either the production profile or scalar-mean control, predicts all observed drift signs and magnitudes. Mode relaxation, a dressed static family and centroid bias remain open alternatives. This test does not support assigning a static pinning potential to the arithmetic walk.

## Reproducibility

Run `bash replay.sh` here to rescore or `bash replay.sh full` to rebuild. See scores.txt for component slopes and result.txt for phase dispersion. phase.py, scan.cpp, controls.py, variant.py and summary.py contain the construction.
