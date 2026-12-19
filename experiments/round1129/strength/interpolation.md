# Does the small difference from the tangent prediction come from phase interpolation?

R1129 odd response minus tangent at .001, .0005 and .00025 reached .019, .017 and .017 ppm in normalized units, a weak dependence on field strength. Test a cubic spline inverse with the same phase traces and no change in sample cadence. Predict a smaller discrepancy at the weakest input. The derivative of the PCHIP inverse at a measured phase depends on the adjacent secants. Finite shifts span multiple time samples while the infinitesimal result uses exactly the derivative at the nominal knot.
