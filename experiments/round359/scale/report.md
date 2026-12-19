# What did we put into the attraction?

Our radial model uses one reciprocal scalar coupling. It lowers the energy where matter overlaps a field of the favored sign. Its static weak limit already attracts identical sources. This study tests which configurations that assumed interaction permits. R125/dilute previously established the conditional weak-action dimension argument. The present comparison varies coupling and normalization explicitly, checks fixed densities and stationary branches separately and adds a charge versus energy test.

Write dμ=S r^(D−1)dr with S=1 or the area of the unit sphere, and unit action ∫|ψ|²dμ. At rest the energy is

    E=K+G+V−I
    K=∫|∂rψ|²dμ, G=½∫|∂rΦ|²dμ, V=∫Φ⁶dμ/6, I=g∫Φ|ψ|²dμ.

For normalized Gaussian matter and Φ=b exp(−r²/2R²) with the same width, C=S Γ(D/2)/2 gives

    E=D/(2R²)+DC b² R^(D−2)/4+C b⁶ Rᴰ/(6·3^(D/2))−g b (2/3)^(D/2).

For D=2,3 take b=t/R² and t large enough to dominate the first term. The remaining positive terms are smaller at large R. For D=4,5 complete the square in √G using |Φ(r)|≤√[2G/(S(D−2)r^(D−2))]. Radial integration by parts and Cauchy give ∫|ψ|²/r² dμ≤4K/(D−2)². Interpolating powers with unit action yields

    I−G ≤ g² [4K/(D−2)²]^((D−2)/2)/(2S(D−2)).

For K≤1 this excludes negative energy at g≤1, S≥1. For K≥1 minimize the local sixth power against the coupling. The radial estimates |ψ|²≤2√K/(Sr^(D−1)) and ∫|ψ|²/r dμ≤2√K/(D−1) then give

    I−V ≤ (5/6) g^(6/5) (2√K/S)^(1/5) (2√K/(D−1))^((D−1)/5).

This is below K for D=4,5 and g≤1, S≥1. Trial energies at g=100 are negative in all four dimensions under both conventions. Binding at one chosen coupling cannot select D. For a nonzero limiting flux, gradient energy includes a multiple of ∫ r^(1−D)dr at infinity, which diverges in D=2. The static exterior condition is an extra criterion.

## Three-dimensional far field

At a minimizing field for fixed nonnegative density, −ΔΦ+Φ⁵=g|ψ|². Comparison with the unscreened Poisson solution bounds Φ by g/(Sr) and by g√K/S, the latter from the radial identity ∫|ψ|²/r dμ≤√K. The fraction lost to screening is ∫Φ⁵dμ/g≤(5/6)g⁴K/S⁴ by splitting at r=1/√K. For a stationary pair, dilation and variation of the field give 2K=G+3V and I=2G+6V=4K. Therefore √K≤g²/(4S) and the loss is at most 5g⁸/(96S⁶). This explicitly bounds screening on the weak branch. The independent fixed-Gaussian solve uses F=SrΦ/g and scaled radius u, with 0≤F≤erf(u). Its missing far integral is estimated by tail bounds, without interval control over numerical quadrature.

For g=S=1 the joint stationary calculation gives E≈−.0269361 and outgoing static flux fraction .988879. At g=.125 the RMS radius is about 593 and the loss about 7.13×10⁻¹⁰. These are prepared stationary solutions in a radial scalar model. No gravitational metric, free fall or formation is inferred.

## A failure of proportionality

For g=S=1 and variable action A, the predicted far charge per action loses order A⁶ while the binding energy per action changes at order A². A constant multiple of mA+E for any fixed m cannot account for both scalings. Fitting the two free coefficients to A=.25 and 1 misses the flux per action at A=.5 and .75 by .002056 and .003868. The last mesh change in these residuals was below 8.5×10⁻⁸ and extending the domain changed them by less than 3.3×10⁻¹³. This tests a particular candidate energy and a static far-field observable. It does not measure inertial mass directly.

Run bash remote.sh to reproduce all numerical work on cloudml. See trial.py, cloudcheck.py, the R352 copy radial.py, branch.py and mass.py. The trial scan and the subsequent questions were sequential. These checks are internal to the model.
