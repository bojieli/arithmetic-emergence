# Can the single scalar carry two photon polarizations?

**The only gapless scalar branch fails the rotation test.** The arithmetic graph supports scalar patterns that rotate like a transverse vector, but they cost a finite frequency even at rest. Adding the R49 gauge field on edges supplies two gapless transverse modes. Its stress response also requires a prescription for how the new energy depends on strain.

## A rotation that preserves the arithmetic

X increments x, Y increments y and adds x to the counter z, and W increments w. The map

    R(x,y,w,z) = (−y,x,w,z−xy)

is a quarter turn on the five-counter graph. It sends X to Y, Y to inverse X and W to itself. The correction to z is necessary. The checker background of the R117 family is invariant. At momentum along W a mode can be classified by its response to this turn. The four possible complex eigenvalues are 1, i, −1 and −i.

A transverse vector has circular components with eigenvalues i and −i. A traceless transverse stress, measured by the pair of components Txx−Tyy and 2Txy, changes sign under the turn. Thus a rotation-respecting readout of an invariant input must have zero transverse vector and zero traceless transverse stress, after projection to the same axial momentum or transverse average. This argument even applies to nonlinear readouts if the entire input history is invariant. It does not force the scalar energy or the longitudinal pressure to vanish.

## Test the scalar before adding any edges

Use the [R117 critical family](../../round117/limit/report.md), retained by [R128](../../round128/control/report.md). The short and fifth link coefficients are K ε² and 1+K−K ε², with K approximately 0.208909. The R128 interaction begins above quadratic order in the action around the checker, so it leaves the tangent spectrum unchanged. In the specified scaling limit the squared rest frequency is D K times the unit-step fast-cell Laplacian eigenvalue, with D approximately 1.00000927. The fifth shifts are identity on the fast cell. Connectedness of the cell makes the constant the unique zero of this Laplacian.

We resolved the 625-dimensional cell by Fourier transforming the counter and w. For each counter character the code constructs the 25-site horizontal incidence matrix and splits its squared norm operator by the four rotation characters. The five fast W momenta contribute their ordinary nonnegative second differences. In the order 1, i, −1, −i the resulting dimensions are 175, 150, 150 and 150. The zero counts are **1, 0, 0 and 0**.

Both temporal quadratures of the massless branch have all their weight in character 1. A physical rotation does not exchange a sample with its time derivative. On the other hand, the combination sin(2πx/5) + i sin(2πy/5) has unit weight in character i. Its conjugate supplies the other character. This neutral doublet has rest frequency 0.537315. The lightest vector-like scalar patterns have rest frequency 0.464672 in the first counter pair. Here “charged” means nontrivial counter-translation character. It says nothing about electric charge.

## Does the scalar interaction measure shear?

On a 10 by 10 by 10 lattice with five counter values we verified the rotation on each actual short, fourth and fifth link. We evaluated the R128 filters at ε=1/4. With P the fiber mean and L the weighted bare Laplacian, use S=(I−L/[12(1+K)])P and B=I−P+S. The tested density is the sum of squared differences of Bu, split equally between the endpoints with weights 0.8 K ε² and 0.2 K ε² on steps one and four. This is the bond factor entering the scalar source, before the other field-dependent factors.

The axial test field with a checker component gave mean density 0.00301542 and zero transverse difference. The two massive sine patterns above gave equal mean density 0.00899960, with transverse bond differences +0.00899960 and −0.00899960. The scalar contraction loses that orientation. Across these and a nonuniform counter wave, the largest error in exchanging the directional densities under the turn was below 7 × 10⁻¹⁸. A directional bond difference is a diagnostic. Measuring a physical stress requires specifying the deformation of the action.

## Independent edge comparison

We rebuilt the [R49 circulation law](../../round49/light/report.md) in the same magnetic cell. There are now three oriented edge components per vertex. G takes vertex differences and C sums weighted circulations along genuinely closed paths. The four eight-step horizontal loop types have weight 2/15, the eight nonzero-area ten-step types have weight 1/200, and the vertical squares have weight one. The potential has magnetic stiffness C* C. Gauge shifts by Gφ are removed and the velocity obeys the Gauss constraint. The computation checks CG directly to 4.2 × 10⁻¹⁶ and rotation covariance of both stiffnesses to 6.0 × 10⁻¹⁵.

At zero axial momentum every zero of the charged edge blocks is a gradient. The minimum positive stiffnesses in counter pairs ±1 and ±2 were 1.033552 and 1.381966 on this tile. At the neutral origin there are three additional global flat components. At axial momentum 2π/50 the longitudinal one becomes a gradient. The two others have rotation characters i and −i, both with stiffness 0.01577059737. More generally each is constant over x, y and z with only an X or a Y component, obeys Gauss exactly and has stiffness 4 sin²(k/2). This gives two independent gapless responses. The scalar and edge frequency units come from different microscopic laws. This comparison makes no speed-matching claim.

## A stress test that a traveling wave alone would miss

For this axial edge sector, write Π for the two transverse canonical momenta and d for the W differences of the two potentials. Choose a unimodular transverse metric h. A possible continuous-time spatial lattice energy at fixed canonical data is

    H(h) = (ΠᵀhΠ + dᵀh⁻¹d)/2.

At h=I this is exactly the axial edge energy. Its continuation off the undeformed graph is an added physical choice. For h=exp(2sJ) measure −dH/ds at zero, taking J first diagonal with entries 1,−1 and then symmetric off-diagonal with entries 1,1. The pair obtained is the traceless transverse strain response in this convention.

At an electric maximum of a standing wave, set d=0 and give Π RMS magnitude one at angle θ. The predicted pair is (−cos 2θ,−sin 2θ). At the corresponding magnetic maximum it reverses. For a single traveling wave the two terms cancel on spatial averaging. The code checked 16 angles by symmetric finite differences of the energy. It used a 50-site traveling wave with spatial differences taken on the lattice. The largest absolute averaged traveling component was below 1.9 × 10⁻¹². A vanishing traveling-wave average alone could therefore conceal the missing stress response.

This is an obstruction for the elementary gapless response of the stated symmetric scalar background. A different ordered phase, a composite excitation, a detector with an externally chosen transverse frame, or a modified action would require its own test. The added gauge variables and their strain coupling are separate assumptions. No coupling to a dynamical metric or gauge-charged matter has been demonstrated.

Run `sh replay.sh` with Python 3 on CPU. It checks the protocol hash, runs the independent cell and deformation tests, and verifies the code and JSON hashes. The [protocol](protocol.md), [implementation](run.py) and results (`results.json`) are included.
