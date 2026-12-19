# Local nonlinear launch

Write X=1+u, f(X)=X⊙M(X²)/2, M=DᵀD and D=(shift−I)/√8. Introduce an auxiliary parameter λ in the rest equation uₜₜ=−f(1+u)+λB uₛₛ. At each requested rest coordinate s, initialize the zeroth-order motion with Gaussian displacement F(s)cos(2πKj/5) and velocity mF(s)sin(2πKj/5). The tangent in λ starts at zero because the data are independent of λ. For the zeroth coefficient U and first coefficient η,

    Uₜₜ = −f(1+U),
    ηₜₜ = −f′(1+U)η + B Uₛₛ.

The first solution accounts for all nonlinear site terms and no spatial propagation. The second gives the first response to propagation. For slowly varying data on bounded time intervals, each insertion of the spatial term brings two derivatives. Formally, omitted fourth and higher spatial derivatives enter at order W⁻⁴. This counting is not uniform on the whole moving slice as W or elapsed time grow, and the numerical test does not assert such a bound.

The [local solver](jet.cpp) uses Taylor coefficients in spatial increment ξ and λ. For each label store

    U + ξ Uₛ + ξ² Uₛₛ/2 + ξ³ Uₛₛₛ/6 + λ(η+ξ ηₛ).

The same representation holds for velocity. Multiplication of these polynomials followed by truncation differentiates the full cubic force. The code adds B times twice the second spatial coefficient to the λ component, and B times six times the third coefficient to the λξ component. This is an exact differentiation of the site equations at the retained orders. The local integration uses an extrapolated RK4 step formed from one full step and two half steps, with absolute step at most 1/12. The calculation covers positive or negative times as dictated by the launch coordinate.

At each laboratory position x use s=γx, t′=−γvx/B. Evaluate U+η and γ(∂t′−v∂s)(U+η). The control with no spatial correction keeps U alone. The linearized control replaces f by its vacuum derivative, reproducing the explicit free solution in [R1206](../../round1206/local/methods.md). Neither variant requires interpolation of a spatial trajectory on the tilted slice. These are preparation models only. The laboratory evolution always uses the full nonlinear graph force and, outside the homogeneous controls, the prepared completed edges.

[generate.py](generate.py) imports the R1206 laboratory solver and changes only the source of its initial fields. [analyze.py](analyze.py) reads R1206 stationary traces with the same grid, timestep, amplitude, width, graph mode and edge setting. In the CSV files linear=1 means linear site preparation. jet=12 or 24 gives the reciprocal of the largest local integration step. corr=1 includes η and corr=0 omits it. div is h/dt. The moving versus stationary comparison uses monotone phase inversion, with ordinary cubic interpolation to evaluate the direct phase difference. Edge energy and aperture use the same definitions as R1206. Each carrier runs separately.

Run bash replay.sh to verify histories and recompute comparisons. With SOLVE=1 in a fresh copy without the data directory, the script rebuilds and runs up to four CPU workers. The stationary and linear reference files from round1206/local are required. No GPU is used.
