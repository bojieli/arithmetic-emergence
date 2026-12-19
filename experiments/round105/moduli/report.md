# The collision phase works for every odd modulus in the ideal logarithmic rule

The [three-column phase](../../round101/phase/report.md) extends to every odd modulus p ≥ 3, including composites with zero divisors. Its defining frequencies depend on p alone. This is a family of preparations. Each increase in p changes the number of counter values and the volume of the system. With a fixed numerical cutoff, the weakest signal eventually vanishes. Even before then, observing the first event accurately becomes difficult.

## Geometry and prediction

Use the same nearest-neighbor update with current and previous fields u,v and sum S over the six neighbors.

    next = 1.72 u − v + .04 S + F(u),       F(u) = .008 u log |u|,     F(0) = 0.

The simulated force replaces |u| by max(|u|,10⁻⁵⁰) inside the logarithm. Each positive Y step adds qx to the counter z modulo p. Each reverse step subtracts qx. X and W steps leave the counter unchanged. The periods in x,y,w are 10p,5p,pL respectively. Put

    m = 3p−1,   B = 5p−2,   L = 12B,   δ = 2π/p,   t = 2πw/(pL).

Thus 2m−B = p, m is even and B is odd. The simpler choice m = p−1 and B = p−2 would make B = 1 at p = 3, removing the pure-signal exclusion used below.

The previous slice is zero. For operands a,b in 0,...,p−1, let s be the unique integer from 1 through p with 2s = b modulo p. This uses the inverse of two.

* At y = 0, the first sender writes ¼ cos[(m+pd)t + δz + α] in three columns x = a,4p,7p, respectively using d = 0,2B,−2B.
* At y = 2s, the second sender writes ¼ cos[Bt + 2δz + β] across all x. Its phase is independent of the first sender.
* Average the counter and sum the transverse plane. At any axial starting point compute twice the normalized complex Fourier coefficients of L consecutive samples at j = 1,1+4B,1−4B, with the negative exponential convention. Denote them by Z₀,Z₊,Z₋.

The columns of the first sender are separated by at least 3p, so none interact through tick s+1. At tick s there is one unique shortest path from each side to the meeting point at y = s. The amplitudes there are Eₛ = ¼(.04)ˢ and the phases are

    P = (m+pd)t + δ(z−qxs) + α,      Q = Bt + 2δ(z+qxs) + β.

The leading contact harmonic 2P−Q has axial index (2(m+pd)−B)/p = 1+2d and amplitude Hₛ = .002 Eₛ. Its phase measured at an offset with neutral angle θ is 2α−β−4qxsδ+(1+2d)θ. Taking the combination below cancels both launch phases and the offset.

    arg[Z₀² conjugate(Z₊ Z₋)] ≈ −8qasδ ≡ −4qabδ modulo 2π.

Round to the nearest p-th turn, then multiply the residue by the inverse of −4 modulo p. The prediction is qab. This inversion works for every odd p. It requires no division by either operand. At p = 5 the multiplier −4 is already 1. For even p both the separation map and the final inversion have obstructions.

## A bound uniform in the two launch phases

With the first sender alone, shifting w by L/2 is a counter relabeling because each m+pd is even and their halves agree modulo p. The neutral profile has only even bins. With the second sender alone, shifting by L/B is a counter relabeling using the inverse of two. That profile uses only multiples of B. These symmetries survive the nonlinear update. Every target bin is odd and congruent to one modulo B. Also, w → w+L is a common counter shift by m. The averaged profile is L-periodic.

The first mixed update occurs at tick s+1. The earlier waves still add linearly in the propagation terms. Each contact contributes the mixed force F(u+v)−F(u)−F(v) with u = Eₛ cos P and v = Eₛ cos Q. The separate terms project to zero. As in the [coefficient argument](../../round101/aliases/report.md), factor the cosine sum into 2 cos[(P+Q)/2] cos[(P−Q)/2] and use the cosine series of log|2 cos|. Combining adjacent orders gives mixed cosines rP+vQ with positive integer r and v among ±(r−1), ±(r+1), excluding zero. Here v is a harmonic index. With k = min(r,|v|) their signed coefficient in units of Hₛ is 2(−1)^(k+1)/[k(k+1)]. The coefficients are absolutely summable after this combination.

Counter averaging demands r+2v = 0 modulo p. The axial frequency f = [(m+pd)r+Bv]/p must equal one of the signed target bins modulo L. Since f is odd, v is odd and r is even. Reducing twice the frequency equation modulo B and using gcd(p,B)=1 gives

    2f ≡ r modulo B,       hence r ≡ ±2 modulo 2B.

For r = 2, only v = −1 survives. The other possible values of r+2v are 4,8,−4, none divisible by odd p ≥ 3. All unwanted terms therefore have r = 2Bh±2 with h ≥ 1. Each has amplitude at most 2/(2Bh−3)² in units of Hₛ. The six signed bins are distinct modulo L. Each cosine can enter at most one measured component. Summing over three columns, two choices of sign, at most four v values, and using the bound Σ h⁻² < 2 yields a bound on the **sum** of the three relative amplitude errors.

    U ≤ 96/(2B−3)² = 96/(10p−7)² < 1/p.

If the total relative error is D < 1/p, the combined phase error is at most 2 arcsin(D) < π/p. This uses superadditivity of arcsin on nonnegative inputs whose sum is at most one. Any frequency with a leading term has magnitude between (1−D)Hₛ and (1+D)Hₛ. A missing component has magnitude at most DHₛ.

Stop at the first frame with any target above Hₚ/2. Require all three to exceed that threshold and the smallest to exceed half the largest. Otherwise abstain. With all three contacts present the ratio is at least (1−D)/(1+D) > 1/2. With only a nonempty proper subset it is at most D/(1−D) < 1/2. With no interaction the pure signals give zero. This proof concerns the first mixed event and does not authorize retrying on later readings.

## Numerical limits

Changing the force at tiny amplitudes perturbs it pointwise by at most .008 × 10⁻⁵⁰/e. Pure harmonics still vanish, so the sum of relative errors from clipping is at most 72 × 10⁻⁵⁰/(e Eₚ), allowing three columns, three bins and the Fourier normalization. The total bound D including U stays below 1/p for every odd p through 33. The bound script verifies this with rational numbers using 72/e < 27. At s ≥ 36 even the largest possible contact amplitude 2Eₛ lies below the cutoff. The force is then linear over the whole contact and no mixed signal is produced. The guarantee for all odd moduli applies to the ideal force.

If each observed scalar has absolute error bounded by η, the three normalized Fourier errors sum to at most 6(10p)(5p)η/Hₚ. A sufficient condition is that adding this to D leaves the sum below 1/p. This is a conservative measurement bound and does not cover accumulated integration errors. The required threshold decreases exponentially with p. The physical periods also grow. There are 50p⁴L scalar sites before symmetry reduction.

## Direct contact tests

We selected separate phases and axial offsets by deterministic pseudorandom draws. The direct C++ sum evaluates the logarithm of the combined contact and subtracts both pure contributions. It divides by Hₛ analytically before summing. This calculation assumes the shortest-path amplitudes. It does not recover tiny signals by measuring the whole field.

For every odd p from 3 through 25, all 2,924 operand pairs per twist returned the predicted residue. This includes 60 pairs with a,b both nonzero but ab = 0 modulo p. Reversing the twist reversed the answers and the flat comparison returned zero. Across all three twists the largest phase error was below .003885 radians. None of the 70,176 incomplete checks activated. These include the seven proper subsets of A per case and omission of B, which gives identically zero in this reduced calculation. The inherited fixed threshold 10⁻¹¹ retained only 834 of the 2,924 positive-twist answers. One longest-path probe each at p = 33 and 35 passed and the p = 37 probe fell silent. Success at 35 is a single case outside the proved cutoff guarantee.

## Propagation and order of summation

We evolved the actual two-slice update using the exact identification w+L with z+m, skipping sites outside causal support. The first detector summed the transverse field before the Fourier transform. It passed 117/117 active tests at p = 3,5,7 and all 66 omission controls. The active tests include both twist signs at 3 and 5 and positive twist at 7. At 9, none of seven active records passed the first-event test, although six decoded at the exact scheduled tick. The threshold H₉/2 is about 6.55 × 10⁻¹⁷. Small floating-point residuals triggered the stop rule prematurely.

A follow-up changed only the order of measurement. Let U shift w by L/2 and compensate z by −m/2. Let V shift w by kL/B and compensate z by −k times the inverse of two, with k = (B−1)/2. Here U denotes a shift, distinct from the bound above. Apply (1−U)(1−V) to the field before summing. Either pure contribution cancels locally. In exact arithmetic, the three bins all acquire the same nonzero factor 2[1−exp(2πik/B)], which we divide out. The shifts depend only on p. The simulation evaluates each launch phase using its canonical integer residue, ensuring that symmetry-related pure samples are bitwise identical.

This detector passed all 81 positive-twist products at p = 9, seven reversed cases and four further cases at 11. It rejected all 16 omissions. Before tick s all relevant components were exactly silent. At tick s residuals were at most 1.03 × 10⁻¹⁹. At tick s+1 measured complex components differed from the independent direct contact sums by less than 1.19 × 10⁻¹¹ in units of Hₛ. The method still depends on coherent launches and a distributed detector.

Rounding each scalar to a multiple of 2⁻⁴⁴ before differencing left **zero** correctly timed first decisions in 88 active cases at p = 9. Three cases gave the right label at the wrong time. Three of 16 omission controls also fired. Using the scheduled tick instead decoded 73/88. This is a demonstrated precision limit of the decision rule. Algebraic invertibility alone cannot guarantee observable arithmetic.

## Replay

Run `sh replay.sh` to analyze archived contact.bin, profiles.bin and difference.bin. Run `sh replay.sh --fresh` for new C++17 simulations. Both use Python's standard library. The binary files contain little-endian doubles in the order specified in settings.py and diffjobs.py. Contact records contain three complex coefficients for each of three columns. Trajectory records contain the unquantized and quantized L-sample profiles for each time. The profiles stop at the predicted first contact update for mixed launches or p+1 for pure controls. The two protocols were recorded before their respective acquisitions. The direct, raw and paired tests share conventions and software. Their counts are deterministic checks rather than independent physical trials.

