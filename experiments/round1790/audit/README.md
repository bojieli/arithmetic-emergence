# Matched numerical controls and physical agreement

Run `python3 compare.py` here. The refinement lines compare matching directions between successive grids in R1773, first halving the time step, then halving spatial spacing. The four maxima are the absolute changes in peak late differential rates in ppm for positive, negative, half-difference and half-sum signals, over both sites and all matched directions. Arm 1 is width 576 and arm 3 is width 2304.

The agreement lines use R1777. They show mesh, width, minimum interval length, signed history count, valid count, rate passes, joint passes, followed by the worst individual and pair rates in ppm and the worst individual and pair elapsed errors. Both sites must pass. The joint criterion includes the individual comparison to the analytic incident time.

For the eight coarse directions at size 1.25, halving the time step changed the short-pulse late peak statistics by at most .119 ppm and the broader pulse by at most .008 ppm. This validates the time-step comparison only. R1777 across both sizes shows a separate issue. All 16 signed histories at width 2304 satisfied the rate threshold and none met the full elapsed and rate test. The two comparisons do not establish spatial convergence.
