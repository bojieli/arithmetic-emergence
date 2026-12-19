# Does the shared real update carry a localized object?

Yes for a prepared pulse on the larger graphs. After 150 ticks the X launch retained 84.02% of its measured weight in a radius-five region centered on the predicted trajectory. The linear control retained 13.63%. But the part that distinguished internal residues traveled poorly along X. On the original small graph the localization comparison actually favored the linear control at this time.

## One update, no harmonic projection

Take the round 37 graph with x,y modulo m, z modulo five and an independent W cycle of length n. X increments x, Y increments y and adds x to z, and W increments w. Use all inverses. At every vertex apply exactly
$$
u_{j+1}=2u_j-u_{j-1}+0.04\left[\sum_{a\sim i} u_j(a)-7u_j(i)+0.1u_j(i)\log(u_j(i)^2)\right].
$$
The zero logarithmic product is zero. Every site stores one real amplitude and every residue evolves. Coordinates are used to prepare and measure the field. The rule itself uses only the six neighbor values and two frames. One tick has duration 0.2. The linear control drops the logarithmic term and receives the same two initial frames.

## Preparation

For a continuous base with identical amplitude across residues, the resting profile $e^{-0.05|x|^2}a(t)$ solves the corresponding continuum PDE when $a''=-(1.3-0.1\log a^2)a$. Use $a(0)=1$, $a'(0)=0$. A continuum boost gives a candidate for the two frames at t = −0.2 and zero. With signed nearest periodic axial coordinate d, transverse squared distance b, $v=0.4$ and $\gamma=(1-v^2)^{-1/2}$, prepare
$$
u= A_z e^{-0.05[b+\gamma^2(d-vt)^2]} a(\gamma(t-vd)).
$$
The script integrates only this launch oscillator with RK4 at step at most 1/256. After initialization the lattice update receives no trajectory, carrier, width, frequency or velocity. The main residue amplitudes are (1.32,0.92,0.92,0.92,0.92). This choice already favors a residue-independent component. It tests transport under weak variation rather than spontaneous assembly. For negative launch speed the antipodal sign is reflected on even cycles.

Controls use one occupied residue, all equal amplitudes, and a zero-mean vector (1,−1,0,0,0). A second zero-mean control scales that vector by $\sqrt{2.564}$ to match the main preparation's summed squared amplitude. This matches both frame norms but leaves different edge energies. No sector is forced during evolution.

## What is tracked

To avoid mistaking zero crossings for a disappearing pulse, assign each site weight $u_j^2+[(u_{j+1}-u_{j-1})/0.4]^2$. This is a diagnostic, not conserved energy. Report the first circular moment along the launch axis and unwrap its angle at five-tick intervals. The moving core is a ball of radius five in the three base coordinates around that measured center. A second ball uses the original prediction $d=0.4t$ without fitting. Both include all five residues, with minimum-image distances and inclusive boundaries. The RMS radius uses the measured axial center with the two other coordinates fixed at the launch center. Localization in these three coordinates does not establish localization within the central cycle.

To quantify residue variation, remove the mean across z from both amplitude and centered velocity at each base position. The remaining squared weight divided by total weight is the contrast. We also report its amount within the predicted target, normalized to total weight. The ratio of these quantities measures what fraction of the remaining nonuniformity reached the target. This is a projection at observation time. Nonlinear mixing prevents identifying it with the conserved trajectory of a material tag.

## What survived the controls

* At 150 ticks on the $30\times30\times31\times5$ graph the measured X, Y and W advances were 10.958, 10.946 and 11.002 against the continuum target 12. The target percentages were 84.02%, 83.64% and 85.44%. The X and W linear controls retained 13.63% and 14.71%. Increasing the base to $40\times40\times41$ gave X advance 10.894 and the same target percentage to two decimal places.
* On the original $10\times10\times9\times5$ graph the X result was 38.15% for the nonlinear field versus 49.61% for the linear field. The radius is comparable to the half-period. The initial region already covers 91.67% of the packet weight and repeated encounters with periodic copies compromise this test. Side 20 and W length 21 gave 83.87% versus 15.39%.
* At 600 ticks on the side-30 graph, X advanced 44.37 sites on the unwrapped cycle against the predicted 48. The measured core fraction stayed above 81.0% at all 121 samples. The target region retained just 50.95% at the end because of accumulated positional lag. Reversing the original kick reversed the 150-tick displacement. The no-kick control stayed centered.
* At 150 ticks in the main X run, 2.56% of the final weight distinguished residues. Only 1.71% of that variation lay within the predicted target. For W, 55.71% of the residual variation reached it. Starting on a single residue produced X and W advances of 1.623 and 7.710. The zero-mean preparation gave 0.258 and 7.222. Matching the initial norms gave 0.291 and 7.456. Starting with all residues equal gave 11.105 and 11.106.

Thus the mobile part of the X pulse is overwhelmingly insensitive to z. An observer tracking the main pulse and an observer tracking the internal distinction can reach different conclusions about mobility. This limits the claim that a particle-like object also transports the multiplication record.

Run python3 run.py using a C++17 compiler. The 26 runs include a sampled continuous-time energy diagnostic with kinetic, edge and logarithmic potential terms. Its largest relative deviation in the main 150-tick side-30 X run was approximately 0.00164. Across all cases it stayed below 0.022. The discrete law is fixed and no time-step refinement is implied. The data are finite-duration simulations with periodic boundaries, without an indefinite stability proof.
