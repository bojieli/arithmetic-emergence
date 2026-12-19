# R445 screened branch, rev, d=3

Test whether the d=3 weak charged branch and E<mJ criterion survive a local lifting of the flat direction with the full cell unit-coupling one-loop curvature. Reuse R412 finite volumes, Y + sqrt(2)u cos(4πz/5−ωt), frequency continuation and explicit fixed-J Hessian. Define s=mean(Y²+u²), μ=0.2536 sqrt(0.1291940014) and compare

- R412 baseline μ=0
- W(s)=μ²(sqrt(s)−1)²/2
- W(s)=μ² [s²(log s−1/2)+1/2]/8, a radial extension of the Coleman-Weinberg shape, with the same curvature. Neither approximant is a calculation of the full off-ray effective action.

Expect a minimum of J(ω), precluding extension to infinitesimal charge on this branch, and a finite threshold for binding. Downward and upward continuation from the classical ω≈0.30 solution via mass ramp. Count E<mJ as energetic protection against free linear dispersion only. Report dJ/dω and constrained radial Y,u Hessian index as diagnostics, never full transverse stability. Compare h=.25 and .125, R=100 and 200 or larger as needed, check Newton residual, domain clearance and classical J38 control, compare half mass to full mass. A failed continuation alone does not establish nonexistence. Use ≤6 cores on cloudml3. 

After full-mass folds measured, test static transverse index at binding onset, a modestly bound point (ω=0.37), and a more strongly bound point (ω=0.30), using R412 j=1,2 y blocks. W depends on the full cell average so only 2W'(s) I enters these blocks. If a negative eigenvalue occurs, test growth with R412 shift-invert scheme, including residual, and repeat at half spacing.

After transverse growth observed at μ and not at μ/2 binding thresholds, map the first y=1 static index change when descending ω from the full μ onset for each W. Locate via index bisection, verify parity and include y=2. Identify bound positive-index-free sample closer to the edge. Treat index-zero as a block criterion, not nonlinear stability.

Follow up opposite y=1 indices at μ/2 vs μ by scanning multiplier f across [0.5,1] at fixed E=mJ, then bisect first observed 0→1 transition, comparing h=.25,.125 and R=200,400. Aim to locate the sensitivity of weak binding to screening, without assuming J-window boundaries from μ=0.

At half mass, binding thresholds straddle J38. Test directly at J=38.395782 and 44.477068. If |binding| tiny, require consistent sign at doubled R and halved h.
