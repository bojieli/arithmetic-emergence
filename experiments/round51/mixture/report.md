# Weak mixing carries a bit but weakens the product signal

At mixing weight 0.10, the pulse carried a readable binary label along X for both tested preparations, on both grids and at every tested origin. The rectangle experiment recovered only 23.27% balanced product accuracy. The folded graph reached 23.82% and the commuting control 23.84%. None of the tested weak mixtures qualified for the joint transport and arithmetic test. No mixture yielded the required distinct X clock across the two grids and origins.

## One rule, two experiments

The graph has three periodic base coordinates and five residues. A positive Y step moves to y+1 and either preserves the residue with weight 1−η or adds j(x) with weight η. Reverse Y uses the inverse change. X and W step normally. Compare the arithmetic j(x)=x modulo five with a folded shift min(k,5−k) for k=x modulo five and a constant shift one. The folded rule preserves the absolute value of the first-harmonic Y multiplier and changes its phase.

The walk uses one distribution propagated by those Y probabilities. It draws its two operands independently by exhausting all 25 ordered pairs a,b in 0–4. Starting at x=s and r=0, apply X^a Y^b X^(−a) Y^(−b). Read the final residue directly. Every twisted and untwisted branch receives its actual weight. Choosing only the twisted path externally would answer a different question. We average success within each correct output class first, then equally over the five classes and the five possible origins. An input-independent answer scores 20%. Even a commuting control can exceed that baseline because its spreading depends on b and zero-length legs always give zero.

The physical experiment uses the same weighted neighbor operator in the real nonlinear wave model, with all single-step X and W weights unchanged. Time step is 0.2 and the acceleration is the weighted neighbor difference sum minus u plus 0.1 u log(max(u²,10⁻¹⁰⁰)). It launches opposite signs of a weak internal first harmonic on the same scalar pulse. The sign is read from a stationary calibration and the local carrier phase. A separate counterfactual measurement checks how much the two signs differ within five sites of the tracked center. See preregistration.md for all criteria and ../../round50/failure/report.md for the detector. A successful bit need not have an independent clock. The walk score is a separate property of the chosen graph. It does not show that the moving label calculates products.

## Why the intended harmonic is lost

Let B = 2π/5. Write K and L for the numbers of twisted choices in the two Y legs. They are independent binomial variables with parameters b and η. The arithmetic output is aK + s(K−L) modulo five. Averaging exp(i B r) over the five equally weighted origins removes terms with K ≠ L because b ≤ 4. Thus the mean is

    Σ from k=0 to b of [choose(b,k) η^k (1−η)^(b−k)]² exp(i B a k).

For each fixed b = 1,…,4, the Fourier coefficient in a matching the true product exp(i B a b) is exactly η^(2b). At η = 0.25 and b = 4, its value is 1/65,536. This coefficient is different from the probability of guessing correctly. Other paths can yield the right residue by coincidence. The full enumeration checked both identities within 7.4 × 10⁻¹⁶. This derivation follows the experiment and was additional to the locked decision rules.

## Results

The two count columns give the number of uncompensated origins passing the mobile-bit gate at the second speed. The first grid also passed X for every row with five passing origins. Each entry uses both input signs.

| η | Arithmetic accuracy | Folded | Constant | Ordinary origins | Magnetic origins |
|---:|---:|---:|---:|---:|---:|
| 0 | .2000 | .2000 | .2000 | 5 | 5 |
| .002 | .2009 | .2009 | .2011 | 5 | 5 |
| .010 | .2043 | .2044 | .2053 | 5 | 5 |
| .025 | .2102 | .2108 | .2126 | 0 | 5 |
| .050 | .2188 | .2208 | .2229 | 0 | 5 |
| .100 | .2327 | .2382 | .2384 | 5 | 5 |
| .250 | .2625 | .2724 | .2615 | 0 | 0 |
| .500 | .3228 | .3056 | .2705 | 0 | 0 |
| 1 | 1.0000 | .4400 | .2000 | 0 | 0 |

Only 0.50 and 1.00 exceeded both controls by the required percentage point with balanced accuracy above 21%. Only 1.00 reached the separate 80% reliability criterion at every origin. At .10 the median paired contrast inside the moving core ranged from 52.2% to 57.4% across the two launches and five origins in the second grid. At .25 it ranged from 1.9% to 9.8%. The weak regime gave several readable labels but no robust distinct X frequency. In contrast the initial W screen passed the distinct-clock candidate gate at .25 and .50 for the ordinary launch and 1 for the magnetic launch. Those W candidates lack the second-stage X-direction validation by design.

The intermediate graph has no simple residue relabeling restoring homogeneous columns. The coefficient in the first residue harmonic is (1−η)+η exp(i B x), whose magnitude depends on x for 0 < η < 1. A phase change can rotate this coefficient but cannot alter its magnitude. At η=0 ordinary translations agree, and at η=1 combining a translation by s with the residue shift sy restores the same input in local coordinates. Energy, position, amplitude and paired contrast diagnostics in those endpoint checks agreed within 1.2 × 10⁻¹². These results cover only the launch family, decision thresholds and finite intervals tested.

## Reproduction

The local prospective record was hashed and shared before running the sweeps. In this directory use

    shasum -a 256 -c preregistration.sha256
    python3 run.py
    python3 verify.py

The verification emits checks.json and the full screen.md and confirm.md tables. The file walks.json contains all output probabilities and results.json contains separate per-sign results, origin comparisons and joint decisions. Each raw row lists dimensions, η, preparation, origin, compensation flag, graph, axis, speed, signed amplitude, time and the 16 field observables in round 50 order. See ../../round50/failure/report.md. A malformed output format in the first screen attempt was corrected and that entire screen was rerun. Only the corrected records enter the analysis. The independent confirmation used the corrected writer and had no adaptive inputs from the screen. For full GPU regeneration run python3 launch.py screen and python3 launch.py confirm before the local analysis, using authorized cloudml GPU 0 and CUDA 13.1.
