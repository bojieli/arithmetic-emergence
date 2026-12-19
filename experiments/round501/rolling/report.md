# R501 · Clocks in an evolving scalar background

**The special-conformal first variation predicts all three radial orig clocks.** Using the actual PDE acceleration at launch gives central clock errors below 6.7 parts per million of the infinitesimal signal on the finest grid through t=300. Simply adding a uniform velocity or differentiating the static profile scaling leaves preparation errors. At finite H the distinction between a homogeneous rolling exterior and a specially transformed exterior matters.

## Data and calculation

Use the R494 four-harmonic pure and mixed starts at ω=.394591845 and the weak mixed start at .407. The 125 fields evolve with the orig force, no applied driving, pinning, projection or damping. The radial code evolves u=r(X−1), using odd continuation at the center, fourth-order spatial differences and leapfrog. Central X is recovered from the first three radii by even extrapolation to order six. The domain ends at 400, outside the tested central causal interval. The test concerns the central worldline in an isolated radial solution. The phase is the unwrapped argument of the k=2 counter projection contracted with the initial carrier. The strongest single component gives a second readout.

Write the reference solution as F and P=∂tF. In 3+1 dimensions the homogeneous quartic wave equation is invariant under the special conformal map in R500. Differentiating that map at H=0 gives

    δX = t F + tr ∂rF + (t²+r²) P/2.

Thus δX(0,r)=r²P/2 and δP(0,r)=F+r∂rF+r²(ΔF−∇V)/2. The last term uses the same unprojected force and discrete Laplacian as evolution. We simultaneously evolve the unperturbed orbit and the derivative of the numerical equations. The central prediction is δX=tF+t²P/2, so the phase derivative against H is t²φ′/2. This needs no stationarity or exact harmonic assumption.

The four measurement intervals are [10,50], [50,90], [100,200] and [200,300]. In each case divide the discrepancy in phase advance by the predicted change in phase advance induced by H. A ppm below means a millionth of that change, not of the whole clock reading.

## Derivative results

| clock | max ppm using synchronized momentum, h=.5 dt=.0125 | max ppm using spline phase derivative, same mesh | max relative field-vector error, 100…300 |
|---|---:|---:|---:|
| pure | 6.38 | 2.23 | 9.84e−6 |
| mixed | 5.78 | 1.72 | 6.38e−6 |
| weak | 6.68 | 2.36 | 5.76e−6 |

The pointwise momentum and the derivative of the interpolated phase differ at second order in the time step. At h=.5, dt=.025 the first-column maxima are 25.7, 23.3 and 26.7 ppm. For h=1, dt=.025 they are 24.9, 22.5 and 26.5 ppm. Centered differences of independent nonlinear ±H trajectories at H=10⁻⁶ and h=1 dt=.025 reproduce the directly evolved phase derivative to within 2.27 ppm of the predicted signal. Doubling H roughly quadruples the discrepancy in the most sensitive interval.

Controls at h=1 dt=.025 include the R500 bare velocity δP=1 and instantaneous scaling δP=F+r∂rF, both with δX=0. The pure clock shows 1.32% and 1.31% relative error respectively over [50,90]. All three controls have maximum full-field discrepancies between 4.85% and 6.79% over 100…300. Replacing acceleration with the initial harmonic series acceleration gives less than 54 ppm phase error across the panel, but is unnecessary.

## Finite roll

First add exactly ±H times the above derivative data to the initial profile. At large radius this gives the rolling solution 1+Ht apart from the object's tail. Compare reference phases interpolated at s=t+Ht²/2. For H=.001 h=.5 dt=.0125 the maximum odd discrepancies over four intervals are .210%, .179% and .097% of the paired signal for pure, mixed and weak. The even discrepancies divided by the odd signal reach 1.97%, 1.80% and 2.61%. Halving H roughly halves this normalized even error. The even part is not explained by discretization. This is a specific finite-amplitude lift of the tangent data. A nonlinear phase-shifted launch such as R500 can differ at order H².

For a separate control, evaluate the full initial slice of the conformal map using the true nonlinear solution at the required positive or negative time for each radius. With b=H/2 and D=1−b²r², the time and radius at launch are br²/D and r/D. The transformed rX equals the original r′F there. Its velocity follows from the chain rule with derivatives (1+b²r²)/D² and 2br/D². Sample radii through 320, using sixth-order spatial interpolation and a local Taylor expansion around the nearest reference time step. Outside 320 continue a transformed vacuum with the static initial monopole. This exterior is beyond the central measurement window. The central time prediction becomes t/(1−Ht/2).

At H=.001, h=.5 dt=.0125 the maximum odd and even errors of this control are 3.00 and 2.10 ppm across all three clocks. The largest absolute phase discrepancy is 5.56×10⁻⁵ radians. At h=1 dt=.025 the maximum errors are 11.35 and 14.41 ppm. Using the linearized prediction t+Ht²/2 for the fully transformed starts instead leaves about 19.5% even error in the last interval. The transformed vacuum is spatially varying already at H². This is a check of the known continuum symmetry, not an exact finite-H result for the homogeneous rolling exterior.

## Replay

Run sh replay.sh with cloudml3, NumPy and SciPy. The 93 center trajectories and paired derivative diagnostics are archived locally. In results.txt tangent rows give four interval errors for the carrier and four for its strongest component, then the maximum relative vector error. Finite rows give odd and even interval errors, then the odd phase differences at 90 and 300. In limits.txt each H row gives the finite difference versus the direct tangent, then the odd and even comparison to the phase interpolation. In mapscore.txt rows give odd and even errors then the largest absolute phase error in radians.
