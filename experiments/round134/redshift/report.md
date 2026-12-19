# A redshifted outgoing pulse can return blueshifted

An expanding dust universe can give a blueshifted radar echo. The central emitter sends light to freely falling matter at shell label 2. The matter reflects it immediately without a frequency change in its own frame. For side 64 the outgoing shift is +0.00314741 and the echo shift is −0.00660504. Uniform expansion alone gives positive shifts in both directions. The concentrated mass decelerates the reflecting shell enough to change the echo's sign.

This is a calculation under imposed Einstein gravity with transparent pressureless matter and geometric optics. We solve for the proper times at emission, reflection and reception. No arithmetic rule for gravity or microscopic photon is derived here.

## What changed from R131

We use two exact spherical dust constructions with numerical evolution and ray tracing. Units are G=c=1.

* The isolated calculation evolves the same initial Gaussian used for the radial reference in [R131](../../round131/mean/report.md), with coordinate rest mass .01, zero extrinsic curvature and isotropic coordinate r. We follow the dust in synchronous time. This starts with the same observer velocities as the R131 slice normals.
* In the periodic calculation the region outside a spherical hole of initial radius B=L/2 is a flat expanding homogeneous dust torus. The radius can equivalently approach L/2 from below to avoid touching neighboring images. The hole contains dust initially distributed as exp(−r²) with r now the initial **areal** radius. Enclosed gravitational mass is m(r)=.01 F(r)/F(B), F(r)=erf(r)−2r exp(−r²)/√π. The exterior density is 3m(B)/(4πB³) and H²=2m(B)/B³. Every shell initially has velocity HR. This compensation matches the removed homogeneous mass and preserves a uniform initial expansion. It changes R131's cubic Gaussian, its total rest mass and H. It is a controlled alternative to evolving that specific periodic cube. All photons stay inside the spherical region.

Write R(t,r) for areal radius and R₀ for its initial value. The Lemaître–Tolman–Bondi equations are

    ds² = −dt² + A²dr² + R²dΩ²,  A = R′/√(1+2E),
    Ṙ² = 2m/R + 2E,    R̈ = −m/R²,    m′ = 4πρ R² R′,
    2E = H²R₀² − 2m/R₀ .

Prime means shell derivative. At the edge m and E give exactly the exterior trajectory with E=0. The induced metric and angular extrinsic curvature of the junction agree since R and √(1+2E) agree and the boundary is geodesic. A density jump is allowed. For the isolated case R₀=rψ², μ=−2r²ψ′, m=ψμ−μ²/(2r), H=0 and A₀=ψ². These follow from 1+2E=(R₀′/ψ²)² and the initial constraint. Here ψ solves the R131 isolated integral equation.

To avoid differencing neighboring shells let a=R/R₀, λ=m/R₀³ and s=∂a/∂λ at fixed H. Start at a=1, ȧ=H, s=ṡ=0. Then

    ä=−λ/a²,    s̈=(2λs/a−1)/a²,
    A=A₀[a+(4πρ₀−3λ)s].

## Pulse and radar observations

Take path parameter ℓ increasing by |dr| along each leg. Dust time is proper time. The radial null equation gives dt/dℓ=A. Differentiating with respect to emission time gives d log(1+z)/dℓ=∂ₜA, where 1+z is the ratio of arrival to emission periods. The photon geodesic equation independently gives this same integrand from Γᵗᵣᵣ=A∂ₜA and frequency kᵗ. We check it by retracing two pulses separated by .002. Radar distance is half the elapsed proper time at the center, assigned to the midpoint of the emission and return times. D₀ is the initial radial proper length. They compare different events.

| Dust model | H | D₀ | Outgoing z | Echo z | Radar |
|---|---|---|---|---|---|
| Uniform 16 | .00625000 | 2 | .01253906 | .02515625 | 2.02510417 |
| Gaussian 16 | .00625000 | 2.00679318 | .01420544 | .01556436 | 2.02135836 |
| Uniform 32 | .00220971 | 2 | .00442430 | .00885837 | 2.00885186 |
| Gaussian 32 | .00220971 | 2.00683941 | .00602422 | −.00086109 | 2.00499981 |
| Uniform 64 | .00078125 | 2 | .00156311 | .00312744 | 2.00312663 |
| Gaussian 64 | .00078125 | 2.00684519 | .00314741 | −.00660504 | 1.99924772 |
| Isolated R131 | 0 | 2.01672021 | .00152789 | −.00964068 | 2.00607458 |

The isolated R131 instantaneous constant-mean-curvature lapse ratio N(2)/N(0)−1 is .00626723. Treating that as the observed one-way redshift overestimates it by a factor of 4.10. In synchronous dust coordinates the lapse is one everywhere, yet both observed shifts are nonzero. Holding markers at fixed coordinates in the two slicings would generally give different trajectories after emission.

## Separating the effects

For fixed short flight times retain terms linear in H and mass separately. Write g(r)=m(r)/r² and use the leading Euclidean radius. Then A≈A₀+Ht−g′t²/2. With endpoint d=2, integration gives

    z_out ≈ Hd + ∫₀ᵈ g dr − d g(d),
    z_echo ≈ 2Hd − 2d g(d),
    radar ≈ D₀ + H d² − d² g(d)/2 + ∫₀ᵈ(r−d)g dr.

Terms in H², H times mass and squared mass are omitted. Since H² scales with mass at fixed box size, this is a diagnostic and does not include every order-M contribution. The exact integration includes all terms. In isolation the gravitational potential difference .00630718 competes with a reflector velocity term −.00476994. The resulting estimate .00153724 agrees to within one percent. The potential contribution cancels for an echo at this order. For L=64 the expansion term +.003125 competes with −.00953988, predicting −.00641488. The conclusion depends on the free motion of these observers and on the specified matter.

## Reproduction

Run `python3 run.py` with Python 3.10+, C++17 and the adjacent R131 results file. It checks the protocol digest and writes raw.txt and results.json. Modes 0 through 3 denote empty flat space, homogeneous dust, periodic matched dust and isolated dust. For homogeneous dust a=(1+3Ht/2)^(2/3) gives exact t=x+Hx²/2+H²x³/12 and z=Hx+H²x²/4 for path x=2,4. Uniform and empty controls agree to better than 1e−11.

The solver uses RK4 separately for shell histories and ray propagation. Refining the radial grid from 512 to 1024 half steps per unit changed the tracked lengths, times and shifts by at most 9.1e−10. Doubling shell time steps from 32 to 64 changed them by less than 9e−12. The period comparison differed by at most 1.36e−11. The maximum shell first-integral residual was 7.24e−14. Initial isolated distance agrees with R131 within 3e−12. Sampled R/R₀ and R′/R₀′ along the rays and at return time exceeded .94. No shell crossing appeared during observation. These checks do not establish late-time stability.
