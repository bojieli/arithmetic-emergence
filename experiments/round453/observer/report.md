# R453 | How many detectors does an internal observer need?

One **fixed detector** suffices for both positive examples below. The critical resource is which states the observer can prepare. I found a pair of homogeneous quartics respecting the full 10,000-element graph permutation group with identical linear response and identical *nonlinear* response to every single-site drive from the uniform vacuum. Even observing the entire cell would leave that ambiguity. Two carefully placed sources and one detector resolve it. Independent component sign symmetry is the extra assumption lost in this example.

## Invisible interaction

Use the full 625 cell with orig and write a site as (u,w) with u a Heisenberg vertex. The extra, nonnegative potential in canonical cell normalization is

    A_u = Σ_w exp(2πiw/5) X_(u,w)
    B_uv = Im(A_u conj A_v)
    V' = κ/2 Σ_{unordered adjacent u,v} B_uv²

A global w shift multiplies each A by the same phase. Reflection conjugates them. Heisenberg graph automorphisms relabel edges. These operations include all generators established in R442. The extra quartic retains global reversal but can change at independent sign flips. A vanishes at any uniform background, so this deformation has zero Hessian there. It is an alternative law, not evidence the original model dynamically generates this term.

Take any drive history at a single fixed component from the uniform state at rest. Reflection in the w-plane through that component fixes the drive. The solution therefore remains even under that reflection. All A lie along a single real line in the complex plane, so all B and the whole extra force vanish. This holds even for multiple sites in the same w-plane. A movable actuator that drives two different planes before reset counts as two addressed sites. A detector that perturbs the fields also supplies an input.

For two adjacent Heisenberg sites u,v, displace (u,0) by a and (v,1) by b. At a detector at (u,0) the change in initial acceleration is exactly −κab² sin²(2π/5). One such measurement suffices to identify the only free coefficient in this specified class, provided the known baseline is available. The formula does not recover a general unknown quartic.

### Verification

* Every single-site and same-w test at t=2 produced zero numerical difference across all 625 components, for three amplitudes and both dt=1/64,1/128. Full readout is used only for verification. Inference sees the identity component.
* At κ=.25, a=b=1/8 the detector read a difference of −0.0003489111 at dt=1/64 and −0.0003489092 at dt=1/128. Reducing amplitudes to 1/16,1/32 yielded −4.6620×10⁻⁵ and −6.0274×10⁻⁶. Exponents 2.904 and 2.951 approach the predicted cubic law.
* Recovering κ from the initial acceleration gave 0.24999999999999745. Using only the detector displacement at t=1/16,1/32, dividing the change by t²/2 and extrapolating away O(t²), gave 0.25000104, 0.250000216, 0.250000032 for dt=1/256,1/512,1/1024. This assumes noiseless resolution of a displacement of order 2×10⁻⁷.
* On an independent seven-site profile at t=4, the baseline detector signal was −0.1380962390 and the modified one −0.1381827040. The discrepancy of prediction relative to their **difference** fell from 3.61×10⁻⁶ to 1.27×10⁻⁷ as the inference step shrank. Truth and prediction use the same dt=1/256. Changing this evaluation step from 1/128 to 1/256 changed the difference by about 9×10⁻⁶ relative. This is a conditional parameter test, without a continuum-accuracy claim.
* An independent energy derivative check showed absolute error 1.23×10⁻¹⁰ at step 10⁻⁶. Translation, reflections and axis exchange preserved the added energy to 2.3×10⁻¹⁶.

## Control keeping independent signs but relaxing translation symmetry

The initial experiment added a single mirror edge κ(X_i²−X_j²)²/8 between opposite neighbors of the detector. It is invisible to symmetric drives at all orders. It does change the full Hessian, but the **detector row of every linear moment** stays unchanged. Indeed the unperturbed matrix preserves reflection-even vectors including the detector basis vector, while the added matrix annihilates that subspace. Symmetry of the matrix then proves the row claim. Fourteen numerical powers agreed exactly. An analogous edge along x is an independent orientation control. No isospectrality between those orientations is assumed.

At displacement 1/8 on one w neighbor, the even part of the detector change at t=2 was −2.32138×10⁻⁴ with successive exponents 1.991 and 1.998. Exciting an x neighbor instead produced exactly zero difference. Exchanging the defect orientation exchanged this selectivity. The local t⁴ coefficient −κ(X_i²−X_j²)²/384 identified κ to 0.24996874 at dt=1/1024. Held-out nonlinear difference error was 0.0143%, improving from 0.0387% at dt=1/512. These calculations use the known baseline and have no noise added.

## Transitive sign-even positive case

With known independent sign symmetry, homogeneous quartic potential, calibrated vacuum, left translations and labeled actuator access, only one Hessian row is needed. A general symmetric left-invariant matrix is determined by 312 inverse-pair weights and the diagonal fixed by zero row sum. The detector at the identity records acceleration changes from ±1/16 displacements at a representative of each inverse pair. The odd difference divided by twice the amplitude gives minus the off-diagonal entry exactly. All 312 weights therefore need only 312 paired scalar responses. This count is sharp for scalar measurements linear in the weights of this unrestricted left-invariant class by rank. Additional permutation symmetries or resolved time series change the count.

I randomized all 312 pair weights around orig and added independent Gaussian noise RMS 10⁻⁷ per acceleration. Maximum off-diagonal error was 3.60×10⁻⁶. On a held-out dense initial displacement at t=2, one detector read 0.06619224 versus predicted 0.06619698, a 7.17×10⁻⁵ relative error. This is a single seeded demonstration.

## Scope and replay

These are continuous-time local field laws tested on a uniform spatial slice with canonical kinetic coefficients. No hypothesis is made that an internal observer can manipulate individual microscopic labels. Modes inaccessible to available controls can hide interactions permanently, even in highly symmetric cells. A useful next test would constrain preparations to freely propagating packets and ask which symmetry-breaking source combinations actually occur.

Run `sh run.sh` in this directory, setting PYTHON to a Python with NumPy if needed. Files experiment, invisible, transitive and verify each have a .py implementation and .txt output. The base force imports ../../round443/inverse/world.py. The appended protocol records which extensions followed the first result.
