# R986 | The periodic impulse identity and its nonperiodic remainder

**The periodic claim in [R983](../../round983/energy/report.md) is correct under its stated assumptions.** For a compact spherical launch I find a different, exact identity without periodicity. In speed-one units, dividing energies and integrated impulses by 4π, for a unit-integral pulse p,

    ρ I = E − ∫ p(u) L(u) du − ½ ∫ p″(u) [B(u)−B_out(u)] du.

Here L is cumulative scalar radiation energy, B is a transverse second moment of the entire field on a null plane, and B_out is that moment for an ideal continuation of its scalar outgoing wave. This gives a reason to subtract the detached scalar energy. The residual can have either sign in the saved launches. Radiation alone need not control the residual. The result is for the first-order external force integral. It does not turn the finite-aperture velocities into exact observables of that impulse.

## Audit of the periodic claim

Let X be the canonical 3+1 real field with quartic V, wave equation □X=−∇V, □=∂ₜ²−Δ. Internal products are graph averages, and s is the unit vector of vacuum signs. Write F=s·∇V. Splitting off an imposed free field εsb from the kinetic stress and retaining the full potential in the pressure gives momentum source −ε F ∇b at first order by the chain rule. This matches [R697](../../round697/passive/report.md). For b=−[S(t+z)−S(t−z)]/2 the sign is positive for p=S′≥0 and F≥0.

For a smooth localized periodic solution of finite energy with fixed vacuum ρs, ρ>0, the two cutoff virial identities of [R670](../../round670/boundary/report.md) give E=ρQ for period-mean integrated F. No global second moment is required. The projected equation □(s·X)=−F implies (Δ+n²ω²)mₙ=Fₙ for the nonzero time modes of m=s·X. Finite kinetic energy puts mₙ in spatial L². Integrability of F on a period gives continuous Fourier transforms of Fₙ. A nonzero value on the sphere |k|=|nω| would force a nonintegrable squared pole in a neighborhood of that sphere. Consequently the two projections ∫F(u±z,x)d³x have no nonconstant Fourier coefficients. Absolute integrability over one period follows by a time shift at each x and Tonelli applied to |F|. Fourier uniqueness in L¹ gives the constant Q almost everywhere, which suffices for bounded compactly supported p.

This also works if the core crosses vacuum signs, provided the far field converges uniformly to the fixed nonzero vacuum and the source remains integrable. Nonnegativity is unnecessary in the Fourier argument. It is a conditional theorem and does not prove existence of a periodic object. The incident infinite plane is externally specified. Full-duration compensation of a compact incident preparation would contribute too. Differentiating an infinite-time *driven outcome* is unnecessary here because the first-order force integrand is defined on the undriven solution.

## Compact spherical launches

Assume a global smooth radial canonical solution for t≥0, regular at the center, equal to the vacuum and at rest outside radius R₀ initially. Let the conserved energy E include all components. For clarity assume the scalar projection and its time derivative initially have no perturbation, as in R983. For the stress identity this restriction can be dropped. Take p supported in [a,b], with a>R₀. The quintic edge has bounded, piecewise continuous p″ and is covered by smoothing. Define u=t−z, D=∂ₜ+∂z, x⊥=(x,y), and write f (`u`)=∫f(u+z,x)d³x/(4π) over t≥0. Radial symmetry makes the two signs of incidence equivalent. Then

    q(u)=F (`u`),     I=∫ p q,     B(u)=|x⊥|² |D X|² (`u`).

The source formula is absolute on compact u intervals. In radial coordinates r and v=t−r, set w=u−v. At fixed u the measure becomes r dr dv/2 with 0≤w≤2r and v≥−R₀ by propagation. For the projected scalar, d'Alembert's formula for the odd radial extension gives

    r(ρ−s·X)(r+u,r) → q(u),

since the retarded source region at observation radius r is the limiting integral with the additional constraint t_source+r_source≤u+2r. If the initial scalar was present, its free outgoing waveform must be added.

### Finite-energy estimates justifying the limits

Use e=(|Xₜ|²+|∇X|²)/2+V, jᵢ=−Xₜ·∂ᵢX and Tᵢⱼ=∂ᵢX·∂ⱼX+δᵢⱼ[(|Xₜ|²−|∇X|²)/2−V]. On each outgoing cone v=t−r the energy inside the expanding sphere increases at rate r²(e−jᵣ). Thus

    ∫ r² [ |Xₜ+Xᵣ|²/2 + V ] dr ≤ E

on that cone with t≥0. On a bounded v-strip, |X−ρs|≤√(2E(v+R₀))/r by integrating Xᵣ from the front at fixed t. At sufficiently large r this ensures |F|≤4V/ρ by the original graph formula. Hence at any u≤b the contribution to [|F|] beyond such a radius R is at most 2E(b+R₀)/(ρR). For example the cruder global radial point bound √(2NE/r) per component suffices at R≥8NE/ρ². The estimate controls a limit, and is very loose at the numerical apertures.

The expanding-shell functions r(ρ−s·X)(t,r) at r=t−u converge locally to q by the same source tail estimate. The scalar derivatives r∂ₜ(s·X) and r∂ᵣ(s·X) are bounded in L²(du) on each fixed-time shell. Their sum tends to zero in L² on a sequence t→∞, since the cone flux bound is integrable over every fixed strip of retarded times. The undifferentiated deficit tends uniformly to zero there. Taking weak limits in the derivative with respect to u at fixed t and using lower semicontinuity therefore gives

    L(u)=∫_{−∞}^u |q′(v)|² dv,       L(∞)≤E.

Use increasing compact u intervals to exhaust the line. In particular |q(u)−q(v)|≤√[(u−v)(L(u)−L(v))] for u≥v. At late times two normalized nonnegative pulses supported on a common bounded-length interval have impulses differing by a quantity tending to zero. This does not set the value of either impulse.

The second moment B is finite on compact u intervals. Near infinity |x⊥|²=w(2r−w) and D X=(Xₜ+Xᵣ)−(w/r)Xᵣ. The first term in the resulting moment bound is controlled by the cone flux, the second by ∫dr dv |Xᵣ|² on the strip, finite by integrating E/(t−b)² at large t. Likewise [|Txx+Tyy|] is locally finite by writing Txx+Tyy=|Xₜ|²−(z/r)²|Xᵣ|²−2V and applying Cauchy to the factor Xₜ+Xᵣ. The null-plane integral of e itself need not be finite.

### Exact transverse stress identity

Put φ=|X−ρs|²/2. Euler homogeneity gives

    ρF=□φ + e−Txx−Tyy−Tzz.

Pairing □φ with p(t−z) gives zero. To justify this, use a smooth temporal cutoff χ(t/T) equal to one up to T and zero after 2T. There are no initial terms since a>R₀. The derivatives of χ cost O(1/T) or O(1/T²), and the integral of φ on this late slab restricted to the u-strip is bounded by the radial front estimate. Derivatives on p alone cancel.

Conservation gives [e−jz]=E and [jz−Tzz]=0. Indeed use the first-order balances against the primitive of p decreasing from ∫p to zero. At late times the retained cap z≥t−b occupies at most O((b+R₀)/t) of every supported sphere by radial symmetry. Its energy and momentum go to zero. In particular [e−Tzz]=E and [|D X|²]=[e−2jz+Tzz]=E.

For a=x,y set Cₐ=jₐ−Tₐz=−D X·∂ₐX. The conservation laws in weak form tested against xₐ p and |x⊥|²p′/2 respectively give

    ∫ p [Txx+Tyy] = −∫ p′ [x⊥·C],
    ∫ p′ [x⊥·C] = −½∫ p″ B.

In the second equation use the conservation law for e−jz, whose flux is jᵢ−Tᵢz. On the late cutoff slab |x⊥|=O(√T), so the first boundary term tends to zero by the cap estimate. For the second one use [e−jz] finite and nonnegative together with |x⊥|²/T bounded there. Thus both identities hold distributionally, including pulses with piecewise bounded second derivative. The trace identity now gives

    ρ I = E ∫p − ½ ∫p″ B.

### Exact scalar subtraction

Consider the comparison field X_out=ρs−s q(v)/r on the entire null plane. It can be singular at the spatial origin. It is only a comparison inside the moment integral. Let B_out denote its B there. Direct integration over r≥w/2 gives

    B_out(u) = ∫_{v≤u} [ w² q′² − (2/3)w q q′ + q²/3 ] dv
             = ∫_{v≤u} (u−v)² q′(v)² dv.

Indeed the radial integrand is r w(2r−w)[w q′/r²−(r−w)q/r³]²/2. The last equality follows by integrating the mixed term by parts, since q vanishes before −R₀. Hence B_out″/2=L, which proves the formula at the start of the report. This subtraction uses the **cumulative loss at the pulse's retarded time**. It does not subtract all radiation measured long after the pulse.

## A conditional slow-pulse bound and a limit on inference

Define δ_R(u) as the difference of the two B integrals restricted to r>R. In the core, the physical moment is ≤R²E by the null flux identity. For the ideal one, only w≤2R contributes. Extending the radial integrals to infinity on that v interval and integrating the mixed term by parts leaves a positive lower-end contribution +2R q(u−2R)²/3. Therefore

    −4R² [L(u)−L(u−2R)] − (2R/3)q(u−2R)² ≤ B−B_out−δ_R ≤ R²E.

For the R983 quintic, ∫|p″|/2=20/(√3 W²) at width W. A constant may be subtracted from the moment. Using half its range yields

    |ρI−E+∫p L| ≤ 10/(√3 W²) {R² [E+4 sup_u(L(u)−L(u−2R))] + (2R/3) sup_u q(u−2R)² + osc δ_R}.

Here the supremum and oscillation are over the pulse. The exterior term vanishes when the exterior on the relevant strip is exactly the free outgoing scalar. If the comparison is exact there, q(u−2R)²≤2RE by the radial gradient energy bound at radius R and emission time t=u−R. This time is nonnegative if R≤a, and if R>a>R₀ and u<R the corresponding q vanishes by support. An affine function may also be removed from δ_R. This estimate gives an O(W⁻²) remainder for a fixed core with controlled exterior and bounded q, and a vanishing remainder for sublinear core growth with subquadratic exterior moment oscillation and u=O(W), since q²≤(u+R₀)E. More generally the late broad-pulse limit is (E−L(∞))/ρ under those conditions. The saved experiments do not certify those hypotheses.

A pure finite-energy hypothesis by itself cannot force E/ρ recoil. A free neutral pulse X=s(ρ+f) has arbitrary positive energy and zero source, hence zero impulse. Even with scalar-stripped launch data, late control of B−B_out would have to address outward massive modes and radial debris. The identities above retain all such contributions. No assumption that each mode remains trapped follows from finite energy alone.

## Saved-record check

[compare.py](compare.py) uses the independent unforced R983 volume-source histories and scalar shell records, and recomputes launch energy with .2 quadrature spacing. The comparison is numerical. It does not bound the time and radius truncation of the simulated sources. At radius 300 the impulse residual (E−I−∫pL)/E, in ppm, is

| Clock | Width 150 | 300 | 450 | 600 |
|---|---:|---:|---:|---:|
| W | −36.00 | −17.16 | 1.18 | 15.33 |
| M | 460.38 | 345.55 | 100.01 | −126.84 |
| P | 435.83 | 383.97 | 172.94 | −63.42 |

The complete recorded loss exceeds the pulse-weighted loss by less than .10 ppm of E there. Computing the weighted loss instead via ½∫p″ B_out agrees within 3.3×10⁻¹². Replacing volume-source impulse by shell impulse shifts the residual by up to 1.65 ppm. Even assuming an exact free exterior beyond 300, the worst-case moment bound at width 600 is over nine times E. The analytic bound cannot resolve the small recorded differences at these widths. The discrepancy remains a detector-independent force diagnostic, separate from a direct measurement of body recoil.

Run `sh replay.sh` to regenerate diagnostics.txt (`diagnostics.txt`) with NumPy, SciPy and the local R408 environment. No remote runs or modifications to prior rounds are required.
