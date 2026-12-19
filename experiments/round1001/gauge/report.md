# R1001 | Centering a localized body on the arithmetic walk

**Use a per-label gradient-weighted mean for the body corrector when the target is a prepared smooth profile.** It removes the rigid translation component in the initial displacement and velocity, and it leaves the detached drive unchanged. Pinning the primitive to zero at the body center increases the reflection-odd field norm by a factor of 1.46–2.09 across the nine launches. The box average already works nearly as well as an unweighted average over the initial support. None of these choices removes most of the dependence on word position.

## Why the additive constant matters

Let D=hχ with D(j+1)−D(j)=h(c²/dⱼ−1) for each label. Choose the original box mean zero as a reference. Write the uncorrected launch as X=(U,V) for displacement and velocity, and G for the centered axial derivative of both fields. The linear body correction is (D−b)G with one physical-length constant b per label. A change of b is a first-order translation of that label. The graph couples labels at a common site, so relative translations can change graph energy.

Use squared norm U²+2V² with cylindrical volume weights and a first radial half-cell. The factor 2 is the reciprocal mean graph diagonal, a fixed scale common to all clocks. For each label let W(j) be the radial integral of the squared norm of G. Then

    b* = Σ W(j) D(j) / Σ W(j).

The squared error from the target is the minimum plus (b−b*)²ΣW. Because X is even and G odd, the reflection-odd squared error has the same minimizer. Changing the corrector by an arbitrary constant changes b* by that constant and leaves the prepared launch invariant. A label with zero gradient needs no correction. This preparation uses known target profiles and does not derive the matter state. It minimizes a specified field norm, without optimizing the energy or the dynamical residual.

## P launch at the production box size

R969 uses h=.04 with body at emitted vertex 32500. R990 uses the same h at 65000. R985 uses h=.02 at 65000. The half-box corresponds to the full 720 run. This matters because the box mean also changes with run duration. All rows use radial spacing 2. The projected shift is RMS of b*−b across labels with weights ΣW. The odd norm is relative to the target. Energy is in ppm of that same target's energy on uniform axial bonds c². Flux error compares dⱼ ΔU_corrected/h with c² ΔU/h in the same volume norm.

| Round | Centering | Shift RMS | Odd norm | Energy ppm | Flux error |
|---|---|---:|---:|---:|---:|
|969|Box|.01774|1.006%|−754|5.51%|
|969|Support ±96|.02323|1.010%|−752|5.48%|
|969|Center pin|.19975|1.546%|−534|6.79%|
|969|Weighted|0|1.001%|−756|5.56%|
|990|Box|.06856|1.111%|+1036|7.45%|
|990|Support ±96|.06727|1.108%|+1036|7.43%|
|990|Center pin|.35272|2.323%|+1867|8.68%|
|990|Weighted|0|1.035%|+1006|8.18%|
|985|Box|.00947|.507%|+150|3.66%|
|985|Support ±96|.01126|.509%|+150|3.65%|
|985|Center pin|.15196|1.028%|+310|5.01%|
|985|Weighted|0|.504%|+150|3.69%|

Across W, M and P the support mean changes energy by at most 1.80 ppm relative to box centering. Weighted centering changes it by up to 30.53 ppm, pinning by up to 831 ppm. The weighted correction increases the flux error slightly in every case. At R990 P it is .73 percentage points higher. Omitting the corrector altogether gives a 159% flux error for P at coarse spacing. See all scores (`summary.txt`) and components (`scores.txt`). The energy includes the original quartic potential with graph averaging, axial bond differences and a positive nearest-neighbor radial gradient quadrature. This is a launch diagnostic. The evolution uses a higher-order radial stencil. Halving radial spacing changes the P energy comparisons by less than 1.22 ppm. These results give no clock-rate prediction.

## Axial readout and stronger control

The R36 initial axial k2 centroids for P under box centering are .000625, .014333 and −.004914 in round order 969, 990, 985. Weighted centering gives .001045, .001574 and .000031. The first is slightly larger. Weighting velocity by 1 gives .000840, .001214 and .000020. Pinning gives .107483, .005384 and −.009303. A centroid can be close to zero while labels have large opposing offsets. Residual scalar mean and its local slope also survive gradient centering. Axial details (`axial.txt`).

A second control evaluates the body at η=z+D−b* directly. The increment Δη=h c²/d gives a bond flux equal to c² times the profile secant slope in η, exactly. The axial bond energy is therefore the Dirichlet sum on this nonuniform coordinate. It improves initial flux fidelity but does not align the kinetic and graph terms at the original z sites. In round order, P flux errors are 2.44%, 3.58% and 1.62%. Axial energy errors are −.021, −.021 and −.005 ppm of total reference energy. Total errors remain −895, +557 and +65 ppm. The rigid projection is no longer exactly zero at higher order, with RMS .00053, .00097 and .00008. Coordinate results (`coordscore.txt`).

## Controlled implementation

Use [local.py](local.py) with the actual uncorrected scalar-stripped profile and both derivatives. Apply the subtraction to the body in rest and driven launches with the same box. Keep the original wave correction. The weighted constants in Python agree with the independent C++ quadrature to better than 10⁻⁹ physical length. On the common inner ±64 the corrector from boxes for durations 0, 40, 180, 360 and 720 differs by an additive constant to less than 4×10⁻¹⁴. The box shifts themselves differ by up to .00589 RMS. This explains why a short pilot need not reproduce the production centroid.

[generate.py](generate.py) emits a candidate initializer from a single R969-family init.py path, importing local.py. [coordinit.py](coordinit.py) emits the direct-coordinate alternative. The linear (`validate.txt`) and coordinate (`verifycoord.txt`) variants preserve the positive incident-only axial samples exactly in all three setups. They assume the supplied detached geometry. Changing both the body and the wave in the same comparison would obscure the mechanism. The [R1004](../../round1004/body/protocol.md) comparison tests the weighted linear prescription dynamically.

Run `bash replay.sh` for diagnostics or `bash replay.sh full` to rebuild C++ results. The C++ integration uses the isolated body only. No GPU records or earlier initializers were modified.
