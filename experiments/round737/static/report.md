# R737 · Static limit and an axis mismatch in the three-dimensional waves

**For the aligned R725 medium, the new static estimate is .88968.** The earlier .88941 at side 32 was based on twelve realizations and a periodization seam. The archived R733 wave experiment also used a different medium. Its X bonds were correlated along Z and its Z bonds along X. For that assignment the static predictions are **.88976 along X and .88973 along X+Y**. The corresponding retrospective wave intercepts under a quadratic mesh correction are .88975 and .88971. These agreements are conditional on extrapolation. All R733 outcomes were already known when the study began. Neither wave speeds nor fitted frequencies entered the static estimator.

## Which medium did the GPU evolve?

[R725](../../round725/isotropic/report.md) generates a map of shape (3,n,n,n). The statement `q=p[i].swapaxes(2,2-i)` followed by writing a Markov chain along q's final dimension assigns map 0 to the last spatial array dimension, map 1 to the middle and map 2 to the first. The CPU solver steps through these dimensions in order of stride 1, n, n². This aligns each bond with its own spatial chain.

The archived [R733 generator](../../round733/bands/prep.py) uses the same axis convention but [volume.cu](../../round733/bands/volume.cu) applies map 0 to stride n², map 1 to stride n and map 2 to stride 1. This interchanges X and Z **only in the placement of the bond correlations**. A global rotation of the entire medium would move the bond and its correlation together. The same convention occurs in R728 and R730. I read an archived 7330 side-64 map directly. The fraction of consecutive offsets related by a primitive generator excluding the wrap seam was

| Map for bond | Along X | Along Y | Along Z |
|---|---:|---:|---:|
| X | .03165 | .03364 | 1 |
| Y | .03164 | 1 | .03055 |
| Z | 1 | .03254 | .03292 |

Independently uniform endpoints give 4/125=.032. Matching the intended GPU assignment requires swapping array axis 2 with i when generating q, or reversing the order of maps 0 and 2 before writing, once. No archived files were changed.

The crossed law retains right-label invariance, so it should still give one shared effective tensor for all internal labels. Reflection and X/Z exchange force a diagonal tensor with Kxx=Kzz, but no equality with Kyy is implied. The X+Y speed is √[(Kxx+Kyy)/2]. The two directions in R733 have different wave numbers, so the raw finite-mesh frequency difference does not directly measure anisotropy.

## Periodization and sampling

Use R725's static variational problem for a single label. That suffices because each label has the same marginal process under the right-invariant law. Solve the periodic X corrector for the aligned assignment and X and Y correctors for the crossed assignment, all on the same fields. The data here are new local CPU samples. Two types of periodic cube are paired using common uniforms.

* **Cut.** Restrict the stationary infinite chain to n sites along each line and join the ends. The last bond transition generally fails the primitive relation. A fraction 1/n of transitions are affected.
* **Loop.** Sample the exact stationary Markov bridge returning to the starting offset at step n, storing steps 0…n−1. With r steps remaining the next state y from x has weight P(x,y)P^(r−1)(y,start). Right equivariance makes every return probability identical. This produces a cyclic law, with no singled-out seam and uniform single-site marginals. At fixed local lag it approaches the infinite distribution exponentially as n grows. Global cell bias can decay more slowly.

The initial unadjusted CPU runs are in data.txt and cross.txt. Following the axis audit a matched three-coefficient panel used independent seeds 2200 and up, with later expansion at 4200 and up. Each n uses its own seed sequence. Use the 128 side-16 cubes only to train variance reduction. The main extrapolation uses 872 independent cubes per periodization (160/384/192/96/32/8 at n=24/32/48/64/80/96). Periodizations and the three responses within a cube are correlated.

Subtract a linear combination of known zero-mean statistics from each scalar stiffness. Controls are the first three centered bond moments on the measured axis, three axial nearest lag products, second lag along its Markov chain, and both transverse means. Each fit includes an intercept and is trained independently on n=16 for the respective assignment, direction and periodization. For centered stiffness vector y over the 125 offsets, the expected spatially averaged lag product along the chain at lag j is

    Cut   [(1−j/n)yᵀPʲy + (j/n)yᵀPⁿ⁻ʲy]/125,
    Loop   yᵀ[Pʲ ⊙ (Pⁿ⁻ʲ)ᵀ]y / tr(Pⁿ).

Products on separate lines have zero expectation. Using these exact expectations at each n keeps the adjusted estimator unbiased for its finite-cube mean conditional on training. It does not correct finite-size bias. At n=64 the unadjusted aligned loop speed was .889664 ± .000092 versus .889678 ± .000010 with adjustment. Sampling SEs use independent cubes, with the same cube's observations paired for contrasts. Numerical minimization uses a preconditioned conjugate gradient solver. The stationary-energy error bound from the residual and uniform ellipticity at n=96 is below 1.85×10⁻⁶ in stiffness. Actual comparisons to R725's tighter direct tensor solver for n=12,24,32 agree within 2.4×10⁻¹⁰. Errors and sample adjacency are in verify.txt (`verify.txt`).

## Static estimates

All entries are square roots of average energy coefficients. Single-cube observational error bars are not intended. See summary.txt (`summary.txt`) for raw and adjusted standard errors.

| Side | Aligned cut | Aligned loop | Crossed X cut | Crossed X loop | Crossed Y loop |
|---:|---:|---:|---:|---:|---:|
| 24 | .889579 | .889794 | .889842 | .889761 | .889874 |
| 32 | .889572 | .889728 | .889796 | .889725 | .889718 |
| 48 | .889604 | .889686 | .889797 | .889757 | .889698 |
| 64 | .889618 | .889678 | .889771 | .889734 | .889711 |
| 80 | .889634 | .889698 | .889811 | .889780 | .889688 |
| 96 | .889651 | .889685 | .889831 | .889824 | .889702 |

The side-32 aligned cut estimate is .889572 ± .000014. Its difference from the earlier .889410 ± .000132 is compatible with sampling error. The aligned cut and loop differ by .000156 at side 32 and .000059 at side 64. The seam effect reverses sign on the crossed X component. This explains why finite-cube estimates need the generator convention.

Fit stiffness K(n)=K∞+a(32/n)^p with weights n³, the independent-volume scaling. The prespecified primary loop ansatz p=3 is motivated by an inverse-volume correction in 3D. p=1 is the primary seam check for cut chains. Neither power has been proved here. Use empirical residual sandwich standard errors over cubes conditional on these models and control training. Transform the intercept via √K. 

| Analysis | Aligned | Crossed X | Crossed Y | Crossed X+Y |
|---|---:|---:|---:|---:|
| First loop panel, n≥24 | .889684 | .889759 | .889680 | .889720 |
| Pooled loop, n≥24 | .889679 | .889763 | .889690 | .889727 |
| Sampling SE, pooled loop | .000006 | .000009 | .000007 | .000006 |
| Pooled loop, n≥32 | .889680 | .889769 | .889698 | .889734 |
| Pooled loop, n≥48 | .889688 | .889778 | .889700 | .889739 |
| Pooled cut, n≥24 | .889667 | .889793 | .889699 | .889746 |

The pooled loop crossed X−Y speed difference is .0000724 ± .0000111. This is evidence for small anisotropy under the crossed law. It is not a proof of a nonzero infinite-volume split. Fitting n⁻² instead changes the aligned estimate to .889671 and crossed X to .889770. Forcing n⁻¹ on loop data moves them to .889648 and .889794. Allow roughly .00003 of additional extrapolation sensitivity in the quoted speeds, without treating this as a confidence bound. The fitted functions can miss curvature or residual correlation. All speed inferences here concern the limit of stationary gradients.

## Retrospective R733 comparison

In [R733](../../round733/bands/report.md), average the two species at fixed cube before estimating the sampling error. Each mesh has three independent cubes. Use the pooled loop intercept as the static prediction in each direction.

| n | X mean | X minus predicted | X+Y mean | X+Y minus predicted |
|---:|---:|---:|---:|---:|
| 64 | .890651 | +.000888 | .890271 | +.000545 |
| 128 | .889965 | +.000202 | .889841 | +.000114 |
| 192 | .889865 | +.000102 | .889786 | +.000060 |

A separate unweighted fit of speed to constant plus n⁻² gives X .889754 ± .000017, X+Y .889714 ± .000017, close to the static calculation. The near factor of four on the first doubling motivates this fit. With only three meshes an n⁻¹ fit gives .889412 and .889503 instead. The cut seam can supply a linear term in addition to finite-frequency and discretization effects. The observed static and quadratic intercept agreement cannot identify a unique asymptotic correction law. Evidence for common propagation across labels in the existing records should be distinguished from the stronger test of spatial isotropy.

## Replay

Run `sh replay.sh` in this directory with clang++, the R408 clocks Python environment and R725's compiled solver (for the cross-check only). dynamic.txt (`dynamic.txt`) contains the matched comparisons. The script reads archived R733 results and one offset map. It leaves them unchanged. Coefficient arrays and solved correctors stay in memory. The paired summary table panel.txt is the concatenation of first.txt and larger.txt.
