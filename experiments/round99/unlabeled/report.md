# Multiplication survives deletion of the counter labels

A receiver can recover the product without knowing which of the five field readings at a position belongs to which counter. It still needs to know which five values belong together and how the spatial sites are arranged.

## A measurement invariant to permutations

At each spatial site compute either the range, maximum minus minimum of the five values, or their mean absolute deviation from the site average. Both functions are invariant to arbitrary permutations independently at each site and tick. The range needs comparisons and subtraction. The deviation can use fixed sums and absolute values. Neither uses products of measured signals.

Use x and j from −5 through 4 at positions (x, 5j, 50). Average the local statistic over x, then take its Fourier coefficient in j with weights exp(−2πij/5). The second layout takes only even x and j, giving 25 spatial positions and 125 field samples. Test the five fixed unoriented axes and require two consecutive qualified readings as in [R95](../../round95/unscheduled/report.md). No write time or counter phase enters this rule.

## Why an unlabeled quantity can carry a product

On a transversely uniform background with the periodic writes, choose the even integer b′ congruent to b modulo five. Transform

    x′ = x − b′,   y′ = y + 5ab′,   z′ = z − b′y.

A forward y move changes z′ by x−b′, so this transformation preserves the twisted edges. It preserves the alternating parity and takes the two-input data to the b = 0 description. A permutation-invariant local statistic loses the counter shift. The sums over x and j are permuted, with the Fourier weight acquiring the factor exp(2πiab/5). Both the full layout and the even subset are closed under these translations modulo the transverse periods. At b = 0, simultaneous reflection x→−x and y→−y preserves the data and forces a real Fourier coefficient. The five unoriented axes therefore identify the product whenever a nonzero coefficient is detectable.

This extends the [shift argument](../../round74/coexist/report.md) to symmetric local functions. The proof requires transverse symmetry. The spatially varying Gaussian plus shell drive in the actual tests breaks it. The measurements below test whether this breaking matters in the selected preparations.

## Numerical results

Across three joint size and detuning conditions, each with eight launch phases, the full range detector recovered all 600 products with no false positives in 264 controls. Both the full and even mean-deviation layouts also passed all 600 and 264. Sample delays were 2–19 ticks after the second input, excluding communication time. The reduced range layout made five wrong decisions and triggered on 19 controls. Taking fewer sites without regard to the measured statistic can fail.

R95 supplied the amplitudes, writes, launch offsets, spatial coordinates and hidden timing protocol. The R96 reruns recorded fixed-point raw observations. Re-examining the same simulations under different measurement functions does not provide independent evidence about nature. A hardware implementation requires extra assumptions.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The inputs are the three R96/aperture binaries and logs. Each reading was rounded to 30 bits over a width of 256 before the unlabeled measurement.
