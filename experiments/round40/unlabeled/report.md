# Products from an aggregate detector and a common hidden seed

**All 25 ordered pairs of inputs from −2 through 2 can be decoded without choosing or reading a residue.** Five visible source positions supply the references. A single aggregate reading suffices after a reusable calibration if the horizontal origin is known. A second test at the local origin removes an unknown horizontal offset. The result identifies a product relative to the marked visible axes. No aggregate experiment with this seed can identify the absolute sign of the hidden unit.

## What the apparatus can do

Use the round 38 graph with x,y modulo 10, w modulo 9 and residue r modulo 5. X and W advance their own coordinates. Y advances y and adds x to r. Use the same update on every vertex, with $H=0.04$,
$$
u_{t+1}=1.72u_t-u_{t-1}+H\sum_{\mathrm{neighbors}}u_t+0.004\,u_t\log(u_t^2).
$$
The last term is zero at zero. Start from two zero frames. Before any update a source can add a real amplitude at a specified visible site. All sources use the **same unknown** residue $r_0$, with no residue switch. A detector sees only the sum over all five residues at a visible site. The code also tests a different, site-dependent seed model below.

Assume visible signed displacements, a common time base, controlled amplitudes and a known period five. The main runs use a single prepared sequence of timed injections and a single observed value at tick six. There is no adaptive feedback. This is an encoded experiment. The preparer supplies a and b as visible offsets and uses b in timing. The decoder receives neither input.

## Why copying the old pair of sources is insufficient

Two equalized fronts arriving via horizontal and vertical segments from $(0,b)$ and $(a,0)$ reach $(a,b)$ with respective shifts zero and ab. With a common seed the mixed contrast, defined as the joint reading minus both isolated readings, tests only $ab=0\bmod5$. Nine cases give the positive level, sixteen the same zero. This is a limitation of that particular timing and contrast.

A stronger ambiguity holds for every time history. Replacing every latent coordinate by $r'_0+c(r-r_0)$ for any unit c modulo five conjugates the original graph to one with shift cx. It preserves all allowed sources up to the unknown seed and all aggregate detectors. Thus even unlimited aggregate records cannot distinguish x from −x or 2x as the numerical increment in an externally named hidden coordinate. The code checks all three raw readings for every input against both relabelings. In particular, recovering the sign of an arithmetic answer relative to visible axes does not calibrate the orientation of that hidden coordinate.

## Five visible origins generate an ordered reference

Place the detector at $(a,b,0)$, suppressing w below. For a path distance L inject at tick $5-L$ with amplitude $H^{5-L}$. Each shortest path then contributes the same $s=H^5$ at tick five.

* Put the test source at $(a,-1)$ with $L=|b+1|$. Its vertical front gains $a(b+1)$.
* For $d=0,1,2,3,4$ put a reference at $(a-d,b-1)$ with $L=d+1$. There are d horizontal steps and one vertical step. The latter can occur at any of the columns $a-d,\ldots,a$.

The reference fronts therefore supply $5-j$ copies of the shift $a-j$ for $j=0,\ldots,4$. The test meets the bin with
$$
j=-ab\bmod5.
$$
This uses propagation through all shortest orders of the moves, without any prescribed sequence of residue permutations. At the chosen separations no shorter wraparound path competes.

At the first tick after arrival, the mixed contrast from a coincidence with c copies is
$$
L_c=0.008s[(c+1)\log(c+1)-c\log c].
$$
The five values increase strictly. For $c=1,\ldots,5$ they are approximately 1.136, 1.564, 1.843, 2.050 and 2.215 in units of $10^{-9}$. The signal normally equals $L_{5-j}$. There is one additional contribution for $j=0$ and $b\ge0$. Then the test and all five matching references also coincide at the penultimate point of the same last vertical edge. Their earlier nonlinear excess propagates one step, adding $L_5$ by homogeneity of the excess. The decoder accepts either level for zero product.

To see exhaustiveness, reaching the detector one tick after a shortest arrival permits at most one on-site delay on a causal path. The previous-frame term costs two ticks. A mixed on-site term must lie on shortest paths from both sources and happen when both leading fronts reach it. The only common visible sites are the endpoint and, in the indicated direction, its vertical predecessor. Other hidden shifts do not mix there. This proves the level rule for the chosen layout. Reflecting the reference positions to $(a+d,b-1)$ reverses the known sign of j and works equally well.

## One reading, calibration and integer range

The reference-only aggregate is independent of the detector coordinates. Translating x by a constant changes the Y shifts by that constant, which a residue offset proportional to distance from the common reference row removes. The offset is single-valued because five divides ten. A single reference-only trial gives $R=1.1831850223013825\times10^{-5}$. The isolated vertical test contributes
$$
U_L=s\sum_{i=0}^L [1.72+0.008\log(s/H^i)] .
$$
Indeed a one-tick delay can be inserted at each point of the unique vertical path. No extra one-edge detour can replace the delay on this short path. Match the raw reading to $R+U_L+L_c$ for $L=0,\dots,3$, including the doubled zero level. The measured values agree with their templates within $1.55\times10^{-21}$. The label is $-j\bmod5$ and all 25 are correct.

The measured duration class leaks extra information. For even L the possible integer products lie in $\{-2,-1,0,1,2\}$. For odd L they lie in $\{-4,-2,0,2,4\}$. Each set has distinct residues, so the same readings also unwrap all 25 **ordinary signed products**. This range extension comes from timing and the bounded operand prior. A residue alone cannot distinguish 1 from −4.

## Which origins can be unknown?

Translating all y coordinates is harmless. Translating x by an unknown offset o changes the decoded residue to $(o+a)b$. A second launch with the same b at the visible local zero gives $ob$. Subtract the two decoded residues modulo five before unwrapping. Across five offsets and all signed inputs this succeeds on 125 of 125 cases. Uncorrected residues are right on 45 of 125. No hidden reference is needed. The extra trial is part of the resource cost.

For one random site-dependent seed assignment, the common-seed contrast decoder gives only 7 of 25 correct. The experiment does not rule out other calibration methods for that setting. The parity-dependent Y shift gives 9 of 25 correct with six abstentions. The flat control gives 9 of 25. Dropping the logarithmic interaction makes all mixed contrasts vanish and the contrast decoder abstains on every case.

## Measurement precision

The table gives correct modular readings out of 12,500 seeded trials at each independent Gaussian error per raw reading. The contrast uses three noisy measurements. The single reading assumes an exact reusable reference calibration.

|Standard deviation|Three-reading contrast|Single calibrated reading|
|---:|---:|---:|
|$10^{-11}$|12,500|12,500|
|$3\times10^{-11}$|12,232|12,486|
|$10^{-10}$|9,139|10,865|
|$3\times10^{-10}$|6,233|7,640|
|$10^{-9}$|4,444|5,765|

Run python3 run.py. The simulation restricts updates to the exact backward light cone of the detector. The smallest adjacent nominal contrast difference is about $1.65\times10^{-10}$. Errors in source amplitudes, timing or reference calibration could therefore matter even with a precise detector. The test establishes a conditional readout using geometry, timing and nonlinear interference. It does not derive those measurement resources from the graph alone.
