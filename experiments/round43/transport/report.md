# Does a moving packet transport its internal label in two, three and four dimensions?

At matched initial energy, a weakly tagged three-dimensional packet advanced 10.27 sites along X while its internal contrast moved only 0.50 sites. Along W the whole packet advanced 10.38 sites and the tag moved 8.28. Four dimensions gave the same directional pattern. Even in two dimensions a residue-uniform packet moved 11.59 sites along X. The extra commuting direction supports tag transport in this experiment. No result selects exactly three dimensions.

## Model and energy matching

Use the real logarithmic update with spacing one, time step 0.2 and positive graph Laplacian L,
$$
u_{j+1}=2u_j-u_{j-1}+0.04F(u_j),\qquad F(u)=-Lu-u+0.1u\log u^2.
$$
Use zero at zero for the logarithmic product. Every base cycle has length 30 in the main runs. X advances x. Y advances y and adds x to the residue z modulo five. In d = 3 add an independent W cycle. In d = 4 add a second independent axis. The number of neighbors is 2d. Axes X and W are compared within both larger models. An untwisted control suppresses the residue shift, leaving five disconnected sheets. This control tests the importance of the shift but also changes connectivity.

Set $v=0.4$ and $\gamma=1/\sqrt{1-v^2}$. In the first two or three directions let s be the signed periodic axial displacement and b the squared transverse distance. Prescribe a common launch profile from the function
$$
U(t)=A[1+\epsilon(5\mathbf{1}_{z=0}-1)]
\exp[-0.05(b+\gamma^2(s-vt)^2)]a(\gamma(t-vs)),
$$
where $a''=a(0.1\log a^2-1.3)$, $a(0)=1$ and $a'(0)=0$. Use the fourth-axis factor below when d = 4. This is a common preparation, with no retuning of oscillator frequency by dimension. Use $\epsilon=0$ for an untagged wave, 0.08 for weak modulation and 1 for a single-residue launch. The label is the residue of the excess. Changing that label cyclically shifts all five traces by symmetry.

Take $u_0=U(0)$, $P=U'(0)$ and set $u_{-1}=u_0-0.2P+0.02F(u_0)$. This makes the centered initial velocity exactly P. Adjust the common multiplier A by bisection so the initial energy diagnostic is 100 in every principal comparison,
$$
E(u,P)=\tfrac12\left(\|P\|^2-\langle u,F(u)\rangle+0.1\|u\|^2\right).
$$
Rescaling unit data by A gives $E(Au,AP)=A^2(E(u,P)-0.1\|u\|^2\log A)$. Matching uses the actual graph of each run. Across all 59 runs the largest relative initial mismatch was below $10^{-12}$. The explicit update does not conserve E exactly. Over ten-tick samples its relative variation from the initial value remained below 1.31%. Equal E fixes neither the amplitude nor the momentum. The adjustment changes the nonlinear evolution, which is one reason for including the additional normalization test below.

## Transport and readout

At tick 150, or 30 time units, the target is axial position 12. Use the same axial slab within three steps of that position in each dimension. Weights are $u^2+P^2$ with centered velocity. Total weight sums over residues. Tag weight subtracts the uniform part at each point, leaving $\sum_z[(u_z-\bar u)^2+(P_z-\bar P)^2]$. The tag fraction in the slab is relative to **all surviving tag weight**. It is not a fraction of the original energy. Both centroids are circular first moments, reported as signed positions relative to the launch center. Coherences and a separate radius-five ball metric are saved. The axial metric avoids conflating an extra transverse direction with axial lag.

* Uniform X launches in d = 2, 3 and 4 have whole-packet centers 11.59, 10.49 and 9.60. Their axial slab fractions are 94.82%, 85.44% and 71.08%. W and X agree for uniform launches in the two larger examples.
* With weak modulation, whole-packet X centers are 11.44, 10.27 and 9.41. Tag centers are 0.18, 0.50 and 0.36. The fractions of tag weight in the slab are 1.49%, 0.81% and 1.06%. The surviving tag accounts for only 2.62%, 3.41% and 2.87% of the full final weight.
* In the same three- and four-dimensional systems, weakly tagged W launches give tag centers 8.28 and 7.77 with 44.58% and 41.30% of tag weight in the slab. The whole field has centers 10.38 and 9.52. Thus the W tag also lags.
* With a single-residue launch, W retains 31.21% and 25.67% of tag weight in the slab, whereas X retains 1.39% and 0.80% in d = 3 and 4. At initial energy 25 the W values are 36.28% and 27.10%, with X below 1.20% in both.
* Removing the twist raises the weak-tag X fractions to 95.40%, 90.57% and 80.64% in successive dimensions. W and X agree in the untwisted control. Thus the suppression is linked to the residue coupling. A universal claim about all noncommuting moves would exceed these tests.

A changing variance need not encode a readable label. We therefore computed the minimum Euclidean distance between the full predicted responses for different residue labels inside the axial slab. Use both field and velocity at tick 150 and divide by the square root of the initial energy. Cyclic symmetry leaves only shifts by one and two to check. With weak modulation the X and W distances are 0.03123 and 0.22353 in three dimensions, and 0.03196 and 0.20820 in four. This requires a detector resolving individual residues and the complete slab. A detector averaging the five residues cannot distinguish cyclic shifts at all. These distances are template separations, without a noise or receiver model.

## An exact extra-axis control

For the fourth axis use the positive normalized profile h obtained as in round42/select by iteration of
$$
L_4h-0.1h\log h^2=Jh,\qquad \sum_s h_s^2=1.
$$
Here $L_4$ denotes the ordinary positive cycle Laplacian in the added direction. With field $u_t(x,y,w,z)h(s)$ the four-dimensional equation reduces to the three-dimensional one with additional force $-Ju_t$. This follows by expanding the logarithm of the product. The full energy is also exact in the reduction, with the added quadratic term $J\|u\|^2/2$. No internal residue sector is removed. We restrict the fourth direction to this stationary transverse shape, which cannot assess perturbations that deform it.

In fact multiplying **any** three-dimensional solution by $e^{5J}h(s)$ cancels the force shift entirely. Its axial profiles are identical after normalization. Its energy is multiplied by $e^{10J}$. At length 30 this factor was 15.13911. Starting the four-dimensional run at energy 1,513.911 instead of 100 reproduced the three-dimensional energy-100 weak-tag X and W centroids, axial fractions and scaled template separations within $1.5\times10^{-13}$. Thus one can embed the same transport record with an extra spatial direction at a changed normalization.

We also compared a direct full four-dimensional calculation including all five residues with the reduction at length 20 for a single-residue X launch through 30 ticks. The absolute differences in sampled metrics were below $3\times10^{-11}$. Enlarging the main length from 30 to 40 changed the weak-tag axial fractions by less than 0.0003 in absolute terms. The simulations test prepared profiles for a finite interval. They do not establish robust particle identity, equilibrium stability or unique dimension selection.

Run python3 run.py with packet.cpp and a C++17 compiler. The file results.json stores the traces, with axis 0 denoting X, axis 2 denoting W and twist 0 denoting the disconnected control. A second run reproduced the output byte for byte.
