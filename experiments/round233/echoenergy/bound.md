# A uniform absolute energy error below 0.045

Use the 121 **decimal** weights in robust.json, applied to the normalized noiseless point return through tick 120. The energy is in the unit-displacement, site-sum convention. This is an analytic bound with a finite integer calculation, conditional on the code implementing the indicated operations. The scope is the linear equation, the specified temporal modulation and half kick, and a spectral measure invariant under λ ↔ L−λ on [0,L] with L=12×1.20890894205034952. It covers arbitrary finite regular bipartite geometries with these weights. It need not cover nonlinear finite pulses or unpaired spectra.

## Reduction to a scalar maximum

Write E(λ) for the single-mode energy in report.md, and H(λ) for the weighted sum of its 121 return values. The point launch has a probability spectral measure. Its error is bounded by the largest absolute value of the paired function

    F(λ) = [H(λ) + H(L−λ) − E(λ) − E(L−λ)]/2.

H is a polynomial of degree at most 120. We bound the error of approximating the paired E alone by a polynomial, so large extrapolated values of H outside the spectral interval need no estimates.

## Analytic tail

Let A=1+r−.04λ and B=1+1/r−.04λ where r is the second background factor. Half the four-step trace is

    z = 1 + [A²B² − (A+B)²]/2.

The mapped ellipse λ=L(1+(w+1/w)/2)/2, |w|=1.01, has real part in [−.001,14.508] and absolute imaginary part below .073. For real part above 14 its absolute imaginary part is below .028 by the ellipse equation. On this rectangle A and B have modulus below 2.01. The polynomial on the real interval decreases since z′=−.04(A+B)(AB−2) and AB>2.015. Direct endpoint evaluation using 1.00352172164<r<1.00352172166 gives z(14)>−.99732 and z(14.508)>−.999905. The second derivative .0016(A²+4AB+B²−4) has modulus below .046. Moving vertically changes the real part of z by at most .023 times the squared vertical displacement. Consequently Re z>−.99993 throughout the ellipse and its interior.

With s=(1−z)/2 the factor θ/sin θ has an analytic continuation

    ∫₀¹ (1−s)^(−1/2) (1−s t²)^(−1/2) dt.

Both real parts under the square roots exceed .000035, so its modulus is below 30000. Each transfer entry is bounded by 3.01⁴, |p|<1.6 and the quadratic multiplying this factor is bounded by 600. With the overall factor 200 the mode energy has modulus below 10¹¹. Expanding the function in powers of w and 1/w on the ellipse bounds its Chebyshev coefficients by 2×10¹¹×1.01^(−j) by the contour integral formula. The omitted terms after degree n=5000 sum to at most 2×10¹¹×1.01^(−5000)/.01 <10⁻⁸.

## From the finite grid to the full interval

Replace paired E by the degree-n approximation above. The resulting error function at λ=L(1−cos φ)/2 is a real trigonometric polynomial P of degree at most n. The estimate ||P″||∞ ≤ n²||P||∞ follows directly from differentiating trigonometric interpolation. At any point the second derivative uses the value there with coefficient −(2n²+1)/6 and the values shifted by πj/n with coefficients (−1)^(j+1)/(2 sin²(πj/(2n))) for 1≤j<2n. These coefficients follow by twice differentiating the finite cosine sum with half endpoint weights. Their absolute sum is n², as seen by applying them to cos(nφ) at zero.

Set M=12500 and sample φ=2 atan(i/M) for i from 0 through M, so λ=L i²/(M²+i²). Reflection supplies the other half of the interval and the periodic extension. Every angle is within 1/M of a sample. At the maximum absolute value the first derivative vanishes, so the lost fraction is at most n²/(2M²)=.08. The integer calculation puts the paired grid error below .041. Hence

    ||F||∞ ≤ (.041 + 10⁻⁸)/.92 + 10⁻⁸ < .045.

## Fixed-point allowances

certificate.py scales by 10¹²⁵. The decimal logarithm uses 170 digits with correctly rounded Decimal.ln. The constant r is truncated to within two fixed-point units. Every floor division in a normalized recurrence introduces less than one such unit before error propagation. Coefficient errors are below 20 units including grid rounding. Since |A|, |B|<2.01, the transfer and its fixed-point approximation have state magnitudes at tick j bounded by 4^(j+1). Inductively their absolute discrepancy is bounded by 100(j+1)4^(j+1) fixed-point units using the coefficient bound. Multiplying by the sum of absolute weights below 3131 and accounting for division by g leaves less than 10⁻²⁵ absolute error through tick 120. The four-step trace and quadratic have absolute errors below 10⁻¹¹⁰.

For θ/sin θ perform three halvings, replacing z by √((1+z)/2) and dividing the factor by this new cosine each time. Integer square roots round down to within one fixed-point unit after scaling. The first new cosine exceeds .006 and the others exceed .7, so division and the three square roots together amplify input errors by less than 10¹². At the final argument |s|<.04. The power series coefficients start at one and have ratio 2j/(2j+1), obtained by differentiating the integral expression. The degree-32 tail is below .04³³/.96. With the three cosine divisors and the energy prefactor this contributes less than 10⁻³⁵ absolute error. The combined allowance is negligible relative to the gap between .040103 and .041. The precise printed decimal digits beyond these allowances are computational diagnostics.
