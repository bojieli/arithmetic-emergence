# R677 • Which wave controls the weak instability?

**The fastest of the three tracked even modes changes near ω=.41330.** At lower frequency, the mode labeled 1 in the weak reduction grows mainly through the opposite j=−1 channel. At higher frequency, mode 2 overtakes it by coupling strongly to uniform massless radiation. A calculation using only the Schrödinger–Poisson core, internal matrices and radial Green functions predicted this switch at .41335. The direct check uses the full R666 outgoing linearized problem.

### Crossings

The first three crossings refer to equal signed-action growth from j=0 and j=−1 for a given mode. The fourth compares total growth of modes 2 and 1. In [R671](../../round671/selection/report.md) order, mode 0 is the neighbor, mode 1 the original continued instability, and mode 2 the additional bright mode. Their normalized weak massless overlaps are .02637, .00446 and .05411.

|Crossing|Weak prediction|Full radial pencil|Absolute difference|
|---|---:|---:|---:|
|Mode 0|.413152|.412968|.000185|
|Mode 1|.414537|.414548|.000011|
|Mode 2|.412964|.412701|.000263|
|Mode 2 overtakes mode 1|.413354|.413300|.000054|

The predictions (`cross.txt`) were recorded before calculating the new intermediate frequencies. Earlier R666 and R671 data gave approximate brackets. All four differences fall within the registered .0003 tolerance. The full calculations (`score.txt`) interpolate log rate ratios between the tested frequencies. Piecewise linear and monotone cubic interpolation agree to better than .000002. That measures interpolation sensitivity alone. Halving h or increasing R from 800 to 1200 in the weak model changes the predicted crossings by less than 2×10⁻⁸. Model error dominates that variation.

### Weak reduction

Use δ=m−ω, x=r√(2mδ), mean Y=1−δU(x)/m, and carrier A₋₁=(δ/m)F(x)conj(u) from R666 and R671. The three normalized j=2 bound-state vectors are the eigenvectors of the weak projected internal matrix. Give each the same transformed radial envelope q(x) and frequency Ω=2ω−b+λδ with λ=2.731194. No direct harmonic-core profile, pole frequency or measured rate enters this calculation.

In each band of squared mass μ, solve the radial equation on the transformed field rX with the operator

    L(j,ν) = −∂²r + μY² − ν².

Use regularity at the origin and signed outgoing or decaying waves at the exterior. The kernel in [wave.py](wave.py) constructs the inhomogeneous terms by convolution of retained fields with the exact native force. In increasing order of the number of negative fundamental factors, compute A₋₂ then A₋₃ at ν=jω. Starting from the j=2 perturbation, solve for j=1,0,−1 at ν=jω−Ω. This retains the lowest-order paths whose fundamental factors all decrease the harmonic index. For the j=−1 source these include intermediate j=1 and j=0 perturbations, the induced background harmonics, and direct mixed products. It omits higher-order dressing and several return paths.

For each emitted harmonic the contribution to growth is −Fⱼ/(2S), with Fⱼ the discrete outward signed flux and S≈b∫|q|²dr the bound-state action. The two emitted waves carry different energy per unit action. Equal growth contribution therefore need not mean equal energy flux. As binding weakens the source broadens. The j=−1 radial wavenumber tends to about .107 while the massless wavenumber tends to .0136. The faster spatial oscillations of the j=−1 radiation suppress its overlap earlier.

### Checks on the mechanism

At .414 the calculated total rates for modes 0,1,2 are 9.15, 6.11, 37.48 in units of 10⁻¹². The direct values are 12.30, 6.06, 40.65. At .407 the mode 2 rate is overestimated by more than a factor of three. The approximation is most useful for the ordering and near the weak crossover.

Two ablation tests (`ablate.txt`) explain why retaining the full chain matters. Removing the guiding mean field only from the emitted j=−1 propagator moves the three crossings to .413640, .414668 and .413469. In mode 1 at .414 this overestimates the j=−1 rate by a factor of 3.4 relative to the original reduction. Keeping the mean field but dropping all intermediate perturbation paths to j=−1 moves the crossings to .412142, .413137 and .411941. That drops the mode 1 j=−1 rate by a factor of roughly 400. Couplings through the intermediate harmonics dominate this particular channel.

The full check uses approximate N4 radiating cores at h=1 R500. The supplied data do not establish a lifetime, nonlinear outcome or dominance over unsearched modes. Near the carrier threshold at .408825 the background's own direct radiation and the Coulomb tail make a fixed-core calculation especially uncertain.

Run `bash replay.sh` here to recalculate the weak predictions and ablations and score the saved direct checks. STATIC=1 also recomputes the direct profiles and poles.

A further decomposition (`split.txt`) separates the final interaction by its incident perturbation harmonic. At .414 for mode 1, the independent j=2,1,0 contributions to the j=−1 growth would be .0145, .862 and 2.271 in units of 10⁻¹². The coherent result 5.864 exceeds their sum. For mode 0 the corresponding values .0814, 1.485 and .371 would sum to 1.937, but the coherent result is .688. Internal orientation thus changes even the sign of the net interference among paths.
