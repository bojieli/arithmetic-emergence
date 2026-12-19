# A finite reciprocal interaction under refinement

**The revised coupling survives the finite-action scaling of R117.** The induced neutral displacement and the reciprocal change in a charged wave both approach finite values in an unforced internal-cell test. Their values agree with a slow evolution derived from the action. The result applies to prepared low modes on a finite macroscopic time interval. A long-range force between bodies, universal sourcing and a relativistic metric remain separate questions.

## Microscopic variation

Use the [R117 setup](../../round117/scaling/report.md) with K = K₀ε², stride-five weight 1+K₀−K, C = 12(1+K₀), K₀ = .20890894205034952, dt = h = .2 and macroscopic time and distance multiplied by ε. Let L be the positive graph Laplacian, P the counter average, Q = I−P, T = I−L/C and J = Q + TP. Take S = TPu and v = Ju. For the symmetric edge weights c define

    M_i(v) = ½ Σ_j c_ij (v_i−v_j)²
    β_i = S_i/√(ε²+S_i²)
    B_i(β,v) = Σ_j c_ij (β_i+β_j)(v_i−v_j).

Adding −γ Σ β_i M_i(v) to the potential gives the exact acceleration

    γ { TP [ ε² (ε²+S²)^(-3/2) M(v) ] + J B(β,v) }.

Here γ = .001. The second term includes neutral feedback. Keeping only Q there would omit part of the variation. Since Σ B = 0 and T preserves sums, the total added acceleration is nonnegative. It vanishes whenever v has no edge differences. This excludes, among others, the background checkerboard σU since Tσ = 0 and Qσ = 0. The exact background orbit and its infinitesimal wave spectrum are unchanged. Directional differentiation of the revised energy at three ε values agrees with the force to relative error below 4.1 × 10⁻¹¹ in the smallest tested step.

Since J is a self-adjoint contraction commuting with L and |β| ≤ 1, the change in the potential is bounded by |γ| times the bare difference form ⟨u,Lu⟩. This protects that energy contribution. It does not imply a uniform bound on the Hessian, since derivatives of β depend on ε.

## Slow fields and the high-frequency correction

Use the unit-mean temporal soft mode e, inertia Z and spatial coefficient E₂ from R117. Write H = −(1+K₀)Δ + K₀ L_cell in the smooth limit. The checker has four successive samples U = (A,B,−B,−A) followed by the negatives. Let angle brackets denote the average over a fast cycle. With the velocity-dependent temporal corrector understood, write

    u = σU + ε e φ + ε² σ h + …
    S/ε → e Pφ
    v = ε e φ + ε² σ Qh + … .

The staggered neutral correction drops out of v because T suppresses the top spatial mode. For β = b(e Pφ), b(x) = x/√(1+x²), the interaction density divided by ε⁴ now has the finite leading term

    −γ ⟨ β [ e² M_H(φ) + C (Qh)² ] ⟩.

M_H is the squared long-wave gradient weighted by 1+K₀ plus the internal half-sum of squared differences weighted by K₀. The expression is averaged over parity and summed over retained spatial and internal coordinates. A low spatial difference of ε e φ is order ε². The sign-flipping correction also has differences of order ε² even at zero visible momentum. Both squares therefore survive. The old S/√(1+S²) supplied another factor of ε. Here the microscopic potential itself changes with refinement. This is a chosen scaling prescription.

### The staggered cell is invertible

Put A₀ = δ²_t + C − f′(U) in microscopic time and F = .1 e²/U. The fast correction solves

    (A₀ − 2γ C β Q) h = F φ².

For the relevant antiperiodic temporal sector the even reflection block of A₀ has diagonal a = C−f′(A)−25, c = C−f′(B)−75 and off-diagonal 25. The odd block has diagonal a−50, c+50 and the same off-diagonal magnitude. Their nearest eigenvalues to zero are −.2 and −.07570700736. Since β is counter-independent, the perturbation norm is at most 2|γ| C = .02901381461. The high temporal problem retains an absolute gap at least .04669319275 even at saturation. This is a fixed-dt result. Taking the time-continuous limit of the carrier separately can remove the gap.

The neutral part of h is d P(φ²) with d = A₀⁻¹ F as in R117. The charged part is d_β Q(φ²), where d_β solves the even two-by-two block with diagonal shifts −2γ C β_A and −2γ C β_B. For large negative to large positive normalized mean the first component of d_β varies from −.0117540 to −.00877279, compared with −.0100472 at zero. The algebraic residual stays below 3.4 × 10⁻¹⁷. The gap explains why the checker can be eliminated from this local cell calculation, without proving nonlinear stability for all data.

## Slow prediction

The slow action has kinetic coefficient Z = .99999382053 and potential, with pointwise products and the spatial sums understood,

    ½ E₂ φ Hφ + ⟨e⁴/(120 U²)⟩ φ⁴
    + ⟨ ½ h A₀h − F φ² h − γ β [e² M_H(φ) + C (Qh)²] ⟩.

The fast equation is stationarity with respect to h. When differentiating this action after elimination, hold h fixed in the explicit derivative. The non-interaction terms in Z φ″ are −E₂ Hφ − ⟨e⁴/(30U²)⟩φ³ + 2⟨F φ h⟩. The explicit γ terms are

    γ ⟨ e² B_H(β,φ) + e b′(e Pφ) P [e² M_H(φ)+C (Qh)²] ⟩.

B_H denotes the variation of the weighted edge density with respect to φ at fixed β. This prescription includes the response of the high branch through h and avoids counting it twice. At zero γ it reduces to the R117 cubic coefficient .0000396334522. The finite kinetic and potential normalizations use an order-ε microscopic perturbation in three spatial dimensions. The energy of the carrier itself has not been renormalized into a finite vacuum.

## Unforced tests

The exact reduced lattice retains x modulo five, z modulo five and both parities. The first two slices are equal about the peak midpoint and include the corresponding stationary checker correction. The independent 25-component slow solver starts at rest and uses the limiting internal graph. Both systems evolve to macroscopic time 6.4. Experiments cover ε = 1 through 1/2048 in powers of two, with γ = 0 and ±.001. The reported displacement is the spatial mean of the midpoint field divided by ε e₀ after carrier subtraction. The projection is the inner product with the starting profile divided by its squared norm. The odd diagnostic is half the difference between the two signs. The even diagnostic averages both signs and subtracts the zero-coupling run.

* For the unit lower harmonic-1 launch the neutral odd response at 1/2048 is .000333616925. The slow prediction is .000333616723. The even projection change is −1.07464 × 10⁻⁷ versus −1.07442 × 10⁻⁷. At amplitude ten the corresponding odd values are .03504115 and .03503922, with even changes −1.27957 × 10⁻⁵ and −1.27964 × 10⁻⁵.
* The sum of the first two harmonics, each at amplitude ten, gives odd response .103771 versus .103733. Reversing the entire launch preserves this response. The positive-coupling total displacement differs sharply, .023435 versus .184107. The intrinsic sign-sensitive transfer found in R117 survives. Equal energy in the sign-symmetric reference dynamics does not impose equal total displacement.
* Adding an initial mean of one to a fivefold first harmonic tests the changed checker correction and saturation. The odd displacement is .00322505 versus .00322478. The even projection shift is −7.860 × 10⁻⁶ versus −7.831 × 10⁻⁶. A pure uniform initial amplitude 20 has exactly zero coupling contrast.

The data show an exchange within a reduced cell. The even response can include local feedback in addition to propagation. There is no separation between source and probe in this reduction. Intermediate refinements show larger errors due to the nearby high mode. The measured agreement is evidence for the expansion over this time interval, without a general convergence theorem.

## Clock response and limits

For a uniform normalized weak incident displacement Φ, a low-mode Floquet calculation gives −∂log ω/∂Φ tending to γ⟨e³⟩/⟨e²⟩ = .00100000618 at Φ = 0. For neutral perturbations the direct change of stiffness carries an additional (1−λ/C)², tending to one for λ = O(ε²). Charged harmonics 1 and 2 and a neutral mode at the same eigenvalue agree to within 5 × 10⁻¹⁰ at ε = 1/256. The neutral comparison uses an interpolated spatial eigenvalue. This is the dynamic branch derivative at the origin. The logarithmic derivative of the on-site force mixes opposite spatial branches off-diagonally and hence does not enter the first-order eigenvalue shift here.

This common slope concerns low modes and weak, spatially constant perturbations. The coupling still selects spatial gradients, and b saturates in normalized fields. There is no derivation of energy universality, the motion of localized objects, curved spacetime or gravitational field equations. The small top gap, nonlinear response of the carrier and sign-sensitive transfer constrain any extension.

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 verify.py` in this directory. The standard library scripts compile micro.cpp and slow.cpp with C++17 in a temporary directory. raw.txt records case, ε, γ, tick count, neutral mean, projection and time-averaged b′ M divided by ε⁴. The last column is a microscopic diagnostic and scales as ε⁻¹. results.json contains slow references at 2048 and 4096 time steps plus the sign contrasts. checks.json holds gradient, high-cell and clock controls. Refinements beyond 1/256 and the biased harmonic were added to check the larger intermediate errors and altered slaving.
