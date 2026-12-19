# When can a local detector distinguish an input from forecast error?

## Observation model

At one spatial cell, collect the five counter labels in a vector. Let P return the mean in every entry and V=I−P. Use the norm ||v|| = √(Σvᵢ²/5). The undriven forecast is f, the measured field is u and the forecast presented to the controller is f+e. The detector observes

    y = V(u−f−e) = Vd−Ve.

Here d is the imposed change to the field. The rule accepts if ||y|| > τ, where τ=√(10⁻⁹)=3.16228 × 10⁻⁵. A common forecast error shared by all labels vanishes under V.

For a first input with amplitude α and radius R, d has entries α exp(−0.05r²) cos(2π(z−by)/5) within the support. It has zero mean. The square of the cosine averages to one half. At the boundary R=10 with α=0.01 the amplitude is A=0.01 exp(−5). Its root mean square M=A/√2 is 4.76445 × 10⁻⁵. This is a lower bound across all sampled lattice positions. Actual distances on a discrete cell may stop slightly short of the boundary. A second input or silence gives Vd=0.

## Tight threshold for projected RMS error

The weakest boundary input can be reduced by at most ||Ve|| by the reverse triangle inequality. A perturbation aligned with Vd attains that reduction. A silent cell can produce a false response as large as ||Ve||. At the prescribed τ, all decisions are therefore guaranteed correct if

    ||Ve|| < min(τ,M−τ) = 1.60217 × 10⁻⁵.

At equality the boundary input can be missed because firing uses strict inequality. The largest possible worst-case tolerance for distinguishing the two hypotheses from this single local observation is obtained at τ=M/2. For uncertainty ε ≥ M/2, the observation d/2 can arise from either a write d or silence, by choosing opposite errors of magnitude M/2. No deterministic classifier of y alone can be correct in both cases. For ε < M/2 the two observation sets are disjoint. The optimal supremum is 2.38222 × 10⁻⁵ in this norm. Multiple spatial observations, probabilistic assumptions, coding or side information would change the problem.

## Tight per-coordinate margin

Suppose instead that every coordinate error obeys |eᵢ| ≤ η. This gives a worst-case model for a rounding step q with η=q/2. On silence the maximal ||Ve|| occurs at a corner of the error cube by convexity. Choosing two signs positive and three negative or vice versa gives the largest variance, 24η²/25. The threshold for any possible false event is therefore η > 5τ/√24 = 3.22749 × 10⁻⁵.

For the boundary pattern v with vᵢ=A cos(2πi/5), any counter shift permutes the coordinates. The smallest possible ||V(v−e)|| is obtained by moving each vᵢ within [vᵢ−η,vᵢ+η] toward a common center. To see this, minimize the mean square distance to a scalar c jointly over c and the five intervals. For fixed c, projection onto each interval is optimal. The minimizing c must be the mean of the projected coordinates. Near the first miss, the three positive values move down by η and the two negative values move up by η. The new mean is −η/5. This pattern remains valid until η reaches A cos(2π/5)/0.8, above the first miss. The minimum squared residual in this range is

    M² − 2 L η + (24/25)η²,    L = A(1+√5)/5.

The smaller root when this equals τ² is η=1.82119 × 10⁻⁵. At or above that error a full-strength edge pulse can be missed. The independent interval minimizer in bounds.py reproduces the threshold, and the code enumerates the 32 corners for false positives. These are adversarial guarantees. Rounding from a particular trajectory may never realize the extremal vectors.

For any classifier of Vd with arbitrary bounded component error η, the two projected uncertainty sets first overlap at η=(max v−min v)/4. Indeed, overlap means v differs by a common scalar from the difference of two error vectors, whose coordinate range is at most 4η. Conversely subtract the midpoint of max v and min v from v and split the resulting vector into opposite halves. This constructs the overlap at equality. Here that bound is 3.04727 × 10⁻⁵, slightly below the component error allowed by rounding at step 2⁻¹⁴.

## Does the controller need to know the source?

It never receives the amplitude, label shift or support radius numerically. Nevertheless its threshold presumes a lower bound on signal strength. At radius ten, recognizing every point in the continuum profile with no error requires α > √2 τ exp(5) ≈ 0.00663724. With α=0.005, even ideal arithmetic accepts only r < 9.71261. Inferring a numerical amplitude or the full spatial support is a different task from recognizing an above-threshold change. No positive threshold guarantees detection of arbitrarily weak inputs under nonzero bounded error.

Trigger guarantees do not guarantee an accurate future trajectory. On firing, the controller writes P(f+e)+(u−f−e) = Pf+d−Ve. Even when the decision is correct, the nonuniform forecast error enters the field. It must be tested through the subsequent nonlinear dynamics.
