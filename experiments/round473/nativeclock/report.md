# R473 — An original-rule observer can read the dressed clock

R466's native seeds approximate the radial core with four harmonics. R473 compares these starts with one-harmonic starts at the same input frequency. The latter are rev profiles evolving under orig, called the quench below. The native and quench preparations are matched in frequency, with different initial energies. A third control evolves the one-harmonic starts under rev. These are classical 25-component radial and axisymmetric fields. Neither experiment tests stability in omitted y,w modes.

## Rest clocks

The measurement is a projection onto counter label 2 with two real quadratures. Readouts use the first x-cell at r=h, or the overlap with the initial cosine amplitude across all x-cells within radii 12 and 35. Unwrap the angle every .5 time units over 0…1600, retaining every transient. The table uses h=.5, dt=.05, the R466 radial force and an absorber starting at radius 400. SD is the center phase residual standard deviation after a line fit in radians. Drift is the worst absolute difference of fractional slopes from the first and second halves. Minimum amplitude includes all three apertures, normalized against their own initial values.

| preparation | ω | minimum amplitude | phase SD | fractional aperture spread | drift |
|---|---|---:|---:|---:|---:|
| native orig | .394591845 | .99784 | .000542 | 1.51e−7 | 1.24e−6 |
| quench orig | .394591845 | .46923 | .09096 | 7.19e−5 | 7.89e−4 |
| reference rev | .394591845 | .99921 | .000183 | 1.11e−7 | 7.79e−7 |
| native orig | .407 | .99934 | .000109 | 1.34e−7 | 7.67e−7 |
| quench orig | .407 | .67835 | .04692 | 1.03e−4 | 6.77e−4 |
| reference rev | .407 | .99986 | .000026 | 5.79e−8 | 2.28e−7 |

The stronger quench fails the .5 amplitude gate. All phase increments remain below .21 rad and the other gates pass. The native clocks reduce phase scatter by factors of 168 and 432 at the fine setting. The weaker native signal is sensitive to dt. At h=1 and dt=.1 the respective native scatters are .000755 and .000341. Halving dt gives .000539 and .000108. Halving h again changes either by less than .000004. The prepared frequency itself is not a calibrated ticking rate. The stronger quench shifts the fitted carrier rate upward by 1.22%, against .00274% for its dressed counterpart.

## Independent evolution of the moving clock

Use the stronger ω=.394591845 case. Both starts evolve under **orig**. Archive the radial rest history at h=.5 dt=.05, including the transient. At lab time zero construct the boosted slice of the history centered at rest time 100. We interpolate both velocity and field, including the chain-rule spatial derivative in the velocity. Then evolve all 25 components independently with a fourth-order spatial stencil and leapfrog in cylindrical coordinates for 60 time units. No boosted trajectory or profile is imposed after initialization. Grids extend radially to 100 and longitudinally to ±120. Both are outside the physical past light cones of center measurements. The comparison covers only about 3.45 local cycles.

The observer locates the maximum of the summed squared label-2 amplitude on the axis by cubic interpolation, and records the x=0 cell label-2 phase along the resulting track. Use a fitted straight track through positions as the inertial estimate and a smoothed instantaneous track as the sensitivity control. Compare the phase to the radial rest history at 100 plus the cumulative measured proper time. Define the fractional residual as the slope of their phase difference divided by the starting ω. The absolute-time score uses laboratory time in the same comparison.

| preparation | h | dt | fitted speed | straight track residual | peak track residual, 17 samples |
|---|---|---|---|---|---|
| native | 1 | .1 | .400110 | +7.26e−5 | +6.79e−4 |
| native | 1 | .05 | .400046 | +7.30e−6 | +6.07e−4 |
| native | .75 | .05 | .400063 | +1.01e−5 | +6.09e−4 |
| native | .75 | .025 | .400046 | −6.21e−6 | +5.90e−4 |
| quench | 1 | .1 | .399862 | +8.94e−5 | +4.94e−3 |
| quench | 1 | .05 | .399759 | −1.15e−5 | +4.81e−3 |
| quench | .75 | .05 | .399782 | −5.75e−6 | +4.83e−3 |
| quench | .75 | .025 | .399755 | −3.10e−5 | +4.80e−3 |

Both inertial fits detect the predicted slowdown, with absolute-time residuals around −.0835. Mirror reversal at h=1 dt=.05 reproduces the forward inertial results to 1e−11. Stationary controls there give residuals below 3e−7. The changing sign and the fixed rest-history resolution preclude a precise continuum residual. The failing amplitude gate for the stronger quench at rest makes its moving result a diagnostic only.

The local maximum is not a persistent material point. With h=.75 dt=.05 the native intensity peak oscillates within .121 units of the nominal trajectory while the quench moves within .831. For a cubic Savitzky–Golay window of 17 samples the peak-speed standard deviations are .030 and .089. Increasing the window to 33 samples gives clock residuals 4.29e−5 and 9.38e−4. Shortening to seven gives .00893 for native while the quench's maximum moves faster than light at some samples and cannot be used. These changes with signal processing are larger than the mesh effects. Internal pattern motion contaminates timing based on the peak. The stable result is the comparison along the inferred **inertial** track.

## Scope and replay

The new finding is that a dressed original-rule field supplies a clean finite-duration clock without imposing continuous counter symmetry. Matching the moving and rest histories is a covariance check with an input boost. The test does not derive Lorentz symmetry from the arithmetic and gives no infinite-duration guarantee. A free formation or acceleration experiment starting with a native profile remains open.

Run `sh go.sh` here. rad.py generates the instrumented radial evolution from R466 weak.cpp and ingests the archived R466 native arrays, using its two CPU workers. ax.cpp and ax.py implement the cylindrical test. rest.txt and moving.txt preserve the scores. The reproducible temporary history files may be regenerated with rad.py.
