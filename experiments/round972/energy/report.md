# R972 | Momentum and energy of a boosted finite region

**The axial 1.29% speed spread is largely absent in spherical energy and momentum observables.** At R36 over 480–680 the predicted spread is .057% using stress and .116% using an energy centroid. These are reductions of 95.6% and 91.0% from R945. The observables come from a new continuum perturbation calculation, with the same isolated fields and impulse as R945. The original finite-amplitude runs did not record the full stress tensor. Their axial failure stands.

## Speeds divided by impulse

The primary comparison uses h=.5, dt=.04, over 480–680 in the sphere of physical radius 36, with no species calibration of the clock phase. R945 and R971 use the .008 launch. All other speeds are derivatives at zero launch amplitude.

| Estimator | W | M | P | Range as % of impulse |
|---|---:|---:|---:|---:|
| [R945 axial centroid](../../round945/impulse/report.md) |1.007571|.995241|.994668|1.290|
| [R971 phase gradient](../../round971/gradient/report.md) |1.001452|.999499|.999955|.195|
| Mean volume momentum / energy |1.004657|1.004236|1.004059|.060|
| Spherical energy centroid slope |1.001183|1.000030|1.000025|.116|
| Mean stress-corrected velocity |1.000196|.999630|.999644|.057|
| Stress flux from launch, refined dt=.02 |1.000280|.999627|.999636|.065|

At .008, substituting the stress velocities into the square-root prediction gives errors of −.247, +.424 and +.721 ppm in the measured rates. For .004 they are −.062, +.106 and +.180 ppm. Both the absolute and range criteria of 2 ppm survive, although R945's axial estimate had smaller errors. A common velocity does not account for all of the finite clock response. Rate calculation (`compare.txt`).

## Independent observables

Use speed-one coordinates with radius R equal to the quoted aperture divided by .712768189823743. For fields F including the vacuum and graph operator M, take the canonical densities, with graph averages understood,

    V = F² M[F²]/8
    e = (F_t² + |∇F|²)/2 + V
    j_i = −F_t ∂i F
    T_ij = ∂i F ∂j F + δij [(F_t² − |∇F|²)/2 − V].

These follow by differentiating the action with potential V, using symmetry of M. Energy and momentum satisfy ∂t e = −div j and ∂t j_i = −∂k T_ik. Drop a common 4π in all volume and surface integrals. Let E be the isolated energy in a fixed sphere. Let Q and P be the impulse derivatives of its energy first moment along z and its axial momentum. Use e, j and s for isolated energy density, outward current and radial stress at the surface.

An infinitesimal translation x and boost v of a spherical solution, measured on a fixed laboratory time slice, predict

    Q = A x + B v           P = C x + D v
    A = E − R³ e/3          B = R⁴ j/3
    C = −R² j/3             D = E + R³ s/3.

Translation gives the two x terms by integration by parts. The boost changes the energy by v(2j_z − z ∂t e) and the momentum by v(e + T_zz − z ∂t j_z). Conservation converts the time derivatives to boundary terms plus bulk terms which cancel the corresponding j_z and T_zz integrals. This derivation permits a breathing isolated solution with nonzero radial flux.

Use the average of (A P−C Q)/(A D−B C) as the stress-corrected velocity. This assumes locally boosted spherical motion as a template. Internal distortion and departing radiation can also change Q and P. The raw P/E control uses no boost assumption and retains a roughly +.4% common offset. Replacing x by t−300 in (P−Cx)/D instead of solving jointly shifts the primary results by at most .000002. The joint solution uses no prescribed trajectory.

The separate energy centroid is the least-squares slope of Q/A. This is the first-order position of a sphere recentered on the energy it contains. A fixed-aperture first moment divided by E gives slopes of .8695, .9765 and .9766. Recentring matters especially for W because A/E averages .866, versus .981 and .982 for M and P. Solving for the boost term in Q as well gives position slopes 1.001183, 1.000113 and 1.000082. The centroid and stress estimators share the same first-order fields. Their agreement does not independently verify the initial conditions.

## Angular projection and conservation checks

Use the R946 isolated field and its odd dipole response, including the externally imposed plane step. Spherical integration of Q or P selects only the first Legendre coefficient at linear order by angular orthogonality. The axial line detector also couples to higher odd modes. In R946 the third harmonic raises the predicted spread from .31% to 1.28%. The different radial weight and graph channels matter too.

Write δF = z u(t,r) for the full dipole and g = ½ F M[F²]. With primes denoting radial derivatives, the integrands for P and Q before multiplying by r² are

    −F_t (u + r u′/3) − F′ r u_t/3
    r [r F_t u_t + F′ (u+r u′) + r g u]/3.

For the independent flux check integrate −R² times the surface mean of δT_zr from zero to each sample time. The mean is F′(u+r u′/3) + r(F_t u_t−g u)/3. The incident step passes the sphere during this calculation. It vanishes throughout the readout aperture by time 445. At dt=.02, R36, the largest absolute difference between integrated and volume momentum divided by E in 480–680 is .000198. The maximum was .000791 at dt=.04. For the flux velocity use x=t−300 only in the small C term. Integrated flux (`balance.txt`).

Over 480–680 at dt=.02, errors in the integrated balances for E, P and Q, divided by mean E and window duration, stay below 7×10⁻¹⁰, 8×10⁻⁷ and 10⁻⁵ respectively. The Q balance includes the term −R³ times the surface dipole of radial current divided by three. Instantaneous balance errors are larger. The late coarse Q check reaches .0091 instantaneously and .000121 on average, so tiny late differences should not be resolved from that grid.

## Stability and limits

* At dt=.04, changing h from .5 to .24 moves each R36 stress speed by less than .000005. At h=.5, halving dt to .02 gives 1.000168, .999607 and .999617. The stress range is .0561% and the energy centroid range .1164%. At R28 and R42 the .04 stress ranges are .076% and .050%. Corresponding energy centroid ranges are .215% and .067%.
* Over 720–900 and 900–1072, the h=.5 dt=.0625 calculation gives R36 stress ranges of .107% and .054%. Energy centroid ranges are .224% and .003%. The last stress speeds are 1.000184, .999648 and .999673. A small final centroid range is consistent with reduced ringing. Time dependence and flux errors preclude an asymptotic equality claim.
* The estimates are linear in the impulse, retain all graph channels, and include energy of the scalar halo and radiation passing the sphere. A finite sphere has no unique separation of a moving body from its own radiation. The boost estimate presupposes the continuum kinetic law being tested and the supplied common speed. The strongest conclusion is detector dependence of the inferred finite-time acceleration. A direct finite-amplitude stress measurement would be needed to test this prediction without the perturbative approximation.

Run `bash replay.sh` for cached scores (`scores.txt`), rates and balances. Run `bash replay.sh full` to rebuild local CPU data with clang++ and the R408 environment. The source derives the pulse and dipole evolution from R946. Both estimators are retrospective.
