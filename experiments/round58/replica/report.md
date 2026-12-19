# Independent CPU replication of the five-residue slab

The moving signal and its late loss of concentration replicate. **Decoding alone gives the same perfect score on an empty background.** The exact phase law explains why the two observations coexist.

## Protocol and exact reduction

Run `python3 run.py` with a C++17 compiler. The CPU stencil uses double precision. Only the comparison stage reads the archived R57 file `../../round57/slab/samples.txt`, whose SHA-256 is recorded in `results.json`. The archive contributes no fields or estimated centers to the dynamics. Mode 0 uses a moving carrier, 1 a blank with the same detector path, 2 an untwisted graph with the moving carrier, and 3 an additional stationary carrier. The JSON variable t counts steps since the second write. One step is 0.2 time units.

Use periodic coordinates x,y,z modulo 5 and w modulo 500. Write θ=2π/5 and Z=z−by. A positive Y step takes (y,z) to (y+1,z+x), hence Z to Z+x−b. On the flat control the increment is −b. X changes only x. The initial data and writes depend on x,Z,w alone, so pointwise nonlinearities and all stencil steps preserve this reduction exactly. For centered second differences δ the update is

\[
u' =2u-u_{\rm prev}+.04\left[\delta_{5w}u+
\tfrac14(\delta_x+\delta_{(x-b)Z}+\delta_w)u+
(.1\log\max(u^2,10^{-100})-1)u\right].
\]

Here δ with subscript 5w means a displacement of five sites along w. The other long steps are identities. No Fourier truncation or substitution of a target product occurs during evolution.

At t=0 and −0.2 before the 300-step warmup the neutral profile is
\(e^{-.05\gamma^2(r-vt)^2/1.01} q(\gamma(t-vr/1.01))\),
where r is the signed minimum-image coordinate 0.2w, v=0.35 or 0, and γ=(1−v²/1.01)⁻¹ᐟ². Integrate \(q''=(.1\log\max(q^2,10^{-100})-1.1)q\) by RK4 from (1,0). Track the circular centroid of the unperturbed carrier using centered time velocity squared, forward difference squares at steps 1 and 5 weighted by 0.25 and 1, and \(u^2(1.1-.1\log\max(u^2,10^{-100}))\). The blank starts with both levels zero after warmup. Add a displacement \(g\cos θZ\) then two ticks later \(g\cos θ(ax+j)\), with \(g=.01e^{-.05d^2}\mathbf1_{|d|\le4}\) and d measured from the same first-write centroid. All 125 triples a,b,j run separately per mode.

## Why the product phase is exact

For joint fields U the readout on y=0 is
\[
M_{ab}(w)=\tfrac15\sum_{j,x,Z}e^{-iθj}\cos(θZ) U_{abj}(x,Z,w).
\]
The solo A and background fields are independent of Z, and solo B is independent of j. Thus the projection cancels them exactly, allowing an independent implementation without separate baseline runs.

On the twisted graph set x′=x−b. The Y displacement becomes x′ and the A phase index becomes j′=j+ab. By induction through the update,
\[
 U_{abj}(x,Z,w)=U_{a,0,j+ab}(x-b,Z,w),\qquad
 M_{ab}(w)=e^{+iθab}M_{a0}(w).
\]
At b=0 reflection x→−x exchanges the two Y neighbors and takes j to −j in the cosine. Hence \(M_{a0}\) is real and even in a. These identities survive any common real linear aperture in w. The real coefficient can change sign or vanish. They require the specified source symmetry and projection, and impose no localization.

For the integrated value D, abstain at |D|≤10⁻¹². Otherwise decode \(3\operatorname{round}(5\arg D^2/(2π))\bmod 5\). Squaring removes the sign and 3 inverts 2 modulo 5. The ideal distance to a decision boundary is |D|sin(π/10). JSON minimum_margin records |D| before this geometric factor. No noise was added. This decoder needs five phase-calibrated trials. A one-index cyclic error in phase labels rotates D by −θ and destroys every twisted hit without changing any power. Averaging over y with the original z detector suppresses every b≠0 by character orthogonality. The shift and ymean scores implement these exact postprocessing controls. On the flat graph, for a≠0 a translation of x absorbs any j, so M vanishes. Only the five a=0 cases survive.

## Numerical audit

Across 525 archived cases, no decoded value or joint acceptance decision changed. Maximum absolute errors for integrated complex amplitude and projected powers were 1.81×10⁻¹³ and 1.23×10⁻¹⁴ or smaller on the moving twisted carrier, and below 1.53×10⁻¹² and 1.32×10⁻¹² across all archived controls. The largest twisted aperture phase-law residual was 2.57×10⁻¹⁵ or smaller.

Each aperture has radius 5. Centers are the current neutral centroid, the first write center and its reflection of the current centroid, respectively. Define power by summing |M(w)|² over the aperture, independently of the coherent sum D. The joint gate requires a correct decode, moving power above half of the global projected power, above blank moving power and above twice each fixed and reflected power. Stationary mode has no joint gate estimate. These powers describe a selected observable only.

|Elapsed after A|Signs for a=0,±1,±2|Plain phase hits /25|Folded /25|Joint /25|Joint ab≠0 /16|Minimum moving share|
|---:|:---:|---:|---:|---:|---:|---:|
|0.2|++−|15|25|0|0|1.000|
|36|+−+|15|25|25|16|0.763|
|48|+−+|15|25|25|16|0.581|
|60|−−+|10|25|25|16|0.606|
|96|+−−|5|25|25|16|0.597|
|108|+−−|5|25|15|8|0.187|
|120|−−+|10|25|15|8|0.154|

At +0.2 the windows still overlap and every moving |D| is below 0.01. The late failing class a=±2 has signed moving D after removing the product phase of −0.46335, −0.02801 and +0.16171 at +96, +108 and +120. Its respective moving shares are 0.59744, 0.18651 and 0.15431. The power loss persists even when the coherent amplitude rebounds.

At every sample the moving, fixed and reflected windows all decode 25/25 on the twisted carrier, blank and stationary runs. At +96 the blank has a maximum moving share of only 0.00429. All flat runs decode only the five a=0 cases. These controls separate the algebraic phase identity from evidence for transport. The joint gate gives evidence for finite-time concentration under the chosen windows and externally tracked path. The data do not establish permanent binding, single-shot readout, a self-contained detector, or emergence of integer multiplication independently of the encoded graph and source conventions.
