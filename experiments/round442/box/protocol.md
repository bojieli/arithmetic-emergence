# R442 periodic box audit

Does increasing L at fixed dx=2, dt=0.4, NY=1, pin=1 and orig J38 increase late loss of energy inside radius 25 as predicted in HANDOFF? Check the N256 replay against R439. NY5 changes L too and is separate. Compare E25 to global E, total counter charge Q and F (J25 / initial Q). Require one detected peak throughout the fit for E25. Report detector dropouts separately.

Discard t<10000. Inspect detrended Q autocorrelation at stride 10 and E25 at stride 100. Show strong local maxima through one third of the window. Require completion and ten cycles of the longest identified physical period (including the prior 1760 for J38 unless resolved otherwise). Repeated peaks may be multiples. For descriptive uncertainty compare raw OLS with slopes on ten consecutive equal time block means. Do not infer significance from independent sample errors. No infinite volume or resolution claim.

Follow-up after seeing the ACF peaks. Test whether lag 1760 is a distinct slow oscillation or simply twice 880. Scan the detrended late series with a Hann taper at 0.1 cycle intervals, listing strongest local amplitude maxima and the largest amplitude in 4–7 cycles. The 100-unit cadence cannot resolve periods below 200. A small slow component does not bound slower secular evolution.
