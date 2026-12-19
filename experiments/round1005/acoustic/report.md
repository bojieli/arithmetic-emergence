# R1005 | The acoustic slope of a closed arithmetic cell

**At fixed nonzero spacing the longitudinal acoustic slope exceeds c on every balanced closed cut tested.** For the 18,000-bond cut, the slope is .718663485 at h=.04 and .715413873 at h=.02, versus the harmonic speed c=.712768190. Using this coupled cell response locally accounts for much of the free pulse impulse deficit in [R996](../../round996/neutral/report.md). This is a linearized vacuum result. The [R962](../../round962/rotor/report.md) sharp cone concerns all frequencies in the limit h→0.

## Exact cell argument

Use a nonconstant balanced word with n axial bonds, 125 labels, unit vacuum, unit inertia and the original graph matrix M=L/8. Let D denote forward difference without a spacing divisor, b the original axial stiffness array, and angle brackets a joint site-label mean. Every label has exactly the same harmonic mean H=c². For each positive h define

    K(h) = min_x ⟨ b(1+Dx)² + h² x Mx ⟩.

This is the physical squared longitudinal slope of the lowest Bloch branch. For physical wavenumber k replace D by e^(ikh) times the forward shift minus identity in the form h⁻² D* b D + M. At k=0 the common constant is the simple zero eigenvector by connectivity. Expand the normalized periodic part as 1+ikh x+O(k²) and minimize its quadratic coefficient. Real coefficients give an even analytic lowest eigenvalue near zero, λ(k)=K(h) k²+O(k⁴). This derivation holds at fixed period and h. The radius of the small-k regime need not be uniform.

Let x₀ have Dx₀=H/b−1 and zero spatial average for each label. The minimizer also has zero spatial mean on every label after removing a common constant, by averaging the stationary equation. Set L=D* b D on that subspace and t=h². Completing squares gives

    K = H + min_y ⟨ y Ly + t (x₀+y) M (x₀+y) ⟩
      = H + t A − t² ⟨ f (L+tM)⁻¹ f ⟩,
    f=Mx₀,   A=⟨x₀ Mx₀⟩,   B=⟨ f L⁻¹ f ⟩.

Thus H+tA−t²B ≤ K ≤ min(H+tA, ⟨b⟩). The upper bound uses two trial functions. Strict K>H holds because equality would require the isolated-label constant flux condition Dx=H/b−1 together with Mx=0, impossible for a row with different label stiffnesses. The minimum is nondecreasing and concave in t. At fixed period K=H+h²A−h⁴B+O(h⁶), hence c_h−c=h²A/(2c)+O(h⁴).

A positive lower bound uniform in cut length also follows directly. Write g=H/b−1. For any x, project onto nonconstant labels at each site with P. Then Pg=g because each row of b permutes the same table. For the graph gap γ>0,

    ‖g‖ ≤ ‖Dx−g‖ + 2‖Px‖,
    K−H ≥ ‖g‖² / (1/min b + 4/(h² γ)).

Use Cauchy–Schwarz in the completed square and take the minimum. For words partitioned into the R962 balanced returns the primitive resets at each boundary, giving a length-independent upper bound on A. This proves order h² uniformly for these closed concatenations. It does not make A or B word independent. The fixed-cell Taylor expansion can be poor at the production spacings.

## Numerical results

The cut boundaries are successive R962 01 checkpoints. [cuts.py](cuts.py) verifies the same bit code reproduces the same spatial word and the exact 125 counts are equal. Periodic repetition concerns the emitted bond segments. It does not periodically reset the real growing walk.

| Code | n | c_h at .04 | c_h at .02 | A | B |
|---|---:|---:|---:|---:|---:|
|0101|1000|.718126872|.715082595|15.125|76154|
|01001|1500|.718664728|.715414588|19.526|138344|
|01101|1500|.718662242|.715413164|19.539|143359|
|011001|2000|.718932243|.715579679|21.459|136072|
|First 2|3000|.718663485|.715413872|19.533|169765|
|First 4|6000|.718663485|.715413873|19.533|197687|
|First 8|12000|.718663485|.715413873|19.533|225811|
|First 12|18000|.718663485|.715413873|19.533|222701|

On the shortest four words, at h=.00015625 the scaled excess (K−H)/h² agrees with A to .018% relative, and the next coefficient with B to .088%. At h=.04 the 18,000-bond excess divided by h² is 5.274, well below A=19.533. Checks (`checks.txt`). The exact cuts agree closely at large n with the .718650126 artificial-seam estimate in R1003 (`../../round1003/screen/screen.log`).

The Fourier preconditioner in [cell.py](cell.py) follows R1003. The energy gap from an approximate solution is ⟨r(L+tM)⁻¹r⟩ for residual r. Bound it by the preconditioned residual form divided by min(min b/.65,γ/.4), using the common-constant complement. This diagnostic was below 10⁻¹⁸ on these cells. It excludes no floating-point roundoff. The analytic inequalities above hold independently of that numerical diagnostic.

## Free impulse test

For a homogeneous effective speed C=√K and the original launch prepared with c, the displacement tends to −ε/2 on the positive side, and the initial velocity integrates to −εc/2 there. The arithmetic first corrector does not change the label means of those data because every row permutes the same table. Integrating the central gradient of the d'Alembert solution gives the dimensionless impulse ratio

    −(c/ε) ∫ ∂z m(t,0) dt = ½ r(1+r),  r=c/C.

The two terms come from initial displacement and initial velocity respectively. To sample a local gradient, multiply by the R996 centered five-point derivative, stride s, of z+h mean_label(x), where x is the screened cell solution at the actual probe location. This factor represents local response to a sustained unit gradient. Its use for this finite pulse is a model assumption. In particular the launch length need not exceed one whole period.

Each row below uses eight consecutive complete returns around the measurement location, 12,000 bonds at emitted index 32500 and 12,500 at index 65000. The comparison uses R996's linear records through 680, stride 2, ε=.008. It is retrospective with no fitted parameters.

| Setup | Bulk only | Local factor | Combined | Measured | Error in ppm of impulse |
|---|---:|---:|---:|---:|---:|
|R969|.987729|1.005129|.992795|.993203|−408|
|R990|.987640|.997670|.985339|.985204|+134|
|R985|.994404|.998746|.993157|.993018|+139|

RMS error falls from 10,228 ppm assuming unit response to 3,551 with the bulk slope and 261 with local modulation. Over strides 1, 2, 4 and 8 the corresponding values are 10,461, 3,142 and 257 ppm. Shorter two- and four-return models at stride 2 leave errors up to 561 ppm. The smallest R969 cut wraps the periodic seam at the larger diagnostic strides. All comparisons (`impulse.txt`). This test concerns an integrated imposed wave gradient measured in a vacuum. It does not predict the response of any particular clock or the directional clock-rate difference.

Run `bash replay.sh` for the impulse estimates and checks or `bash replay.sh full` to regenerate the cell data. The largest primary solve used 296 MB. An initial diagnostic exceeded the 1 GB budget at 1.124 GB while reconstructing an unnecessary whole-box primitive. The final code uses the permutation identity instead and the impulse audit used 503–566 MB on two replays.
