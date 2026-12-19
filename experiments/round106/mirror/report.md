# Opposite rows give two phase measurements in one field

The [earlier experiment](../../round101/phase/protocol.md) needed three coherent columns from sender A. A single column now suffices. Sender B writes two rows on opposite sides of A. Its phase can vary arbitrarily across x provided that the two rows have matching phases at each corresponding x. Sender A and sender B need no shared phase. The detector compares two halves of one field.

All 175 active cases decoded the product modulo five on the predicted first frame. All 77 missing-input cases stayed silent. The comparison uses a known orientation and common sampling positions. It does not establish unassisted arithmetic in a field with arbitrary initial conditions.

## Rule and preparation

Use the original six-neighbor rule with no external forcing and no background carrier. The periods along x, y, w and z are 50, 40, 5L and 5. The positive y step changes the counter z by qx modulo five. With previous amplitude zero initially, the next sample is

    u_next = 1.72u − u_prev + 0.04 Σ_neighbors u + 0.008u log |u|.

The default q is one. In the code, magnitudes in the logarithm are clipped below 10⁻⁵⁰. Define δ=2π/5 and t=2πw/(5L). Sender A, given a, writes one column at x=a,y=0. Sender B, given b, chooses 1≤s≤5 with 2s≡b modulo five. Its rows cover all x at y=±2s.

    A = 0.25 cos(4t + δz + α)
    B± = 0.25 cos(3t + 2δz + β±(x)).

For each input pair, α and all 50 values of β(x) are independently sampled over the circle, with β₊(x)=β₋(x). The detector sums over x and over y from 1 through 19 in one half and 21 through 39 in the other, averaging the five counters at each site. It reads L consecutive w samples at a common, randomly selected origin. For each half it computes twice the first complex Fourier coefficient with a negative analysis exponent.

The receiver waits until either magnitude exceeds 10⁻¹¹. At that first event it requires both magnitudes above the threshold or rejects the record permanently. If both pass, it rounds the phase of Z₊ conjugate(Z₋) to the nearest fifth-turn. It abstains after tick six if there is no event. The receiver has no operand label, phase calibration or input position. It knows the period, orientation, launch tick and how to identify the two halves. The sum spans the transverse region and incurs no communication delay in this calculation.

## Why the phases cancel

The A-only launch is invariant under an axial shift of L/2 combined with a counter relabeling. The two B rows together have the corresponding property under a shift of L/3. This remains true with arbitrary x dependence of the two B phases. Both statements use L divisible by six. The spatial moves and the update commute with those translations, so each pure neutral signal occupies only even harmonics or only harmonics divisible by three, respectively.

The earliest shared sites at tick s are x=a,y=±s. They have equal amplitude scale E = 0.25 (0.04)ˢ from their unique shortest paths. Their phases are

    P± = 4t + δ(z∓qas) + α
    Q± = 3t + 2δ(z±qas) + β±(a).

The linear propagation terms sum independently at tick s+1. Only the nonlinear change at the two shared sites can contribute to the measured harmonic. The [one-tick Fourier calculation](../../round88/audit/report.md) gives the leading term from 2P±−Q± with amplitude H=0.002E. At common axial phase origin θ the leading phases are

    φ± = θ + 2α − β±(a) ∓ 4qasδ.

The phase difference is −8qasδ + β₋(a) − β₊(a). Since 2s≡b and −4≡1 modulo five, this equals qabδ + β₋(a) − β₊(a) modulo a turn. Any phase difference between the two sampled columns of B acts directly on the answer. Other x positions can have unrelated phases without changing the first decision.

## Uniform bound on the phase error

The unwanted terms in each contact have argument rP+vQ with (r,v) drawn from (k+1,k), (k,k+1), (k+1,−k) and (−k,k+1) at integer order k≥1. Their absolute magnitudes relative to H are 2/[k(k+1)]. A term reaches the measured bin only if r+2v is divisible by five and (4r+3v)/5 equals ±1 modulo L. The desired k=1 term is the only leading contribution to that bin.

All L divisible by six inherit the possible aliases of L=6. The unwanted orders begin at 3, 8, 13, 16, 21, 26, 28 and 31, each extended by multiples of 30. Each order contributes once. For every progression one can sum twelve terms exactly and bound the rest starting at m by 2/m² + 2/(30m). This follows by comparison to the first term and the integral of the decreasing function 2/x². The combined relative error per bin is below 0.240503. For L divisible by twelve, using the narrower progressions with step 60 gives less than 0.046687 per bin.

A disk of relative radius r around a nonzero complex signal changes its angle by at most arcsin r. The two angles can therefore differ from the predicted phase difference by at most 2 arcsin r. Rational upper bounds in bound.py give errors below 0.486 radians for all L divisible by six and below 0.094 radians for multiples of twelve. Both bounds allow arbitrary launch phases and common axial origin. The ideal force differs from the clipped calculation at a contact by less than 10⁻⁴⁷ in the measured harmonic.

For a conservative noise check, put an error bounded by ε on each real observation after the update. Summing 50 × 19 positions and averaging over z gives profile error at most 950ε. The first harmonic and its conjugate are distinct, so Parseval bounds each measured complex error by √2 × 950ε. The weakest desired term has H=5.12 × 10⁻¹¹. For ε=2 × 10⁻¹⁵ and all multiples of six, the first event remains reliable and the phase error stays below 0.597 radians. For multiples of twelve, ε=7 × 10⁻¹⁵ still gives error below 0.466 radians. This is a sufficient deterministic threshold on measurement errors, separate from errors in the launch, numerical evolution, timing or phase matching.

## Tests and failure modes

The [primary test](protocol.md) covered L=6,12,30,60,84,132,216. The largest measured phase error was 0.324 radians or less, attained at L=6. All active first detections were at tick s+1. The exact contact calculation with the full logarithm agreed with the nonlinear trajectories to better than 7.1 × 10⁻⁷ in complex error divided by the leading amplitude. The largest premature or pure-input magnitude was below 8.6 × 10⁻¹⁷.

At L=12 and 84, reversing q reversed every product. With q zero every active input returned zero. Removing either B row gave no accepted result in all 100 active omission controls. Advancing only the positive row by a fifth-turn reduced every decoded product by one. Choosing independent phases for the two rows gave the unshifted product in just 13 of 50 cases. The formula including the phase difference still predicted those angles within 0.056 radians.

At profile rounding step 10⁻¹¹ all 175 active cases still passed. At 10⁻¹⁰ only 114 passed and at 10⁻⁹ only 41 passed. These steps refer to the aggregated profiles. Shifting the two receiver apertures relative to one another adds a further phase. Sweeping every integer relative shift in each period at the prescribed frame left just 2,716 of 13,500 answers correct. The count includes the aligned apertures and reuses each trajectory.

## Why unmatched opposite rows can be indistinguishable forever

The change x→x+d, z→z+qdy commutes with every move. It maps A to x=a+d without changing its initial phase. The corresponding B phases are

    β′±(x+d) = β±(x) ∓ 4qdsδ.

Both summed records are then identical at all times, but the nominal product changes by qdb. For matched starting rows the transformed rows remain matched only if qdb vanishes modulo five. Thus allowing arbitrary independent phase profiles makes universal product inference impossible for this observation scheme. The [supplemental check](shear.md) verified 160,000 commutation identities and 20 full-field pairs with distinct products. Over ticks zero through six their largest profile discrepancy was below 1.27 × 10⁻¹⁴.

## Reproduction

Run python3 run.py and python3 shear.py to regenerate results.json and shear.json. The latter compiles the source with a C++17 compiler. Run shasum -a 256 -c protocol.sha256 shear.sha256 replay.sha256 to check the recorded inputs and results. For full recalculation run python3 acquire.py before scoring. The archived binary files store seven frames of two L-sample profiles as native doubles, in input order from acquire.py.

Most runs exploit the exact invariance under w→w+L,z→z+1. The five-counter solver also evolved six cases at L=12 and six at L=84 without reduction. It caught an [initial quotient indexing error](correction.md). The invalid trial remains in its own directory. The corrected calculation repeated all tests with the original phases and settings. The largest discrepancy between corresponding profiles from the two implementations was below 2.75 × 10⁻¹⁶. These are controlled simulation results and consume repeated measurements on the same trajectories.
