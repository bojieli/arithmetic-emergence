# What the second pulse channel adds

The difference of the two returning cosines hid the six axial drift pairs constructed in R232. Their sum, available from the same five counter samples, resolved every pair by over 8,860 noise units. This does not make the two-channel history a unique identifier. An exact local ambiguity remains in the full axial class.

## Measurement

Let αᵣ=(2/5)Σ_z q_z cos(2πrz/5) in units of launch amplitude. The earlier detector D=α₁−α₂ cancels the early interactions through tick three. Adding A=α₁+α₂ preserves information starting at the first update. Both channels cancel any direct neutral contribution. Given independent per-counter noise of 10⁻⁸ and an independent vacuum measurement, the noise in each channel has standard deviation s=√(8/5)×10⁻⁸ and zero cross-covariance.

For R232's three restricted-band drift pairs, the distances in A over the whole trajectory were 16,422s, 17,290s and 18,854s. The corresponding full-band pair distances were 8,861s, 10,849s and 12,836s. These are independent full nonlinear evolutions of the neutral field with an infinitesimal charged pulse.

## Exact sufficiency test

Use all axial cosine frequencies in the displacement and initial increment. Let T=20d. At vacuum the derivative with respect to these amplitudes of (A₁,…,A_T,D₄,…,D_T) has row rank 2T−3. Appending the local weighted interaction P raises this to 2T−2, at d=1,2,3. The augmented ranks are 38, 78 and 118. For A alone the ranks increase from T to T+1. In each case two valid reductions modulo primes give full row rank. This implies full row rank of the physical map, by the same argument as R230. The submersion theorem permits P to change locally at fixed two-channel history. This is an exact existence result with no guaranteed finite magnitude.

## Finite precision

The linearized certificate of R230 bounds differences of P for paired histories within s of each other and a combined coefficient ℓ¹ bound of .006. With both channels the certified upper bounds in the restricted band are 1.17×10⁻⁷, 2.01×10⁻⁷ and 4.44×10⁻⁷. With all axial frequencies they are 2.35×10⁻⁷, 1.086×10⁻⁶ and 3.862×10⁻⁶. The last two miss the 10⁻⁶ target. R238 revisits the numerical choice of estimator.

Using A alone also misses the target in all six upper bounds. A new d=1 full-band profile pair differed in P by about 1.37×10⁻⁶ at .243s separation in A and 12.85s in D. The channels convey complementary information. The newly constructed joint-channel pairs all failed to hide a change of 10⁻⁶, which supplies no general lower bound on identifiability.

This tests two measured projections of a spatially repeated probe in the specified axial family. It omits direct access to the neutral background, extra receivers, and independent probes.

Run `sh replay.sh` for stored measurement checks. Set `CERTIFY=1` to repeat the exact modular and interval calculations, and `FINITE=1` with NumPy installed to repeat the nonlinear examples.
