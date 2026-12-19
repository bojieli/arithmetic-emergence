# Delayed readout after an unknown proper grid rotation

## Which sign information is actually accessible?

The answer depends on what the receiver can measure.

1. An isolated packet and a detector neutral under internal translations carry **no accessible central label**. All aggregate intensities and their histories are invariant when the full signal is shifted by any common counter displacement. This obstruction holds even when the spatial axes are known.
2. If only the displacement vector $k(1,1,1)$ is exposed without marks, k and −k are in the same orbit of the 24 proper signed permutations. For example $(x,y,w)\mapsto(-y,-x,-w)$ has determinant +1 and reverses the common direction. Uniformly randomizing the grid orientation makes these two displacement distributions identical. At most the three classes 0, ±1, ±2 are distinguished. The ceiling is 17/25 correct for the full signed operand suite with a perfect class detector. This orbit argument concerns the displacement alone. It is not a no-go for a receiver supplied with another correlated vector, a pilot, or a temporal reference.
3. An unchanged coherent pilot co-rotating with the signal supplies extra information even when the receiver has no marked spatial axis. The scalar antisymmetric pairing of the field with the pilot's time derivative can reveal the sign. This uses a common time direction and internal registration. It is a different experiment from measuring isolated intensities.

Let U=(u,p) denote a through pilot consisting of real field and centered velocity with their internal means removed. Let V=(v,q) be the corresponding signal. All detector inner products are sums over the same moving sphere of radius 6 and all internal sites. Define

$$C=\frac{\langle u,v\rangle+\langle p,q\rangle}{\|U\|\|V\|},\qquad J=\frac{\langle u,q\rangle-\langle p,v\rangle}{\|U\|\|V\|}.$$

These quantities can be obtained by aggregate polarization measurements, provided the two arms can be combined coherently. Both are invariant under any common permutation of the sampled sites. Neither requires resolving the three individual central characters. C is an even autocorrelation when $V=S^kU$ for the shift $S:(z_1,z_2,z_3)\mapsto(z_1+1,z_2+1,z_3+1)$. J is odd by orthogonality of S. The receiver chooses $|k|\in\{0,1,2\}$ by the nearest $\cos(2\pi |k|/5)$ to C and chooses the sign by J. The orientation-sensitive benchmark uses C and the analogous correlation with $SU$ prepared using the transmitter's oriented unit words. It chooses the nearest of five ordered cosine pairs at k and k−1.

For a pure traveling harmonic $u=A\cos\theta$, $p=-F A\sin\theta$ and its counterpart shifted by phase $-2\pi k/5$, one finds

$$C=\cos(2\pi k/5),\qquad J=\frac{2F}{1+F^2}\sin(2\pi k/5).$$

A standing wave whose field and velocity are proportional has J=0 instead. Reversing the signs of both velocities flips J while preserving C. An uncalibrated temporal handedness therefore creates an ambiguity even in this pilot design. The full nonlinear packet can have higher harmonics and nonuniform local phases, so nonzero J of the predicted sign at a later time is empirical.

## What was computed

[Protocol](preregister.md) and [additional controls](mechanism.md) were frozen separately. Use the [R54 vector model](../../round54/vector/report.md) with side 30, spacing .2, nearest strength .25, unit long steps, timestep .2, launch speed .35 and equal mixture. This gives 421,875,000 real field samples per slice. Each trial evolves both arms independently on the full nonlinear graph. The operand-free through pilot does not receive any word. The signal and its previous slice are transformed by twelve directed powers in the YW, WX and XY planes. In each plane the sequence is first direction to power a, second to power b, then the inverse powers in the same order.

* **Contiguous application.** Apply the complete word at t=10 to the already moving field. Since the result is the common central displacement by $ab\bmod5$, one run for each b at a=1 exhausts the five permutations per direction. Fixed readout at t=60. Each of the 25 signed pairs is scored by exact equivalence using explicit path walks.
* **Staggered application.** Apply one power at t=10, the next at 11 and so on through 21. An exponent of zero still uses its slot. Evolve freely between powers. Run all 25 pairs in X and the five b values at a=1 in the body diagonal. No reduction by product is justified here.

The moving aperture is centered at the prescribed velocity times time. Only scores at 60 are primary. To check transport on each arm separately, require over half its non-neutral power and more than one quarter of its initial total non-neutral power in the aperture, and a circular unwrapped centroid within 2.1 physical units of the prescribed displacement 21. At the receiver these checks are separate from estimating the phase. The diagnostic estimates of position and tag amplitude are never passed to the phase classifier.

A proper signed permutation R preserves the cross product, so rotating x, z, the transmitter paths and the moving aperture together preserves the graph, dynamics and all displayed scalars by conjugacy. [symmetry.py](symmetry.py) checks all 24 group elements in shuffled order, 18,000 elementary step identities and 375,000 explicit relabelings of a two-arm integer test field. This covers a random proper grid rotation by an exact argument. We did not count the 24 relabelings as independent nonlinear trajectories. Rotating the signal alone relative to the pilot is a different alignment problem.

## Why pausing can change the answer

Write $A=\sum_i(T_i+T_i^{-1}-2I)$ for the nearest stencil. Acting on a delta impulse, $[A,T_j]$ produces differences on the four distinct visible endpoints arising from the other two axes and their inverses. In each difference the two counter addresses differ by a nonzero unit cross product. All eight contributions are mutually orthogonal. Thus $\|[\kappa A,T_j]\delta\|^2=8\kappa^2$ for a unit delta. On the other hand each fifth power commutes with every generator, and the pointwise nonlinearity commutes with all permutations. Removing nearest coupling restores exact commutation of free evolution with every intermediate step. This predicts a causal difference between the two rules even if their freely propagating packets look alike.

With nonzero coupling there is no identity that makes staggered applications act solely by the completed displacement. Output distortion can carry information about the particular input word even when its nominal product is zero. The isolated-packet blindness theorem does not apply to such a distorted signal.

## Numerical results

All reported counts refer to fixed t=60. The sign-reversed column changes both velocity signs in the scalar pairing, with no retraining.

| Motion and timing | Cases | C alone | C and J | Oriented pilot | Reversed J | Both arms transported |
|---|---|---|---|---|---|---|
| X, contiguous | 25 | 17 | 25 | 25 | 9 | 25 |
| Body diagonal, contiguous | 25 | 17 | 25 | 25 | 9 | 25 |
| X, staggered | 25 | 7 | 5 | 1 | 11 | 25 |
| Body diagonal, staggered | 5 | 1 | 1 | 0 | 2 | 5 |

For contiguous X propagation the measured J for ±1 and ±2 was ±.84943 and ±.52492 respectively. The smallest nonzero absolute J across the two directions was .52491 or greater. The largest integrated squared difference of visible means was below $4.22\times10^{-29}$. The unknown grid rotation cannot erase this temporal sign, but reversing the temporal reference does.

All the staggered carriers and tags passed the individual transport checks. Nevertheless, even nominally zero products can have different responses. At a=−2, b=0, the signal's total tag power was 2.47 times that of the pilot, $C=.133$ and $J=-.679$. The stationary word a=b=0 left the arms identical. Across the staggered X trials the maximal squared visible-mean difference was $4.87\times10^{-8}$. The loss of label fidelity is separate from loss of spatial localization.

In the secondary study we selected the five b values at a=1 plus a witnessed failure (−2,−2). Without nearest hopping, holding the launch data fixed, both pilot methods recovered all six at a one-unit gap. At and after t=21 the arms then agree in total tag power to relative tolerance $10^{-10}$ and in visible means to squared tolerance $10^{-20}$. The smallest nonzero |J| fell to about .045, so the temporal margin changed even as the algebraic commutation became exact. With the original coupling and gap .2, both methods recovered 5/6. The selected (−2,−2) case remained wrong. This targeted follow-up is not a general reliability estimate.

The [sparse check](shifts.py) verifies the operator obstruction for 375 directed unit actions per stencil. The results show a conditional signed readout under a common pilot and an exact mechanism for preventing staggered dynamical distortion. The sign is unavailable to genuinely unreferenced, translation-neutral observation of the isolated central word.

## Reproduce

Run `python3 run.py` and `python3 mechanism.py` to recompute primary (`results.json`) and secondary (`mechanism.json`) summaries. `python3 gpu.py` and `python3 mechanism.py --launch` also regenerate the trajectories on the authorized CUDA host using device 3 only. The secondary script changes only the evolution coefficient or the operation schedule as indicated. It retains the nominal launch frequency. Seven working arrays require about 23.63 GB in decimal units. The detector receives centered velocities from adjacent time slices for every case.

The 32 columns are axis, a, b, nominal gap flag, time, two whole-box tag powers, two aperture powers, real and antisymmetric inner products, plus- and minus-oriented pilot correlations, field-only cross and two field powers, squared mean difference, six pilot and six signal circular first-moment components, two neutral powers and a reserved zero. The secondary one-step files use the staggered flag with the schedule changed to a single timestep.
