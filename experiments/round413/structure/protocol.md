# Round 413 / structure: what the canonical model is, in established language

Written before any script was run (2026-12-14). Theory round; CPU only (cloudml2, remote dir in `host`).

## Question

State what the canonical model (R372 Hamiltonian; R404 smooth limit) is in standard physics terms, check each
identification by calculation in the model's own equations, and derive which minimal extension could give light
bending (the coefficient d of R379, GR value d = 2).

## Hypotheses and decision criteria

H1 (arithmetic = flux).
 - C1: the 625-dimensional cell operator M0 built from the microscopic shifts (round404/geometry/check.py `idx`) has
   the same spectrum as an independently coded Harper operator (5x5 magnetic torus, flux r/5 for counter harmonic r,
   plus an untwisted w direction). Pass: sorted spectra agree to 1e-12. Fail otherwise.
 - C2: the permutations commuting with all steps form the Heisenberg group mod 5 (order 125) times Z5(w); pass: explicit
   commutation with M0 to 0 error, group commutator = central counter shift, order 125 by enumeration.
 - C3: loop X^a Y^b X^-a Y^-b equals counter shift by ab for all a,b in 0..4 (permutation identity).
 - C4: on the microscopic lattice (h = 1, seven-term stencil) the charge-r block equals sum over axes of f(U_a) with U_y a
   magnetic translation; report the bandwidth of the lowest "mass" band (how flat the Landau level is at h = 1).
 - C5 (optimality). For odd n and f: Z_n -> Z_n, f(0)=0 (north step adds f(x)), define
   g(f) = min over k=1..(n-1)/2 and y phases j of (r/k) sqrt(lambda_min(M_{k,j}(f))), r=(n-1)/2, as in round406/lift/certify.py.
   Claim under test: for PRIME n the linear rules f(x)=+-x are the unique maximizers of g (up to the origin shift).
   Method: the exact integer branch and bound of certify.py/thirteen.py with threshold g_lin(n) - 1e-9;
   survivors are then evaluated. n = 3..31 odd as far as CPU time allows (primes are the claim, composites the contrast).
   Refuted if for any prime n a non-linear f passes an exact test at a threshold where the linear rule exactly fails.
   Reported as "certified up to n = N" only for completed exhaustive runs; unfinished n are stated as unfinished.

H2 (gravity = dilaton).
 - C6: pointwise on-shell identity d/dt[x.j - <X X_t>] = e - div(...) with the model's own V (Euler degree 4), i.e.
   D of R405 is t E minus the Noether dilatation charge. Numerical check with random jets, error at roundoff.
 - C7: coupling: G = 1/(4 pi rho0^2) derived from the R404 equations; compare with the article's measured coefficient.
 - C8: finite lattice spacing: is the scalar gapped? Decision: compute the Hessian of the full h=1 lattice Hamiltonian at
   the uniform state X = c (small periodic lattice) and the dispersion G_h(k) + c^2 M_h(k) of the uniform-cell mode.
   If the k -> 0 limit is zero for every h and c the "lattice gives the dilaton a mass" hypothesis is refuted (classically).

H3 (no-go). Analytic proof; numerical illustration only (eikonal deflection quadrature for the scalar-tensor family).

H4 (extensions). Analytic evaluation of d = 1 + gamma for (i) gauged counter symmetry, (ii) Kaluza-Klein, (iii) gauged
translations, (iv) dipole/fracton; numerical checks: R379 family equals scalar-tensor exchange with d = 2/(1+alpha^2);
5D linearized gamma = 1/2; conformal identity R[rho^2 eta] = -6 rho^-3 box rho (sympy).

Controls: every "equals" is checked against an independently coded object, not against itself. Literature claims are
verified by a separate web search pass; unverified ones are marked.

No GPU work. Nothing is fit.
