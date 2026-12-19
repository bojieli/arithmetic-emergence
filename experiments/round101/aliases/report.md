# A phase-independent bound for three simultaneous collisions

In the [three-column setup](../phase/protocol.md), two unknown launch phases cancel from a combination of three Fourier components. At the first interaction the phase error is below 0.283 radians for every multiple L of twelve from 36 upwards, in exact arithmetic. The decoder has a decision half-width of π/5. This bound allows arbitrary phase differences between the two senders. The three columns from the first sender must have their specified relative phases.

A missing reference column can still produce a nonzero signal in its intended Fourier component. Checking the ratio of the three amplitudes at the **first** detectable component prevents a false decision. The proof does not justify repeated attempts after that event.

## What reaches the detector?

Use a 50 by 25 transverse grid, length 5L axially, and five counter states. Denote 2π/5 by δ and put t = 2πw/(5L). Let s be the integer from one through five satisfying 2s ≡ b modulo five. Sender A writes three columns x = a, 20, 35 at y = 0 with charge one, meaning one cycle in the counter. Their respective axial indices are 4, 34, −26, written as 4+5d with d = 0, 6, −6. Sender B occupies y = 2s with charge two and axial index 3. The amplitude of every input is 1/4. Both senders use the same initial tick and zero previous slice. The twist coefficient q gives the increment qx for each positive y step.

At tick s the shared sites occur at the same x as each A column and y = s. Only the unique shortest y paths contribute, so each wave has amplitude E = 0.25(0.04)^s. The initial A columns are at least 15 steps apart and cannot meet by tick six. At a contact the phases are

    P = (4+5d)t + δ(z−qxs) + α
    Q = 3t + 2δ(z+qxs) + β.

The detector sums over transverse sites and averages the five counter values, then projects onto bins 1, 13 and −11 over L consecutive axial samples with the negative-exponent DFT and normalization 2/L. Any one isolated A column has only even harmonics. Translation by L/2 is a counter relabeling because its axial index is even. Isolated B has a corresponding symmetry at L/3 since charge two is invertible modulo five. Both symmetries persist under evolution. All three target bins are odd and none is divisible by three. The pure evolutions are therefore absent from all target bins. This argument needs even L divisible by three. The stronger multiple-of-twelve assumption enters the alias bound.

At tick s+1 linear propagation still adds the separate solutions. The first nonlinear change at each contact is F(u+v)−F(u)−F(v), where u=E cos P, v=E cos Q and F(r)=0.008r log|r| with F(0)=0. The two pure terms have zero target projections. Thus the whole field's projections at this frame can be obtained from just the three mixed terms. This is an exact reduction under the assumptions above.

## Leading signal and phase cancellation

For each d the strongest term at an odd target bin has argument 2P−Q. Its bin is j = 1+2d. The leading complex amplitude is

    H exp(i[2α−β−4qxsδ+jθ]),    H = 0.002 E,

where θ is the shift of the receiver along one neutral wavelength in radians. Write Zⱼ for the actual complex measurement. In the leading term of Z₁² conjugate(Z₁₃ Z₋₁₁), α and β cancel because the powers are 2, −1, −1. The axial phase cancels by 2−13+11=0. The remaining phase is −8qasδ ≡ qabδ modulo a turn, since 20 and 35 are zero modulo five. An independent slip γ in the positive reference column changes this phase by −2γ. The mathematical observable therefore measures a relative phase inside sender A.

## Uniform treatment of unwanted Fourier components

The [independent one-tick derivation](../../round88/audit/report.md) gives the cosine series for F(E cos P + E cos Q). It follows by factoring cos P+cos Q into a product and expanding log |2 cos|. After removing terms linear in the separate waves, every term has argument rP+vQ and signed amplitude 2H(−1)^(k+1)/(k(k+1)) for k≥1. The pairs (r,v) are

    (k+1,k), (k,k+1), (k+1,−k), (−k,k+1).

Averaging over the counter leaves r+2v divisible by five. The axial frequency in cycles per L is f=((4+5d)r+3v)/5. To contribute to a measured bin, f must equal that bin or its negative modulo L. Because L is a multiple of twelve, this requires f ≡ ±1 modulo twelve. Applying these two congruences independently for d = 0, 6, −6 gives the same allowed k in each case. The leading k=1 occurs once per column. The remaining k are

    k = k₀ + 60ℓ,   k₀ ∈ {8,16,26,33,43,51,58,61},   ℓ≥0.

Each occurs exactly once per column in this superset. A step of 60 in k preserves both congruences. For L≥36 the six signed bins are distinct, so a cosine reaches at most one component. Summing absolute errors over all three complex amplitudes, in units H, gives an upper bound

    3 Σ_{k₀} Σ_{ℓ≥0} 2/[(k₀+60ℓ)(k₀+60ℓ+1)] < 0.141.

The rational calculation in bound.py evaluates the first two terms in each progression, then bounds the rest by 2/x²+1/(30x) with x=k₀+120. This is the first remaining term bounded above by 2/x² plus the integral of the decreasing comparison function. The resulting sum is below 0.140929. The small numerical cutoff applied to the force at |r|<10⁻⁵⁰ changes its value by at most 0.008 × 10⁻⁵⁰ / exp(1), negligible even at the weakest signal.

A relative complex error of magnitude u<1 gives phase error at most arcsin(u). Since arcsin has increasing derivative on the positive interval, the total weighted phase error is at most twice arcsin of the sum of all three relative errors. The rational upper bound on arcsin used here is u+u³/[6(1−u²)]. This gives less than 0.283 radians for every allowed L. Refining the congruence to the particular lengths 60, 84, 132 and 216 reduces the bounds to 0.164, 0.081, 0.078 and 0.065 radians respectively.

## A detection rule with a bounded error guarantee

Suppose every measured real field amplitude differs from the true post-update value by at most 3.5 × 10⁻¹⁵. This assumption concerns measurement error only. It does not cover accumulated numerical error, perturbations in the launches or finite timing errors. Each neutral sample sums 1250 transverse averages. Since the signed bins are disjoint, Parseval bounds the Euclidean norm of the three complex Fourier errors by √2 times 1250 times the raw error. This is less than 10⁻¹¹ and below 0.121H even for the weakest H = 5.12 × 10⁻¹¹. The force cutoff fits inside the same bound.

Each observed component therefore differs from its ideal leading value by less than 0.262H. With all three columns present, the smallest magnitude is at least 0.738H and the largest at most 1.262H. With any nonempty proper subset, a missing component has magnitude at most 0.262H and a present component at least 0.738H. To account for measurement errors in the phase, the sum of amplitudes weighted by 2,1,1 is at most 2 × 0.141 + √6 × 0.121 in units of H. The derivative of arcsin on this interval is at most 1/√(1−0.262²), so the phase error stays below 0.600 radians.

These inequalities motivate the following **first-event rule**.

1. Wait for the first frame with any target magnitude above 10⁻¹¹.
2. At this frame require all three magnitudes above threshold and the smallest to exceed half the largest. If either test fails, abstain for the entire trial.
3. Otherwise round the phase to the nearest fifth-turn.

Pure signals remain below threshold through frame six. Every nonempty subset of A columns with B present crosses the first threshold at s+1. No input pair needs a known s to read the result. Searching later frames for a better ratio would remove the first-contact guarantee. This refinement addresses the possibility of false events after first contact and is distinct from requiring a ratio at each trial frame.

## Independent numerical checks

The direct C++ sum at the three contacts used the nonlinearity itself, with the separate pure terms subtracted. It did not evaluate the cosine expansion. Across 18 periods from 36 through 420, five twist values, all 25 inputs and four choices of phases and fractional axial shifts, all 9,000 cases gave the predicted product. The largest phase error was 0.166164 radians or less. At periods 12 and 24 some bins coincide, and the proof does not apply.

Across the 2,700 tested proper subsets of columns, the absolute threshold alone generated 1,508 detections at first contact. Adding the magnitude ratio rejected all 2,700. At L=60 a fifth-turn slip of the positive reference column gave the wrong product in all 100 tests, within 0.124 radians of the shifted prediction. Independent phases in the A columns yielded only 21 correct products in 100 cases. These counts measure a deterministic design. They are not independent samples of a physical noise process.

Run python3 run.py with a C++17 compiler. It reproduces results.json. Run shasum -a 256 -c protocol.sha256 replay.sha256 to verify checksums. The [plan](protocol.md) predates the independent contact sums. The noise and first-event rules were developed during the audit. The direct sums test the contact formula and assume the geometry. Full evolution is tested in the neighboring [three-column study](../phase/protocol.md).
