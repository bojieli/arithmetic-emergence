# Does the multiplication rule help a packet move?

**The packet travels without it.** With no variation over the five internal residues, the graph with multiplication and the graph with commuting moves give exactly the same evolution. With the weak variation used in round 38, removing the multiplication rule increased the fraction reaching the predicted region from 84.02% to 87.07% along X and from 85.44% to 87.07% along W. The arithmetic connection affects transport, but the localized motion in this test does not require that connection.

## Intervention

Use x and y modulo 30, w modulo 31, and z modulo five, with larger checks at 40 and 41. X increments x, W increments w, and Y increments y and adds $j(x)$ to z. Use both directions of each move. Keep two identical starting frames at every paired comparison and the same real update
$$
u_{t+1}=2u_t-u_{t-1}+0.04\left[\sum_{a\sim i}u_t(a)-7u_t(i)+0.1u_t(i)\log u_t(i)^2\right]
$$
with zero logarithmic product at zero. There are four graph choices.

* Arithmetic uses $j(x)=x$ modulo five. An a by b rectangle shifts z by ab modulo five.
* Flat uses $j(x)=0$. The graph separates into five ordinary three-dimensional tori. This intervention also changes connectivity.
* Matched uses $j(x)=0$ at multiples of five and one elsewhere. The graph stays connected because some unit squares shift z by one. The shift now varies with x. The rectangle rule no longer measures the product with a uniform sign. This control preserves the pattern of zero and nonzero Y shifts.
* Constant uses $j(x)=1$. The moves commute. Relabeling $z'=z-y$ makes this graph flat, but the prescribed residue pattern then varies with y. This checks the role of the preparation relative to the chosen labels.

For the stated preparation every nonzero shift gives the same starting edge overlap summed over z. At each column it permutes the four equal background entries relative to the excess. Thus the matched and arithmetic graphs also agree in the initial gradient contribution. The full starting energy diagnostics agree within relative $10^{-12}$. For ε = 0.08 the arithmetic graph starts with 1.35% and 1.70% more diagnostic energy than the flat graph in X and W respectively.

## Preparation and readout

Reproduce the round 38 continuum-inspired real launch with speed 0.4 along X or W. For signed periodic axial position d and squared transverse distance b the frames at physical times −0.2 and zero are
$$
u=A_z e^{-0.05[b+\gamma^2(d-vt)^2]}a(\gamma(t-vd)),\qquad
a''=a(0.1\log a^2-1.3),\quad a(0)=1,\quad a'(0)=0 .
$$
Here $\gamma=(1-v^2)^{-1/2}$ and $A_z=1+\epsilon(5\,\mathbf1_{z=0}-1)$. The sweep uses 0, 0.005, 0.01, 0.02, 0.04, 0.08, 0.16, 0.32 and 1. The residue mean is fixed at one. A further series divides by $\sqrt{1+4\epsilon^2}$ to hold summed squared launch amplitudes fixed. Another uses (1,0,0,0,0), matching the single-residue control of round 38. No projections are applied during evolution.

After 150 ticks the target is a ball of radius five centered 12 sites from the origin along the launch axis. The fraction uses the weight $u_t^2+[(u_{t+1}-u_{t-1})/0.4]^2$ summed over all residues and normalized by the total at that tick. It measures concentration at the predicted location. It is not a conserved energy. We separately track an unwrapped circular centroid using that weight, and a second centroid using the residue-averaged field and averaged velocity before squaring. The latter discards direct contributions of residue variance.

## Why the effect vanishes

Each edge between neighboring base points permutes the five residues. Averaging over z therefore commutes with taking the neighbor sum. For a linear force the averaged field obeys exactly the same ordinary three-dimensional equation on every graph, even for arbitrary residue-dependent initial data. We measured agreement of the linear mean centroids to within $9\times10^{-15}$ over the whole time record. For the nonlinear force, the average of $u\log u^2$ depends on the distribution around the mean. If the initial frames are uniform in z, uniformity persists by induction and the nonlinear trajectories also agree exactly.

With ε = 0.08, the flat X centroid at tick 150 is 11.1669 and the arithmetic centroid 10.9582. The mean-field centroids are 11.1105 and 11.0441. For W the full centers are 11.1675 and 11.0021 and the mean centers are 11.1112 and 11.0670. At ε = 0.02 the differences in mean centers shrink to −0.00544 for X and −0.00369 for W. At zero they vanish. The direction of the change in the mean-field estimate can reverse at ε = 0.32, when very little of the final flat field remains in its mean component. A strictly monotone centroid law is unsupported.

## Controls and limits

On the matched graph at ε = 0.08, target fractions of 83.43% and 83.79% were slightly below the arithmetic graph in X and W. The constant graph gave 82.64% in both directions. Among these connected or label-shifted controls, the arithmetic graph can do better. The flat comparison alone cannot isolate a specific benefit or penalty of multiplication as opposed to the way the field traverses different residues.

The flat nonlinear X packet reached 87.07% versus 14.04% after removing only the logarithmic term. The corresponding arithmetic results were 84.02% versus 13.63%. For W the nonlinear and linear fractions were 87.07% and 14.02% on the flat graph, and 85.44% and 14.71% on the arithmetic graph. The nonlinear force has a much larger effect than the arithmetic intervention at this modulation.

The larger graph gave 87.07% versus 84.02% in X and 87.07% versus 85.44% in W, flat first. Normalizing the launch amplitudes across the sweep also preserves the weak-modulation conclusion. In the unit single-residue preparation, the flat graph gave about 87.05% in X and 87.06% in W. The arithmetic graph gave 13.91% and 39.83%. This response is highly preparation-dependent.

Run python3 run.py with a C++17 compiler. The 68 simulations include paired contrasts and full five-tick samples. The maximum sampled relative drift of the continuous-time energy diagnostic across all cases was below 1.41%. The update and the periodic domains are supplied. These tests concern finite-duration transport and cannot establish permanent particle stability or the microscopic origin of localization in nature.
