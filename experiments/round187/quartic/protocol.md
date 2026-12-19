# Higher-order falsification

R162 found four pointwise failures of the leading approximation at γ=.128. Derive the next term from the equations with no fitted coefficients. Check whether it removes all four failures, and predict the stronger responses at γ=.256 and .512 before accessing either. Keep R162's four preparations, both laws and six stations. This is a held-out coupling test at previously examined geometry. Require the same .5% pointwise tolerance for all eligible cases and .5% peak-normalized tolerance for all stations, preserving the original eligibility and scale of the leading term. Report all signed errors, exact zero crossings if observed, sign errors and excursions. Compare median and largest errors between the two orders. Predict at least tenfold reduction in median relative error at .128 for all three observables. At higher coupling report failure thresholds without refitting or altering criteria. The field limit in the full solver is a numerical guard. A failed guard must be recorded rather than interpreted as physical divergence.

Write charged harmonics as q=q₀+γ²q₂+… for the source and p=p₀+γ²p₂+γ⁴p₄+… for the detector. Write μ=γm₁+γ³m₃+… for the mean. The two complex amplitudes generate real fields by Re[Z exp(2πirk/5)]. Use the free recurrence and filters of R161. Let s=Dm₁, t=Dm₃−s³/2. Thus the saturated coupling B is γs+γ³t to the retained order and B′=1−3γ²s²/2+…. Let δ be the transported difference i minus j. Compute the first raw source

    b₀=¼ Σⱼ Eᵢⱼ Σ_{z=q,p}|δz₀|² .

The next raw source is

    b₂=Σⱼ Eᵢⱼ [ (sᵢ+sⱼ)(sᵢ−sⱼ) + (sᵢ−sⱼ)²/2
                     + ½Σ_{z=q,p} Re(conj(δz₀)δz₂) ] − 3sᵢ² b₀/2 .

The first term is the mean of the charged bond-force expression before projection. The second is the quadratic energy of the filtered mean. The third is charged reaction. The last is the expansion of B′. Use Db₀ and Db₂ as forces for m₁ and m₃. The sextic energy first affects the mean at γ⁵. Use Σ E(sᵢ+sⱼ)δz₀ for z₂, and Σ E[(sᵢ+sⱼ)δp₂+(tᵢ+tⱼ)δp₀] for p₄. The source's q₄ does not enter this calculation. At insertion retain all source and neutral history and add only a free second-harmonic probe. Repeat without the source. Translation along W and the common injection phase permit a single detector-only control per law and preparation.

Expand density, current, displacement and gradient quotients before subtracting controls. Include the explicit current bond correction at each order. The leading paired coefficients must reproduce R162's independent source-only prediction within 10⁻⁸ of its six-station peak. Require all nonconstant coefficients of integrated detector charge below 10⁻⁸ relative to its free action. The response expansion is at fixed finite time. Coefficient agreement does not prove convergence for arbitrary coupling.

For compatibility with R162, each relative discrepancy uses the magnitude of the estimate at that order as its denominator. The peak scale and eligibility always use the leading estimate.
