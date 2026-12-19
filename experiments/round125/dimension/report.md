# A four-dimensional counterexample to dimension selection

In the reduced continuum problem a positive fourth power of the field permits a negative-energy bound profile in four dimensions. Its asymptotic flux is nonzero. This defeats a claim that finite exterior field energy and stability under dilation alone select three dimensions. The [independent variational argument](../variational/report.md) supplies an existence result beyond the trial family. The [dilute limit](../dilute/report.md) gives a stricter test.

## An analytic two-parameter trial

Use the normalized static energy at d=4,

    E = ∫ (|∇ψ|² + |∇φ|²/2 + φ⁴/4 − φ|ψ|²).

Divide mass and energy by 2π², the area of the unit three-sphere. Call the resulting mass N. Choose ψ² = 2N exp(−r²/R²)/R⁴. Solve −Δφ₀=ψ² to obtain φ₀ = N(1−exp(−r²/R²))/(2r²). Vary the amplitude t of φ=tφ₀ and the width via z=1/R². Direct integration gives

    E/(2π²) = [A+B(t²−2t)]z + C t⁴ z²
    A=2N, B=N²/8, C=(N/2)⁴ I/4,
    I=∫₀^∞ (1−exp(−x²))⁴ x⁻⁵ dx ≈ .18345007017.

The integral follows by two integrations by parts after substituting x². For N>16 the stationary t=A/B and z=B(1−t)/(2Ct³) give negative energy. Write G=Bzt² and U=Ct⁴z². The Hessian in log z and log t has diagonal 2U and 2G+12U and off-diagonal 4U. It is positive definite. The threshold 16 belongs to this trial family. It is an upper bound on the true threshold. The tail gives flux tN in radial units.

## Coupled numerical solution

We independently solved −Δψ−φψ=μψ and −Δφ+φ³=ψ² at prescribed mass. Use log radius s=log(r/R) and trapezoidal onsite weights r⁴ ds with gradient coefficient r² at edge midpoints. At the inner edge use the regular natural condition. At the outer edge use zero wave derivative and add the gradient energy of a harmonic exterior field, imposing rφ′=−2φ. The field nonlinearity outside the grid is omitted. Newton iteration solves the bordered block tridiagonal system including μ. A first coding error in an off-diagonal factor was corrected. At N=16.32 the original Gaussian seed converged toward a diffuse branch without satisfying the equations. Starting the solver at .55 of its trial width resolved this case. The full h=.005 runs give

* N=16.32, E/(2π²)=−.00492321, rms radius 20.1815, radial flux 15.2618.
* N=19.2, energy −.0826865, radius 9.55696, flux 14.8955.
* N=32, energy −1.576967, radius 4.74673, flux 13.64986.
* N=64, energy −13.57136, radius 2.75891, flux 11.82542.

At N=32 the h=.01→.005 energy change is .0000293. Extending the log interval from [−10,9] to [−12,11] at h=.01 changes flux by about 2×10⁻⁷. The measured boundary flux agrees with N minus the integrated cubic sink to 10⁻⁸. That identity also follows from summing the discrete equations. It checks implementation, without testing continuum truncation.

After convergence we counted negative directions of the real Hessian using block elimination. All runs had one unconstrained negative radial direction and negative mass derivative with respect to μ. Restricting to the mass tangent removes it by the Schur complement. Angular index two had no negative direction. The index-one translation eigenvalue was slightly negative at every resolution, shrinking about fourfold per halving of grid step, consistent with a zero in the continuum. No sign crossing was observed. This is a numerical curvature diagnostic, not a proof of time stability.

The separate Gaussian scan in general.py uses a Gaussian for both fields. Minimizing over field height and width found finite negative minima in d=3,4,5 for p=3 and d=3 through 6 for p=5, over the tested mass and width ranges. It found none for d=6,p=3. Those Gaussian fields do not test the asymptotic exterior.

## Units and scope

To restore coefficients K, D, β, q multiplying the four terms in order, the d=4 length unit is K√β/(q√D), field unit qD/(Kβ) and wave unit q D^(3/2)/(K^(3/2)β). The full action unit is KD/q². These formulas assume isotropic stiffness. The carrier bands may be anisotropic. Nonquadratic dispersion, higher derivatives, nonlinear change in the wave's rest frequency and finite propagation delay have been neglected. In d=4 some corrections have the same width scaling as U. The calculation cannot certify an exact microscopic bound state or its stability.

Run sh replay.sh for both trials and the numerical solver. The main JSON contains the four energies, constrained derivative, angular diagnostics, flux and grid controls.
