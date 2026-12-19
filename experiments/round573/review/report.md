# R573 • Can one detector see R570's split speeds?

**Yes, with controlled local preparations.** One detector at a fixed real field component distinguished R570 from two scalar-gradient controls. Two displaced sources recovered its three speed branches. Comparing a probe on two sign vacua gave an independent and much larger contrast than the global static energy test. The uniform branch by itself would have missed the difference.

I independently checked the two sign arguments and the nonlinear exponential estimate in [R570](../../round570/range/report.md). They hold with the stated assumptions. Below I derive a sharper, attained free exponential rate. This is the R570 modification using the nearest primitive interaction M, distinct from the seven-hop M of R372. The local sign cancellation itself works for either M.

## One detector, two kinds of experiment

Take d²X/dt²=−GX−X M(X²)/2, a=5h, G=Σ Dᵢ* C Dᵢ, Dᵢ=(Uᵢ⁵−I)/a. Compare three laws with C=A I+B(U_W+U_W*) and identical scalar time inertia.

| Law | A | B | Uniform squared speed |
|---|---:|---:|---:|
| Common unit | 1 | 0 | 1 |
| Common, matched trace | .75 | 0 | .75 |
| Split R570 | .75 | .125 | 1 |

All three preserve the same constant and periodic sign vacua. With a fixed scalar detector at x=y=w=z=0 and a perturbation ε=.05, both tests below use the nonlinear force and zero initial velocity. No acceleration is directly sensed. Time reversal gives the estimator

    a_est = [16(X(T)−X(0)) − (X(2T)−X(0))] / (6T²).

For a smooth trajectory its bias is O(T⁴). The integration step is separate.

### Signed envelope

Prepare Xᵢ=sᵢ[1+ε cos(k xᵢ h)], k=π/2, s any periodic residue sign. Measure R(s)=−a_est/(s₀ ε k̂²) with k̂=2 sin(ka/2)/a. In the initial-acceleration limit

    R(s) = s₀ (Cs)₀ + common interaction residual.

This follows exactly because D annihilates s, C acts along W only, and the sign-normalized nonlinear term is identical for every s. In particular, the difference from the all-positive preparation cancels the whole potential without linearization or knowledge of M. Directly regarding R alone as a squared speed would be biased. For h=.2 the common residual is about .00674.

Test the uniform background, reversal of the detector residue alone, R570's mask t+w=0 in centered coordinates, and reversal of the w=1 plane. For both the single and tilted masks s₀=−1 and both W neighbors have sign +1. The ratio difference compared to uniform is −4B. Reversal of the w=1 plane gives −2B.

| h=.1, T=.02, dt=.00125 | uniform | one flip | tilted | w=1 | one minus uniform |
|---|---:|---:|---:|---:|---:|
| Common unit | 1.001448 | 1.001448 | 1.001448 | 1.001448 | 0 |
| Matched trace | .751448 | .751448 | .751448 | .751448 | 0 |
| Split | 1.001448 | .501448 | .501448 | .751448 | −.5000003 |

The contrast is **312.5 times the global one-flip deficit** .0016 in R570. The .501448 entry is a local response to a superposition. It is not a fourth eigenvalue.

For a general symmetric homogeneous principal tensor B(n) with B(n)1=1, flipping only the detector residue gives the local directional sign-normalized response 2Bᵢᵢ−1. Its contrast from uniform is −2(I−B)ᵢᵢ, versus −4(I−B)ᵢᵢ/N globally. This assumes the continuum gradient form and cancellation of the interaction residual. If B≤I and translations are transitive, zero local contrast forces B=I in that direction. Indeed all nonnegative diagonal entries of I−B vanish, hence so does the matrix. A single direction cannot test anisotropic alternatives, and dropping the upper bound allows opposite eigenvalue shifts to cancel. Six independent dyads suffice to test a spatial quadratic form in three dimensions. The result assumes spatially resolved preparation of residue signs and a shared calibration across preparations.

A follow-up noise simulation added independent Gaussian errors to all three scalar readings in each of the two preparations. Classify as split below contrast −.25. At h=.1 the test got 4096/4096 per law at noise RMS 10⁻⁷. At 10⁻⁶ it missed 48 split trials and produced 49 and 45 false positives for the unit and matched-trace controls. This covers sensor noise alone. T cannot be shrunk arbitrarily in noisy measurements because standard deviation grows as T⁻².

### Compact kicks

Skip the extended envelope. On a sign vacuum add ε at one site, displaced from the detector by +5X, +5X+W or +5X+2W in microscopic steps. These sites lie outside its primitive M neighborhood. Thus the exact normalized response a² Ẍ₀/ε is A, B and zero respectively. Two local interventions and one fixed detector determine A and B in the given model family. The null port checks for an extra coupling. The speeds follow by taking the square roots of A+2B cos(2πj/5).

At h=.1, T=.02 and dt=.00125 the split uniform-vacuum estimates were A=.75000166, B=.12500038, giving speeds 1.00000121, .90953623, .74009918. The single-flip background agreed to seven decimal places in speed. The maximum squared-speed error over both backgrounds, both meshes, three laws, two integration steps and T=.01,.02,.04 was 2.69×10⁻⁵. These short-range observations identify parameters using the known range and shape. A general long-range law could imitate those entries while changing other links. This does not measure signal arrival times or demonstrate universal propagation.

The periodic CPU simulation used sizes (4/h,5,10,5) at h=.2,.1. The y fifth step therefore wraps to itself, while nearest y hops still twist the counter. The x probe and the W ports are distinct at both spacings. This is a deliberately compact transverse geometry. The largest relative energy drift at t=.08 was below 5.4×10⁻⁶. Halving the step at h=.1 reduced the split T=.02 contrast error from about 1.2×10⁻⁶ to 3×10⁻⁷.

## Cone audit and stronger bound

The R570 calculation is valid. The cross term in its real Jacobian uses Cauchy–Schwarz followed by completing a square. Its Cauchy disk bound follows since 3−cosh(1)>0. The following direct estimate avoids that disk remainder.

Let d=hλ, 0<d≤1/2, with n a unit spatial vector. Write φ(q_W+i d n_W)=R+iI, φ²=(3+cos z)/4, and bᵢ(z)=(2/5) sin(5zᵢ/2)φ(z_W). Define α=5d/2 and L=Σ nᵢ² sin²(5qᵢ/2). For z=q+i d n, using |sinh(αnᵢ)|≤|nᵢ| sinh α, the squared norm can be bounded after division by [(2/5) sinh α]². The cosine term alone is ≤R²(1−L), the sine term ≤3 I² coth² α, and the cross term ≤2√3 R |I| coth α √L by Σ |nᵢ sin(5qᵢ/2)|≤√(3L). Completing the square now yields the valid estimate

    ||Im b(z)||² / [(2/5) sinh α]² ≤ R² + 6 I² coth² α.

Set c=cosh d and v=cos q_W. If v≥0, R²−I²≤(3+vc)/4. If v<0, R²−I²≤(3+v)/4. In both cases the deficit below (3+c)/4 is at least (1−v)/4. Also R²≥(3−c)/4, I²≤(1−v²)sinh²d/(64R²). A sufficient condition for R²+6I² coth² α≤(3+c)/4 is

    sinh²d + 6 [sinh d coth(5d/2)]² ≤ 8 R² .

The left is bounded by sinh²(.5)+6[cosh(1)/(2 cosh(.5))]²<3.09, using coth(5d/2)≤coth(2d) and monotonicity of cosh(2d)/(2cosh d). The right is at least 2(3−cosh(.5))>3.74. This proves the bound.

For complex B, |Im √(Σ Bᵢ²)|≤||Im B||. Equality in the final frequency supremum is attained at q=0 and n along W. Consequently the exact largest imaginary frequency over directions and real momenta is

    κ = [2/(5h)] sinh(5hλ/2) √[(3+cosh(hλ))/4]
      = λ [1+(53/48)(hλ)²+O((hλ)⁴)].

The primary free term has limiting coefficient one. For the full interaction, the unweighted infinity norm of M is 1.5 and its weighted ℓ² norm is at most .75+.75cosh(.5), by summing the norms of its invertible shifts. Hence the force difference on a background bounded by A₀ is Lipschitz with coefficient (.75+.75+.75cosh(.5)) A₀² < 2.35 A₀². The R562 positive Duhamel comparison yields Ω²=κ²+2.35 A₀² and speed Ω/λ. The proof concerns uniformly bounded fields with no global pin. On periodic domains it requires the image construction of R562. Linearizing at zero and comparing smooth free data excludes smaller **uniform** limiting speeds, as claimed in R570. This does not require every polarization to move at one.

## Independent sign audit

Right translation by (a,b,c,d) in centered coordinates shifts t+w by c+d+(xb−ya)/2. A shift preserving the zero mask at every vertex must have a=b=0, c+d=0, since t+w starts at an arbitrary value. Reflection in W yields c−d=0 as well. The intersection is the identity residue. For a homogeneous quadratic kernel, sign invariance forces its entries between opposite signs to vanish. Left translations and the reflected mask thus force all supported shifts to have identity residue. The argument is about the entire transport law. Equality of constant sign-vacuum energies alone holds automatically in the split counterexample.

The binary rank also admits a direct proof. Extend scalars to a characteristic-two field containing fifth roots of unity. Rank is unchanged. Translate the indicator of t+ax+by±w+c=0 over c. Fourier transformation on those five c values gives the constant plus four characters with frequencies j(a,b,1,±1), j≠0. These characters of the additive coordinates (x,y,t,w) are independent because 5 is invertible. Each sign yields 1+4·25=101 dimensions. The two families overlap only in the constant character, so the combined rank is **201**. The independent exact binary computation gives the same numbers.

## Replay

Run `sh replay.sh` and `shasum -a 256 -c checksums` in this directory. The numerical audit in bound.py uses the directly expanded gradient symbol and 200,000 random directions and momenta per shift. probe.py integrates the full nonlinear scalar equations and records scalar readings as acceleration estimates. recover.py reconstructs the speeds. The supplied sign vacua, calibration, intervention points and known model family remain inputs.
