# R842 · Can strain-driven rearrangement resolve the planar obstruction?

**Transverse alignment removes the compatibility cost while widening the speed gaps.** None of three candidate transitions met the [joint isotropy criterion](protocol.md). On all 16 initial samples even a coordinated reassignment requires positive instantaneous work at the relaxed fields. The finite internal coupling also leaves an exact degeneracy between different orientations of optimal lines. These are separate obstacles to a dynamical explanation of common speed.

## Transition test

Reuse the 16 [R830](../../round830/planar/report.md) periodic 8×8 cells, 125 H₅ labels and two independently equilibrated unit loads along x and y. Along a spatial line successive offsets differ by signed primitive left steps, including across the seam. A bond compares the same field label g on its ends with stiffness b(p g). In the small-spacing limit used for the transition test each label's periodic cell energy gives its stiffness tensor A_g. The neutral tensor is A=mean_g A_g. The selection cost K=tr(A)/2 averages the load energies with the usual factor 1/2 of physical elastic energy suppressed.

The model evolves the fields with prescribed offsets. There is no native offset equation or work reservoir. A physical motivation for transverse copying is that identical parallel lines admit compatible optimal strains. Test the idea without an explicit alignment reward. Each proposal acts on a uniformly chosen line.

- **Shift** rotates the line by a uniform nonzero amount, preserving every line's occupation.
- **Copy** replaces it by a randomly chosen adjacent parallel line. Lost words can disappear permanently.
- **Redraw** replaces it by a fresh primitive bridge as in the initial ensemble. This allows reverse proposals.

Compare unconditional edits, relaxed K descent, and a switch requiring decrease at the existing fields. The same random choices are used across acceptance rules. The 320 attempts allow up to 2,560 edited bond slots, matching the budget of R830's 1,280 two-bond attempts. Actual changes differ. Whole-line coordination, imposed equal loading and global re-equilibration are additional premises. No physical kinetics were simulated.

| Rule, medians | K | Compatibility cost | Neutral gap | Median label gap | W spread | Joint wins vs unconditional | Joint wins vs R830 trace |
|---|---:|---:|---:|---:|---:|---:|---:|
| R830 unconditional | .73570 | .12099 | .360% | 6.99% | 1.675% | — | — |
| R830 trace | .71576 | .12834 | .385% | 6.75% | 1.712% | 4 | — |
| Shift unconditional | .73532 | .12083 | .330% | 7.26% | 1.931% | — | — |
| Shift trace | .72817 | .11404 | .343% | 6.90% | 1.927% | 9 | 2 |
| Copy unconditional | .61078 | 0 | 2.645% | 21.31% | 5.614% | — | — |
| Copy trace | .59595 | 0 | 1.536% | 17.95% | 4.873% | 8 | 0 |
| Redraw unconditional | .73639 | .11982 | .337% | 7.29% | 1.729% | — | — |
| Redraw trace | .71286 | .12839 | .269% | 7.07% | 1.848% | 3 | 5 |

Gap is principal speed range divided by RMS speed. Compatibility cost is K minus the mean isolated-line harmonic optimum for the current lines. W spread averages the R815 W-weighted RMS speed departure from the W-weighted root mean square speed, normalized by the directional neutral speed, over 16 angles. Joint wins require both gaps to improve on a matched seed. The gate requires 12/16 and smaller medians against both controls. See scores (`score8.txt`), paths (`paths8.txt`) and raw endpoints (`data8.txt`).

All 16 copy-trace cells reached identical parallel offsets on each axis, as did 15/16 unconditional copy cells. The copy proposal itself drives coarsening. Median distinct offsets fell from 56 initially to 10 for copy trace. The neutral tensor can remain close to isotropic even while individual labels differ strongly. Shift keeps diversity and reduces incompatibility modestly. Redraw lowers isolated-line energy while raising compatibility cost. The R830 behavior survives these changes of rule.

## Work and accessibility

For a given label let S contain the two relaxed strain columns, H=DᵀbD with translation fixed and G=DH⁻¹Dᵀ. On edited bonds J let B be the diagonal stiffness change. The fixed-field jump in K is

    mean_g tr(S_Jᵀ B S_J) / (2 n²).

The relaxed jump replaces B by (I+B G_JJ)⁻¹B, from subtracting equilibrium equations. [align.py](align.py) updates by rank eight and checks against fresh endpoint solves within 10⁻⁹. All 347 shift, 362 copy and 582 redraw accepted descent edits have positive fixed-field jump. Median cumulative jumps are .698, .470 and 1.110 respectively in K units. The unconditional arm skips work calculations and its work columns are placeholders. Strict switching leaves every initial cell unchanged.

A stronger exhaustive check (`local.txt`) tested all 124 alternative offsets on each of 2,048 initial spatial bonds, even permitting primitive violations. The smallest jump was +.00113986. Fixed-field changes add over bonds, so any simultaneous nontrivial reassignment is uphill on these initial data. The derivative of the relaxed energy at the starting point agrees with the fixed-field derivative by stationarity. Consequently every nonzero initial direction into the convex hull of these assignments also costs energy, even allowing continuous mixtures.

For each method and seed, interpolate stiffness linearly to the first downhill proposal, re-equilibrating throughout. The minimized cost is concave as the infimum of affine functions. Computed median peak costs above the start (`barrier.txt`) are .009265 for shift, .004254 for copy and .006289 for redraw. Median ratios to final gain are 19.59, .835 and 10.12. These path-specific costs do not bound all possible activated dynamics. A drive, stored energy, fluctuations, or evolving fields away from equilibrium can change accessibility. In the unstrained homogeneous vacuum the gradient contribution supplies zero selection.

## Finite graph penalty and orientation

The [follow-up](extension.md) retains the internal Hessian M, the normalized right-generator Laplacian. At spacing h and vacuum scale ρ the neutral cell cost adds (hρ)² χᵀMχ to the sum of gradient costs, with constant unit neutral polarization. For a unit axial load drop only the transverse gradient terms. Keep the entire penalty on each line. This bounds the axial cost below by the minimum aₙ(hρ) over primitive closed line words with the coupled corrector. Repeating a minimizing line across all parallel lines attains the bound because the corrector depends only on the loaded coordinate. All axes can attain it simultaneously.

Right translating a line pⱼ to pⱼ r keeps primitive left steps and reindexes labels by g→rg. This left action commutes with M and fixes the neutral vector. Independent choices of r on different axes thus give **exactly the same global minimum for every spacing**. This proof uses independent axis words, a square cell and separately relaxed loads. A rule constraining different directions to the same physical orientation would add information.

For a mass block μ at ρ=1 the quadratic dispersion coefficient along e for polarization v follows from minimizing the spatial mean of

    Σ_i (e_i v + D_i χ)ᵀ b_i (e_i v + D_i χ) + h² χᵀ(M−μI)χ

over spatial mean-zero correctors, with b_i diagonal. The spatial gap bound 4 min(b) sin²(π/8)/h² ≥ 1.8979 exceeds max μ=.90451 at both positive spacings tested. In a repeated-line construction b_i depends only on x_i. Adding the axial solutions with weights e_i satisfies the full equation. The penalty cross terms average to zero. Hence the block is e_x² K_x + e_y² K_y with K_y orthogonally conjugate to K_x for translated copies. Isospectral axes can have different diagonal spectra and different overlaps with a fixed W profile.

Enumeration (`exact.txt`) gives 2,156 closed words based at identity and 201 classes modulo cyclic shift, reversal and right translation. For each tested spacing the unique minimizing class is represented by [0,5,10,113,108,9,30,25] in R830 indexing. The zero-spacing optimum agrees with R830's rational enumeration. Finite-spacing values use numerical linear solves. Translation index 8 was selected after maximizing W-block Frobenius mismatch over 125 translations to exhibit the degeneracy.

| h | Minimum K | Next class gap | W spread x | W diagonal, identical | W diagonal, translated | Worst branch diagonal, identical / translated |
|---:|---:|---:|---:|---:|---:|---:|
|0|.5525473|.0001279|5.091%|5.091%|2.770%|10.63% / 5.69%|
|.04|.5528874|.0001312|5.090%|5.090%|2.769%|10.60% / 5.67%|
|.25|.5648691|.0002640|5.058%|5.058%|2.716%|9.51% / 6.61%|

Independent 2D solves (`oblique.txt`) for three directions, both orientations, neutral and random W-block polarizations agree within 3.5×10⁻¹². These are long-wavelength squared-frequency curvatures, expressed as relative speed departures after taking square roots. Finite graph coupling leaves the orientation freedom intact. This example establishes splitting at the tested spacings only. It does not rule out balancing at other periods, anisotropic driving or new kinetic laws.

Run `sh replay.sh` in this directory with the existing R408 environment and R830 records.
