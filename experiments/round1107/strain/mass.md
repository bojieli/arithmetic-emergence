# Why the axial preparation nearly preserves invariant mass

For a Gaussian with widths W_r, W_z and amplitude B, write I = π^(3/2) B² W_r² W_z. Integrating the specified launch over all space and averaging y gives

    E = I [(2m²γ² + 1/W_r² + (1+v²)/(2W_z²))/4
           + B²(1−cos(4π/5))/(256 × 2^(3/2))]
    P = v I [m²γ² + 1/(2W_z²)]/2
    S = γmI/2.

P is minus the integral of X_t X_z. S is the initial angular momentum of the selected harmonic, equal to m/2 times the integrated current J for these pure data. Its equality across launches follows algebraically. There is no assumption of its subsequent conservation under the nonlinear graph coupling.

Let E₀ and I₀ denote their unmodified rest values and C = I₀ [m² + 1/(2W²)]/2. For axial width W/γ, I = I₀/γ exactly, and the integrated expressions reduce to

    P = γv C
    E − vP = E₀/γ
    γ(E − vP) = E₀
    γ(P − vE) = v(C − E₀)
    E² − P² = E₀² − v²(C − E₀)².

Thus the energy of these data in the nominal moving frame equals the rest launch energy exactly in the continuum. A small nonzero frame momentum remains because C and E₀ differ by gradients and quartic corrections. The invariant mass difference is quadratic in that small mismatch. The formula is an identity about the initial data. It does not prove these fields lie on a boosted history of the same solution.

At .3, the continuum invariant mass relative to E₀ changes by −.004 ppm for axial, +.861 ppm for isotropic and −26.68 ppm for amplitude adjustment. At .2 the changes are −.0018, +.161 and −11.85 ppm. These values use analytic integration. The cylindrical energy quadrature has a larger absolute discretization error. See [calculation](initial.py) and outputs (`initial.log`).
