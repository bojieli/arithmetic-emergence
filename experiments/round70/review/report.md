# Independent review of localization, phase stability and the logarithmic force

**Verdict.** The core proofs in [extension](../../round69/extension/report.md), [collective](../../round69/collective/report.md) and [tradeoff](../tradeoff/report.md) hold under their stated hypotheses. Combining them requires care. Exact separation concerns an ideal force, instability of arbitrarily long waves concerns continuous time, and necessity of the logarithm uses a restricted infinite graph. None proves that every homogeneous trajectory of the implemented recurrence must amplify arbitrarily long waves. Below is an explicit infinite counterexample when edge weights can approach zero, plus a direct analytic stability test for the finite example.

## Extension

* The entropy minimization works. On a finite cycle the multiplier of the normalized minimizer after absorbing the derivative's extra constant is the objective value. Entropy bounds the maximum component from below. Rescaling by exp(cₙ/(2α)) gives the correct sign and a peak at least one. A point mass bounds cₙ by 2.5, which gives uniform squared norm ≤exp(25). Centering before the diagonal limit prevents complete loss of mass. A pointwise limit and the uniform norm bound suffice here because each equation uses finitely many neighbors. Multiplication by g and Cauchy–Schwarz justify absolute summability of the logarithmic energy term.
* The rational certificate checks the **even subspace** of the 150-cycle. Reflection extends its root to the complete cycle. The residual and row-sum errors allow 10⁻¹⁵ per rounded exponential and twice that for a difference of two Jacobian entries per edge. The bound 300r on the change of the Jacobian in the stated ball is conservative. Invertibility of the proposed preconditioner follows from the defect bound. This gives local uniqueness in the even ball only.
* Summing the extra gradient energy cancels the extra logarithmic potential for a complete extra slice. Restricting that energy sum to a finite window would introduce boundary terms. A fixed finite average, one site or a matched positive weight retains the zero-crossing times. A volume-normalized average over an infinite slice tends to zero. The moving replay transforms measured quantities algebraically. Only the w-uniform test evolves the extended field independently.
* The invariant family by itself gives no transverse stability. At fixed nonzero base amplitude the ideal derivative F′(gᵢu) is unbounded as gᵢ→0. Single-site tangent vectors then have unbounded one-step gain in the ordinary ℓ² norm. Even the ideal pointwise force need not map arbitrary ℓ² input back into ℓ², as seen from amplitudes 1/(√n log n) for n≥2. The special separated solutions are well defined. A fixed floor removes the derivative divergence near zero and removes exact nonconstant separation for arbitrary inputs. Constant replication on finite axes remains exact.

## Collective response

The energy derivative construction gives off-diagonal shear −s²T_E for the monodromy based at an upward zero. The lower-left entry of the integrated variation before multiplying by that monodromy is −J/s². Their product gives the positive trace slope J T_E. The logarithmic variational potential is integrable at a transverse zero. The half-period parity decomposition assigns the derivative and the field to opposite mixed quarter-period problems. Their nodelessness and strict Dirichlet interlacing exclude any intervening antiperiodic root. This establishes the continuous-time band (0,2α). It does not require a continuum spatial Laplacian, but a spatial eigenvalue has to lie in the band to give actual growth.

For the centered discrete rule the time derivative is no longer an automatic tangent eigenvector. The reflected quarter-wave proof correctly uses two ghost boundary conditions. Its strict rearrangement presumes at least two unequal positive quarter samples. A single sample per quarter would give identical mixed problems. The tested orbits have seven or more. The numerical edge search by strict sign changes alone could miss a root exactly on a scan point.

An independent tridiagonal count in `run.py` avoids that search. At step h=.2 and half-period 16, shoot from equal maxima to opposite adjacent zero-crossing values. On the eight positive samples the scaled shifted operator has diagonal

\[
 2+h^2(.2\log U_i-.8-\lambda)
\]

and off-diagonal −1. Add +1 for a Dirichlet ghost and −1 for a Neumann ghost to the corresponding endpoint diagonal. Count negative elimination pivots and bisect the first eigenvalue of each matrix. The resulting lower and upper edges are **0.01833934955 and 0.20000000000** at peak 1.46345295848. These are numerical checks. They agree with the monodromy calculation and directly exhibit the difference from a zero lower edge.

The ideal continuous-time result also cannot cover the implemented floor at every amplitude. A homogeneous trajectory confined strictly below 10⁻⁵⁰ sees the linear squared frequency 1−.1 log(10⁻¹⁰⁰) ≈24.02585. Choose a discrete sinusoid with this dispersion and amplitude below the cutoff. Its small-λ perturbations are linearly stable since 0<h²(24.02585+λ)<4. This very small example carries no nonlinear mixing. For ordinary amplitudes a tick at a zero and a crossing between ticks still need separate treatment. A constant drive has no phase pole in the stated half-periodic linear problem. General sources and nonlinear relaxation are outside this conclusion.

## Tradeoff

Equation (1) is necessary for arbitrary initial inputs because one may compare the next step on any chosen value. Its sufficiency uses linearity of the original spatial operator and preparation of both slices and all later writes. The increment map on the logarithmic subgroup is continuous and additive. Positivity and the finite norm exclude nonpositive slopes via the weighted-degree bound and maximum principle.

For a hypothetical discrete subgroup, applying the edge estimate at the larger label bounds every jump through level N by O(log N). In particular a path cannot leap from a label ≤N to a label >2N for large N. Its successive records through N require order N/log N distinct labels. A bounded number of integer jumps of size O(log N), each equipped with a weight from a finite alphabet, has only polynomially many possibilities in log N. Each list fixes the central label. This counting contradiction is valid on a nonperiodic graph too. The positive and negative intercepts agree if the force is odd. The exact band argument uses that reflection symmetry. An infinite graph alone need not have a Laplacian spectrum accumulating at zero.

For the implemented clipped force, a simpler obstruction suffices. Taking s→0 in the increment equation forces Bg=0 whenever F(s)/s has a finite common limit there. A positive square-summable harmonic profile on a connected infinite graph would attain a maximum and be constant. No alphabet counting is needed for this case.

## An analytic test of the finite counterexample

Use the modulated potential from tradeoff with α=.1,

\[
 V(u)=\tfrac12 u^2[1+α-2α\log|u|+ε\sin(ω\log|u|)].
\]

Set \(R(A,x)=2[V(A)-V(Ax)]/[A^2(1-x^2)]\). At A=1,

\[
 \partial_{\log A} R=-2α+εω\frac{1-x^2\cos(ω\log x)}{1-x^2}
 \ \ge -2α+εω .
\]

If εω>2α and ε(1+ω/2)<1, the derivative is positive and V′(u)/u>0 on 0<u≤1. The expressions extend by limits at x=0,1 and remain bounded there. Thus differentiating \(T=4\int_0^1[(1-x^2)R]^{-1/2}dx\) gives **T_E<0** at A=1. The full trace starts below two for all sufficiently small positive λ and stays above −2 by continuity. For the finite example ε=.01 and ω=6π/log 2 meet both inequalities. This proves existence of a stable small-λ branch without selecting an amplitude by numerical scan. The numerical log-amplitude period slope is −1.794306.

## Counterexample on an infinite weighted half-line

Keep the modified potential but choose ε=.02. Index a half-line by n≥0. Let d be the unique positive solution of

\[
 \sum_{n\ge 0}(n^2-1)e^{-d n^2}=0 .
\]

The n=0 term is −1, n=1 vanishes, and the remaining sum decreases strictly and continuously from infinity to zero. Also 1/4<d<1/2. At 1/4 the n=2 term alone exceeds one. At 1/2 the n=2 term is 3 exp(−2) and successive positive terms have ratio at most (8/3)exp(−5/2), giving the other inequality. Put

\[
 h_n=d(1-n^2),\quad g_n=e^{h_n},\quad
 J_n=-2α\sum_{k>n}h_k g_k,\quad
 w_{n,n+1}=J_n/(g_n-g_{n+1}),\qquad ω=2π/d.
\]

Every edge weight is strictly positive, the profile lies in ℓ², and J₋₁=0 by the choice of d. At vertex n the weighted difference Bg equals Jₙ₋₁−Jₙ=−2αhₙgₙ. Each hₙ is an integer multiple of d, so the modulated part of F(s)/s is unchanged by multiplying s by gₙ. The remaining increment 2αhₙ cancels Bg/g exactly for all real inputs. Thus the product embedding is exact for the ideal modified force. The tail flux is dominated asymptotically by its first term since successive ratios tend to zero. Consequently the weights are O((n+1)² exp(−d(2n+1))) and tend to zero. This is a connected infinite graph with bounded degree and bounded positive weights, outside the finite-alphabet assumption.

The bounds on d guarantee the two preceding stability inequalities at A=1. The same medium therefore admits exact localized replication and a stable small-λ continuum branch. This changes the couplings and the force. It does not establish stability of every mode of the localized solution or evade the theorem on the original uniform lattice. It shows that merely assuming an upper bound and positivity on the weights is insufficient.

## Replay

Run `python3 run.py` using only the standard library. The code independently evaluates the discrete mixed spectra, period derivatives and weighted graph residuals. It uses finite tails and floating point for numerical illustration only. The graph identity and period-sign arguments above are analytic. For d≈0.3719942644 the first 30 edges give a maximum tested force-ratio residual below 2.5×10⁻¹³ and a period slope of −1.739121 with respect to log amplitude. The original studies' full simulations were reviewed through source code and reported records, without rerunning their entire dynamics.
