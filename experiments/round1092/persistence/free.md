# Timing without a bound core

### Free propagation of the same initial envelope

The low-amplitude C control was prepared because a dispersing packet might keep ticking. Before inspecting C, [linear.py](linear.py) projected the R494 profile onto its central fundamental orientation and solved its free massive wave equation. It discards the other internal components, replaces the axial boundary by a periodic one far away, keeps the R503 radial operator and evolves the prescribed Fourier mode pair by the exact leapfrog transfer matrix. The initial data satisfy ∂tψ=iωψ at fixed z, including for the kicked phase ψ∝exp(−iωz/2). With radial eigenvalue λ and discrete axial squared wavenumber κ², let θ satisfy 4 sin²(θ/2)=dt²(m²+λ+κ²). At n steps the transfer is cos(nθ)+iωdt sin(nθ)/sin θ. The endpoint forecasts (`linear.txt`) at t=900 preceded the first reduced C observations. The direct comparisons (`linearcheck.txt`) put all six nonlinear endpoint peak amplitudes above these predictions by .72%–1.77% relative to the free estimates. The kinematic speeds from the final displacement differ by less than .001. The leading massive mode thus accounts well for the spread of the weak packets.

After seeing C, [freeclock.py](freeclock.py) repeated that reduction throughout the trajectory, with the identical phase and speed estimator. The peak amplitude is normalized to the initial amplitude in each launch. Values for the amplitude gate below are minima across both rest and motion over 200–900.

|Shape|C minimum amplitude|Free minimum amplitude|C residual ppm|Free residual ppm|
|---|---:|---:|---:|---:|
|P|.04661|.04557|341|379|
|M|.04742|.04659|361|382|
|W|.14625|.14447|337|347|

The free and nonlinear variants pass the raw timing test for all three profiles. Only W passes the 5% amplitude gate. The free W residual at h=1 is 350 ppm. The free field here has one complex scalar projection, so its normalized overlap magnitude is one by construction. The full nonlinear runs also have minimum overlap magnitudes greater than .99998 in all three C cases. Primary (`free.txt`) and fine spatial (`freefine.txt`) results.

### Why the effect extends to other dimensions

As an independent continuum check, consider a free complex positive-frequency field with Gaussian momentum amplitude centered at k₀ along one axis. Its standard deviation in every direction is 1/L. Set ω(k)=√(m²+|k|²), sample along the central group speed v=k₀/ω(k₀), and use k₀=0 or m/2. This supplies a trajectory. It differs from locating the peak of the evolving numerical packet above. The phase on the trajectory is dominated by ω(k₀)−vk₀=m/γ, even though its envelope spreads. Expanding through quadratic order gives the field divided by its initial central value as

    exp(i m t/γ) (1−it/(m γ³ L²))^(−1/2) (1−it/(m γ L²))^((1−d)/2).

The first factor supplies the time dilation. The other two are longitudinal and transverse spreading. Their arguments shift the finite-time frequency. The full radial and axial integrals in [gaussian.py](gaussian.py) retain the complete dispersion relation. The exact RMS radius about the mean position satisfies R²(t)=dL²/2+t² Var(k/ω), where the variance uses squared momentum amplitudes. Results concern timing and the norm radius, a different localization observable from the clipped energy aperture.

|L|Timing residuals in ppm for d=1,2,3,4,5|Passing both amplitude and timing|
|---|---|---|
|17.25|246, 371, 497, 624, 752|1,2,3|
|26.2|209, 361, 514, 667, 821|1,2|
|50|−87, −52, −17, 17, 51|all|
|70|−84, −77, −70, −63, −56|all|

In d=3 at L=17.25, moving RMS radius grows by a factor of 6.11 while the 497 ppm and .05030 amplitude values pass both criteria narrowly. Timing alone does not select dimension three in these examples. A trajectory supplied by the free dispersion relation cannot demonstrate that motion emerges from an arithmetic medium.

The complete table (`gaussian.csv`) includes widths rescaled by √(3/d) to match RMS radii. To handle oscillatory phases, deform the momentum displacement contour through a positive angle less than π/4. The squared frequency has no zero crossed in this deformation because the imaginary part of the wavevector is parallel to its displacement from the center and the center momentum has magnitude m/2 or zero. Where Im(ω²)=0 and the contour has rotated, the displacement is opposite the center's projection and the real part of ω² remains positive. Integrate the axial Gaussian by Hermite quadrature and radial transverse part by generalized Laguerre quadrature. Comparing 80×40 at angle π/5 against 156×78 at π/6 shifts no classification and changes the fitted residual by at most .14 ppm.
