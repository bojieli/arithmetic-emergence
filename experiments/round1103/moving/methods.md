# Numerical and reproduction notes

## Dynamics

R1099 provides the group Z25 × Z5, with character exp(2πiy/5). For data independent of x, every (x+1,y) edge has zero gradient and stays zero by translation symmetry, including during nonlinear evolution. That closure is exact for the homogeneous spatial operator. In speed-one units write u=X−1, F(u)=u(2+u) and Δ₅F=2F_y−F_{y−1}−F_{y+1}. Then

    u_tt = (∂ρρ + ∂ρ/ρ + ∂zz)u − (1+u) Δ₅F/16.

The free control substitutes −Δ₅u/8. Energy density is the y mean of half the sum of squared velocity and gradients plus (F_y−F_{y+1})²/64. The free potential is (u_y−u_{y+1})²/16. The x-invariance and axial symmetry are separate restrictions. Physical distances multiply the simulated lengths by c=.712768189823743. Energy numbers use the speed-one volume convention of R1101. The fractions are independent of a common volume conversion.

[five.cu](five.cu) uses the R1092 fourth-order centered spatial stencil, even reflection at ρ=0 and the axis limit 2∂ρρ. Leapfrog time steps include centered damping 2σu_t with σ=.25 times the cube of the maximum normalized penetration into an absorbing layer. Layers span the outer 800 units and the last two cells are fixed. No independent boost of a preformed solution was used. [control.cu](control.cu) changes only wall locations or moving amplitude in the extra interventions. The Gaussian tail makes the fixed initial boundary cells numerically negligible.

Every 100 units the code records local energy density in a cylindrical window ±360 in z and 160 transversely. [reduce.py](reduce.py) weights each ring by its area inside the requested sphere times h, including the central half-cell. The outermost z slices are midpoint quadrature. E100 maximization over ±200 uses a correlation of radial slices, checked at zero displacement against direct quadrature. The maximum can be poorly determined when energy forms a shell. The total launch energy sums all rings. For the initial data of [the protocol](protocol.md), its continuum integral is

    A² (πW²)^(3/2) [ (2m²γ² + (3+v²)/(2W²))/4
                     + A²(1−cos(4π/5))/(256 × 2^(3/2)) ].

The last term vanishes in the free model. See [independent energy check](analytic.py).

## Timing and detector

The recorded line is ρ=10, spanning ±240 around the nearest mesh point to z=vt, every unit. It contains q,p and the scalar mean. A quadratic interpolation of the peak in |q|² gives the brightest point. Eight-node Lagrange interpolation yields the phase at the nominal and peak paths. [centroid.py](centroid.py) uses the intensity centroid in the recorded span and an independent energy centroid inside radius 150. It estimates the phase gradient from the difference of arguments one unit apart at the nominal path. These centroids depend on the detector aperture.

[score.py](score.py) implements the primary time and energy tests. [track.py](track.py) and [centerscore.py](centerscore.py) compare fitted velocities and smoothed proper ages. Smooth velocities come from the derivative of a quadratic Savitzky–Golay fit on windows of 201, 501 or 1001 unit samples. Cumulative ages integrate √(1−v²) by trapezoid. Rest phase is linearly interpolated against rest age onto moving age. Slope comparisons keep the same lab interval for the moving record. Endpoint and RMS differences subtract the initial phase difference of the scored interval. Reflection b→−b reverses both the oscillation and its spatial phase gradient, while leaving group velocity fixed.

[freecheck.py](freecheck.py) independently evolves the free Gaussian by Fourier integration in z and Bessel quadrature in ρ. The projected initial momentum is −i[ω+v(k_z−k)] times the projected field at each wave vector. Use either the continuum frequency Ω=√(m²+|k|²), or Ω_d=2 asin(dt Ω/2)/dt and the centered velocity factor sin(Ω_d dt)/dt. This check retains the continuum spatial operator, samples phase every 20 units after removing the nominal carrier and excludes no launch modes other than Gaussian tails at eight axial standard deviations and radial transform argument 40.

## Reproduction

Run bash replay.sh here to check input hashes and regenerate analysis from the archived compact traces. Dependencies are Python, NumPy and SciPy. The R1101 ideal radial files provide their original comparison. Data for 19 simulations reside in compact, with paired centroid files. No remote access is needed for analysis.

Original GPU setup used NVIDIA M403, CUDA 13.1, binary64, architecture sm_90. Process scripts are archived as a record. The original reserved paths and GPU assignments were specific to this session. For independent numerical reproduction compile five.cu, control.cu and transfer.cu with nvcc -arch=sm_90 -std=c++17 -O3. For every row of plan and extra run five with columns 3 onward as positional arguments and save stdout as the name in column 2 followed by .bin. Use control for rows of follow and transfer for rows of more. Run reduce.py and centroid.py with plan extra follow more as arguments in that directory. The reducers skip existing compact files. Use a new directory for independent recomputation.

The comparison R1101 uses cell-centered spherical volumes and a forward-link gradient energy. Our detector uses the analytic r=10 mesh node, while R1101 averages r=9.5 and 10.5 on h=1. Cylindrical and radial sponge geometries differ. The widened absorber also changes the core background. These discretizations should converge locally before boundary influence, without a reason to agree bitwise.
