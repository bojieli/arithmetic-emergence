# Calculations behind the [exchange experiment](report.md)

## How the 125 coefficients were checked

Let Dₛ denote the unscaled spatial forward difference, θ=kh, and write q(s)=B+b exp(irs)+conj(b) exp(−irs) in scaled time s=t/h. Here B denotes the static mean table. Let F hold orthonormal columns for one rest eigenspace μ. At θ=0 the spatially constant modes are exact. At first order the perturbation produces only spatially mean-zero right-hand sides Rₗ=Dₛ* qₗ F, where qₗ denotes the Fourier coefficient of the table. Solve

    Σₘ Dₛ* qₗ₋ₘ Dₛ Zₘ + [h² M − (h√μ+lr)²] Zₗ = Rₗ.

At second order project onto F. The eigenvalues of

    F* mean_space(B) F − Σₗ Rₗ* Zₗ / N

are the desired squared speeds, with the mean table acting diagonally. The first term comes from the second derivative of the twisted spatial energy on constant vectors. The corrector term is the Schur complement of the mean-zero response. There is no first-order branch shift. In these cells the zero sideband solve is positive on mean-zero data since .35·4 sin²(π/16)>h²‖M‖. The other sidebands are well beyond the spatial spectrum. For fixed cell and increasing r their resolvent is O(r⁻²). Thus the only finite leading contribution is the static mean problem.

The [corrector solver](dispersion.py) retains temporal modes −3…3 and solves the coupled linear system iteratively. Residuals in that truncation were below 10⁻¹⁰. On the eight-bond constant-mean test at r=8, extending to −5…5 or shifting the entire modulation phase changed speeds by less than 6 × 10⁻¹⁶. An independent [direct integration](direct.py) propagates all 1,000 phase-space basis vectors over a period on the four-bond cell, then diagonalizes the monodromy at θ=.01 and .005. Extrapolating the two small wave numbers with 32 fourth-order composition steps gives a maximum speed discrepancy (`direct.log`) of 8.7 × 10⁻⁸ over all 125 branches. These are numerical checks without interval certification.

## Linear energy cone

Under the uniform mean and fast exchange hypotheses in the main report, in scaled time s=t/h store ψ=(u_s,cΔu,hDu) for field displacement u. The mean generator A is skew-adjoint in this energy norm. The contrast N(s) has a single nonzero block from spatial edge to velocity, −Δ* diag(q−c²)/c. Thus N(s)N(s′)=0. Every frequency in q−c² is at least r, and the finite number of internal modes is fixed. Its entrywise time primitive P from zero, including the bounded differences, has operator norm ≤C/r uniformly in s. Also P²=NP=0. The exact substitution ψ=(I+P)z gives

    z_s = (I−P) A (I+P) z = [A+O(1/r)]z.

The cancellation holds for arbitrary amplitudes in the specified range. It also holds under conjugation by exp(κ ξ·j), with midpoints assigned to spatial edges, any unit direction ξ, and fixed small κ. Indeed all entries have one-step range before the change of variables. For the mean generator the Hermitian part under tilt has norm at most 2c√Σᵢ sinh²(κξᵢ/2)=cκ+O(κ³). The internal graph contributes no spatial tilt. Choose κ small for a prescribed ε>0, then r large. Initial half-space data therefore satisfy

    ‖ψ(t)‖ outside ξ·x≥R ≤ Cε exp(−κ[R−(c+ε)t]/h) ‖ψ(0)‖.

Here the left side denotes the norm restricted to that exterior half-space. The mean energy and instantaneous probe energy are uniformly equivalent by the coefficient bounds. The constant in front comes from the two bounded tilt-conjugated changes of variables. This estimate permits tiny early tails at fixed spacing. It yields a uniform limiting speed for appreciable energy.

For sharpness, the untilted transformation gives an operator error O((1+s)/r) relative to the mean propagation for s=o(r). Choose s=√r. A smooth right-moving neutral bump of width δs lattice sites, initially supported just left of zero, moves a distance cs under the mean generator with vanishing relative error. To see this, sample a continuum solution in coordinates j/s and time σ/s. The centered difference has acceleration defect O(s⁻⁴) per site over O(s) sites, integrated for O(s) time, compared with initial energy norm of order s⁻¹ᐟ². The relative error is O(s⁻²). For any proposed smaller uniform speed choose δ below the speed difference. A positive energy fraction then lies beyond the proposed cone by order s sites, contradicting exponential decay. This proves sharpness for an estimate uniform over launch scales and times. A fixed macroscopic observation time via the same elementary averaging estimate requires the stronger h r→∞. The proof makes no sharp-front claim for arbitrary spatial means.

