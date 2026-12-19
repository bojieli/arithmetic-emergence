# Independent verification of the two-wave calculation

The one-tick readout of [the original six-neighbor rule](../minimal/bareprotocol.md) works with no absolute spatial origin and a known axial period and orientation. Exact arithmetic bounds allow errors of up to 2 × 10⁻⁶ on each post-update field observation. The coherent launch phases matter. An unknown common phase can change the decoded residue undetectably, even if the receiver observes the entire counter-averaged history.

## What information remains after averaging?

Write δ = 2π/5, p = ab modulo five, and t = 2πw/(5L) with any real axial offset. On both launch slices the input at counter z is

    v = e (cos P + cos Q),     e = 1/4,
    P = 4t + δ(z + p) + α,    Q = 3t + 2δz + β.

The formula describes the completed loop. In the independent numerical implementation the loop is traversed with unit moves. The full update is applied before taking the mean over z. Every linear term has zero counter average since shifts only permute the five samples. The first visible signal is thus the average of 0.008 v log |v|. At a zero we use its continuous limit. The implementation clipping v² at 10⁻¹⁰⁰ changes the post-update amplitude by at most 0.008 × 10⁻⁵⁰ / exp(1), since the largest value of x log(c/x) on [0,c] is c/exp(1).

With S = (P+Q)/2 and D = (P−Q)/2, v = 2e cos S cos D. The logarithm of the magnitude separates into two logarithms and a constant. The expansion

    log |2 cos x| = Σ_{n≥1} (−1)^(n+1) cos(2nx)/n

follows by taking real parts in log(1+r exp(2ix)) and sending r to one from below. Multiplying by cos x gives coefficient (−1)^(k+1)/(2k(k+1)) at order 2k+1 for k≥1, by adding the two neighboring terms. The resulting series is absolutely convergent and represents the continuous product even at zeros. After the other cosine is multiplied in, the four phase combinations have integer pairs (r,s) multiplying (P,Q) given by (k+1,k), (k,k+1), (k+1,−k), (−k,k+1).

Averaging over z requires r+2s divisible by five. The remaining frequencies relative to 5t are as follows.

* For k=5d+1 they are d+1 and 7d+2.
* For k=5d+3 they are −d and 7d+5.

Here d is a nonnegative integer. Every such cosine has signed amplitude 0.008 e (−1)^(k+1)/(2k(k+1)). Thus k=1 gives two positive cosines of amplitude H = 0.0005. Their phases relative to their axial oscillations are 2δp+2α−β and δp+α+2β. For Z₁ and Z₂ defined by the negative-exponent DFT with normalization 2/L the ideal leading phase is

    arg(Z₁² conjugate(Z₂)) = 3δp + 3α − 4β     modulo 2π.

The remaining cosines perturb this phase. A shift of the origin adds (4τ,3τ) to (α,β) and cancels in the leading expression. The higher-order terms need an explicit bound before inferring the residue.

## Independent uniform bound over period and measurement noise

In units of H the absolute coefficient of a surviving cosine is 2/[k(k+1)]. A cosine of integer frequency f contributes to DFT bin j precisely if L divides f−j or f+j. The two conditions cannot coincide for j=1,2 and L≥5. For d = 0 to 300, certificate.py indexes contributions by enumerating divisors of these two differences. The largest retained frequency is 2105. It suffices to check L through 2108 because for larger periods only exactly matching frequencies can contribute. The sum over d>300 is bounded in absolute value by

    Σ_{d>300} 8/(25d²) ≤ 8/(25 × 300).

An absolute error ε in each real post-update observation contributes at most 2ε/H per DFT bin, including when the errors have arbitrary correlations. Add this and 10⁻⁴⁰ for clipping to the relative alias bounds. Call the respective results x and y. Both are below one half. A disk of radius x about a unit complex number subtends a half-angle arcsin(x). The combined phase error is therefore bounded by 2 arcsin(x) + arcsin(y). The rational check uses

    arcsin(x) ≤ x + x³/6 + (3/40)x⁵/(1−x²),

since the remaining positive Taylor coefficients decrease. All calculations through the decision inequality are rational. The reported decimals are rounded afterwards. The worst bound is at L=6. At ε=5 × 10⁻⁷ it is below 0.604917 radians. At ε=2 × 10⁻⁶ it is below 0.623339 radians and both measured magnitudes exceed 0.000299. These are inside the decision boundaries π/5 and 0.0001. A known launch offset 3α−4β can be subtracted before rounding. At nominal phases the nearest fifth-turn gives 3p, whose modular inverse multiplier is two.

There is also an all-length omission check. With either wave missing, only odd cosine orders 5r with odd r remain after the counter average. Their amplitudes are 0.002 × 2/(25r²−1). The first order can affect at most one of the two bins. The remaining orders together give less than (0.002/12) Σ_{r≥3} r⁻² ≤ 0.002/24. Adding two times the largest tested measurement error and clipping still leaves at least one magnitude below 0.0001.

## Which phase errors are unobservable?

Let both launch phases increase by jδ for integer j. This prepared field for product p is exactly the nominal field for p−2j at counter z+3j. The first argument receives +3j−2j=j counter units and the second receives +6j≡j. This counter translation commutes with every update. Every subsequent counter-averaged measurement is identical for those two descriptions, at the same spatial site. No estimator using only that record can recover an unknown common phase and the original product separately. The same reasoning applies to a shifted hidden counter origin, which changes the two phases in the ratio one to two and leaves the product unchanged when that shift is a whole number of counter units.

## Direct tests and limitations

The standalone C++ implementation constructs both loop legs and their inverses, then applies the neighbor differences explicitly at one x and y. It samples different positions, continuous axial offsets and discrete counter relabelings. All 10,725 nominal axial cases decoded correctly for each tested error setting, over 17 periods from 5 through 2111. The largest error was below 0.390 radians across these cases. The injected error signs aligned with the first-order derivative of the received phase or its negative. The rigorous bound covers every permitted sign pattern.

For 750 common fifth-turn offsets, all 600 nonzero-offset cases followed the predicted incorrect residue and the 150 zero-offset cases gave the product. A further 1,050 continuously shifted launches at seven other common offsets remained within the phase bound relative to the shifted prediction. With no correction and no noise, 849 returned a different product. Reversing the loop gave the negative product in 150 tests. Sharing the loop or deleting the twist gave zero in 150 tests each. All 2,520 supplemental one-wave trials abstained.

These are deterministic tests on prepared inputs. They use one entire neutral wavelength and five counter observations at each sample, an identified axis, a known period and a synchronized first reading. The proof concerns measurement error following the first update. It does not bound errors in input preparation, clock timing or an implementation's floating-point arithmetic. The arithmetic path is supplied externally.

Run python3 run.py with a C++17 compiler. The code uses only this directory. Verify the [test plan](protocol.md) and saved analysis with shasum -a 256 -c protocol.sha256 replay.sha256. The tests extend the primary study. The rational alias calculation and C++ dynamics were both implemented afresh after reviewing its code.
