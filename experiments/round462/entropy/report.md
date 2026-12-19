# R462 • Concentration, state counting and the direction of time

**Energy can concentrate while kinetic readings become more typical under a fixed-energy constraint.** Both effects depend on preparation. The direction of the change points away from a specially chosen state in either time direction. Local energy peaks also appear in linear waves that do not exchange energy between counter sectors. Neither observation establishes irreversible matter formation.

## Model and observable

I evolved the R410 equations in a periodic one-axis reduction with all 25 internal components in the y,w-independent sector, pinned uniform mean, N=128, dx=2, T=400. Both potentials start at the same X=1 and P, with mean energy density .001. The fourth-order gradient energy is written as a positive sum of first difference squares plus 1/12 times second difference squares, all divided by 2dx². Neighboring first differences are shared equally at the endpoints. The direct potential measurement uses graph-edge squares independently of the force implementation. The lattice, background constraint, preparation and partition are inputs.

At a specified X with total energy E, momentum in the microcanonical measure is uniform on a sphere in the pinned tangent space. Conditioning also on the two instantaneous generator readings Q₁ and Q₂ fixes orthogonal projections of P along the two counter rotations of X. Remove those components. The remaining momentum is uniform on a lower dimensional sphere centered at the origin. This is conditional counting, valid even when the readings are not conserved. At X=1 both generators vanish and neither direction needs removing.

Write fᵢ for the fraction of squared remaining momentum in counter sectors 0, ±1, ±2 and dᵢ for their dimensions. Those are 639,1280,1280 before charge projections, which each subtract one dimension when active. Uniform direction equals normalized independent unit Gaussian coordinates. Each block norm squared before normalization is chi-squared with dᵢ degrees of freedom. Thus f has exactly the Dirichlet density with parameters dᵢ/2. Set aᵢ=dᵢ/2−1 and f*ᵢ=aᵢ/Σaⱼ. The count used here is

    S = Σ aᵢ log(fᵢ/f*ᵢ) / Σ dᵢ .

S ≤ 0 compares infinitesimal equal bins at the reading and at the most likely reading in fraction coordinates. It omits how much volume the field configuration itself occupies and does not count a joint macrostate of spatial energy and momentum fractions. In particular, more typical conditional readings need not mean higher thermodynamic entropy. The conditional density varies smoothly with energy via scale cancellation as long as the remaining kinetic energy is positive.

Separately, for energy shares wⱼ, concentration C=N Σwⱼ² is one for a flat state, and spatial entropy H=−Σwⱼ log(Nwⱼ) is maximized at zero. They probe different information from S.

## Measured changes

Rows show median across eight seeds of each seed's late mean over t=300,305,…,400 minus its initial value. Fine dt=.05.

| Initial P | Rule | ΔS | ΔC | ΔH |
|---|---|---:|---:|---:|
| biased slow waves | orig | +2.548 | −.347 | +.154 |
| biased slow waves | rev | +1.223 | −.300 | +.139 |
| same P negated | orig | +2.547 | −.356 | +.160 |
| same P negated | rev | +1.184 | −.297 | +.138 |
| flat local RMS | orig | +2.548 | +.458 | −.242 |
| flat local RMS | rev | +.963 | +.573 | −.274 |
| flat local RMS | common linearization | +.014 | +.428 | −.193 |
| isotropic P | orig | −.00018 | −.046 | +.023 |
| isotropic P | rev | −.00016 | −.046 | +.023 |

Initial slow waves use six spatial Fourier harmonics in the lowest ±2 eigenpair plus diffuse 1% RMS noise. The flat version normalizes each site's amplitude before noise. The isotropic version instead draws independent Gaussian momenta, projects out mean and normalizes to the same energy. It is uniform on the initial conditional momentum sphere only. The negative small ΔS is descriptive. Its size is comparable to fluctuations on this finite-dimensional sphere.

For flat starts both S and C exceeded their initial values in **168/168 late samples per nonlinear rule**, with eight independent seeds and 21 correlated samples per seed. Spatial entropy fell. For biased unflattened waves the late mean C fell in 8/8 per rule. The change of sign follows from starting near minimum possible C and is also present in the linear control. No claim of persistent lumps follows. The linear ±1 harmonic energy divided by E₀ fluctuates by at most 1.65×10⁻⁸. The same diagnostic has late median .629 in orig, .0000843 in rev, compared with .0000396 initially. Harmonic pieces exclude nonlinear cross terms and can sum above one. The originally biased S rise depends on internal mixing, whereas interference alone produces substantial spatial contrast.

The partition materially affects comparisons. Pooling ±1 and neutral in the biased slow preparation gives median ΔS of 2.552 and 2.449 for orig and rev. The difference shrinks from 1.325 to .103. Pooling ±2 and neutral instead gives 1.672 and .354. Resolving the weakly populated ±1 sector is essential. Measuring kinetic partitions also leaves oscillations from kinetic-potential conversion even in the linear control.

## Reversal

At t=400 reverse all momenta. A second branch also flips the neutral counter component at every site. The extra reflection preserves every site's kinetic energy, all positions, the pin, both charge readings on the reversed branch, and S, C and H. Its square is the identity. The score checks unchanged diagnostics with absolute tolerance 10⁻¹⁰, allowing the required overall charge sign reversal. After another 400 units the relative echo error is the norm of (X−X₀,P+P₀) divided by initial momentum norm in model units. Over 64 fine nonlinear trials the unchanged echo had error below 5.51×10⁻¹². The changed echo always exceeded 1.52. The modified trajectory preserves the same Hamiltonian yet cannot recover the original using those readings alone.

The comparison of trajectories with P and −P at the original preparation is a separate experiment. The large rise in S going away from t=0 on **both** sides locates the time asymmetry in the prepared condition. Hamiltonian evolution preserves fine-grained ensemble volume. Lost information here concerns the observer's recorded variables.

## Checks and replay

The fine maximum relative energy deviation over sampled states for the nonlinear runs is below .000374. Every paired case improved at dt halving. The flat-start median absolute timestep change in ΔC is below .001 and in ΔS below .0011. This is a fixed-spacing comparison. It does not establish infinite-volume, continuum, three-dimensional or unpinned behavior. No uncertainty reduction from treating repeated time samples as independent is assumed.

Run `sh replay.sh` here to rebuild with clang++ and use the existing R408 Python environment. See `protocol.md` for the staged decisions, `table.txt` and `harmonic.txt` for summaries, and `*scores.csv` and `*traces.csv` for measurements. The base phase used only the slow preparation. The other preparations and linear control followed the first observation.
