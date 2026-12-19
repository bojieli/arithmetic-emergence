# R669. Does the preferred rotating wave depend on the graph?

**Prediction before the new runs.** At fixed energy the selected R482 direction should retain more E100 than the adjacent pair on the native graph. The predicted ordering reverses on both commuting controls. This tests whether the preference in the weak quartic energy also orders persistence long after assembly. The nonlinear evolution need not obey this preference.

The [protocol](protocol.md), predictions (`prediction.txt`), checksums (`frozen.sha256`), 12 launch files and solver were prepared before the GPU runs. The SHA-256 of prediction.txt is `d8c08af38510b0cdaaa274c1c98a825a81168fb7f8a4ee66458eb32fa455b1ca`. GPU execution is scheduled separately. This report covers the CPU preparation and forecasting checks.

## Matching the ground family

Keep the orig equation Ẍ=ΔX−X·M(X²)/2 and the pointwise product. Only the 125-site stiffness changes. The native n uses Heisenberg hops. The commuting b is [R600](../../round600/abelian/report.md). The commuting s is the [R631 swap](../../round609/commuting/report.md) that exchanges assignments within the k_z=±1 blocks. Both commuting matrices have signed off-diagonal entries. They preserve the entire native linear spectrum at each k_z and the neutral plane component by component. The b and s matrices also coincide on the full k_z=±2 plane. The R631 uniform comparator is b, distinct from the R654 uniform orientation on n.

Identical pointwise **native and commuting** launches cannot simultaneously lie in both lowest k_z=2 families. Every singular value of the overlap between their orthonormal bases is .85065081. At each y momentum q, n has an x-dependent lowest eigenfunction, where the commuting laws have an x-constant one. Each law has a unique lowest eigenfunction for a specified q at that k_z. The verification (`verify.txt`) checks the eigenvalue m²=(5−√5)/16, orthogonality, spectra by charge, neutral action, amplitude and common site noise. This mass is the lowest for k_z=2, above the lowest k_z=1 mass.

Match the five complex coefficients at the same y momenta. Choose each basis vector with positive value at the identity. The unit cell-RMS functions at q=0…4 are

    n     U(x+3q) exp[2πi(qy+2z)/5]
    b,s           exp[2πi(qy+2z)/5]

Here U(0)=1.9021130 and U(1…4)=.5877853. Each launch uses a normalized superposition Y. The starting displacement and velocity are a exp(−r²/9800) times Re Y and m Im Y. Fit a separately for total E=14, then add the same R654 noise with amplitude 10⁻⁵ and seed 649 at every site. The two original native inputs agree with R654 selected and uniform to less than 4×10⁻¹⁶ in the stored transformed field. Floating-point changes can seed different late instabilities.

* **sel** uses the five [R482](../../round482/ybranch/report.md) coefficients, including phases.
* **pair** uses the normalized discrete Fourier transform of (1,1,0,0,0)/√2. It occupies two adjacent y sites on the commuting models. On n it uses the same q coefficients, with a different site pattern.
* **uni** sets only q=0. The n reference can use the existing R654 uniform trace.

The common q basis fixes a convention, not a canonical identification from isospectrality. In a sensitivity check (`gauge.txt`), translating y changes none of the quartic differences. Independently rephasing the five components by the same arbitrary factors in both orientations changes the physical preparations and can reverse either ordering. In 10000 random rephasings the sign favoring the pair occurs 48–51% of the time, depending on the law. Thus the signs below concern the specified waves and their fixed phase convention.

The b and s E14 launches differ by a small overall amplitude adjustment before adding identical noise, since their nonlinear potential energies differ. Their maximum difference in the stored transformed fields is 1.09×10⁻⁶ or less. Files named equalsel, equalpair and equaluni use b with **exactly the same stored displacement and momentum as s**. Those optional checks have pre-noise energies within .00005 of 14. They are separate from the eight primary preparations.

## Weak calculation and predictions

Use the [R482 effective quartic](../../round482/ybranch/report.md) separately for each law. Project M on the k_z=0 and k_z=4 planes for the static and double-frequency responses, with the uniform static mode excluded. The fundamental shape uses the mapped basis above. This calculation concerns massive-field response at zero radial momentum in weak binding. It omits nonlocal radiation and time-dependent changes of orientation.

| Law | E₄ selected | E₄ adjacent pair | E₄ single q | Predicted retention |
|---|---:|---:|---:|---|
| Native | .09934 | .88820 | .44504 | selected > pair |
| Commuting base | −.02510 | −.16607 | .03314 | pair > selected > single q |
| Commuting swap | .14236 | .08776 | .13467 | pair > single q > selected |

The primary score needs all three selected-minus-pair signs as forecast. Absolute differences ≤.01 are practically unresolved. R654 already measured selected .99325 and uniform .83424 on n. None of the new pair or commuting Gaussian terminal values entered the prediction. A reversal would support graph dependence of this contrast. It cannot establish uniqueness of the native graph or a universal preference for one orientation.

## Scoring and replay

Run `python3 verify.py` with NumPy and SciPy to verify the frozen artifacts, or `python3 init.py` to regenerate binaries using R649 and R600 code plus Cswap.npy. Use the original files for exact hash checks. All inputs use R631's 31-entry format, padding the native header with 26 zero weights. The solver in run.cu differs from R631 solely in sampling every 500 time units to match R654. The prescribed arguments are h=1, dt=.05 and end time 10000000. The domain reaches 800 with damping beginning at 400. The radial 125-field evolution retains spatial spherical symmetry and w independence.

Run `python3 score.py` after the eight main histories arrive. Its archived R654 check reproduces .9932476011 and .8342384186. E100 retention is the mean over (9900000,10000000] divided by the median over [30000,40000]. Multiply solver energies by 4π. The scorer reports terminal E100, share of initial 14, E50 and E150 retention, first block below 90%, alternate terminal mean over the last million and alternate baseline over 50000–100000. First block times refer to the end of the block and −1 means no crossing. The nuni comparison uses R654, and nselRef is the original R654 baseline.
