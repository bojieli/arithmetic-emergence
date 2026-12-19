# How precise must the observation be?

The weakest R92 product signal at tick 40 was 6.22 × 10⁻⁹ in a field with background magnitude up to 85. To measure the cost of detecting it, we rounded the local amplitudes before any averaging, projection or arithmetic by the observer. The underlying dynamics and detector calculations retained double precision.

Each b-bit uniform quantizer covers a nominal interval of width 256 with step D = 2^(8−b). We tested offsets of 0, ¼, ½ and ¾ of a step using nearest rounding, ties to even. Every reading was at least 40 units away from the interval endpoints. The exercise concerns fixed-range observation, not floating-point precision throughout evolution.

## A sufficient error bound

Suppose each raw reading has additive error of magnitude at most D/2, with arbitrary correlations. In the arithmetic detector each complex projection averages 500 signed values with magnitude weights given by a counter cosine. Its error is therefore bounded by E = D times half the mean absolute cosine. With S the RMS of the unperturbed complex samples over 61 positions, the change in the average of the complex squares is at most 2 S E + E². Compare this to the distance from the observed point to the class boundaries and to the threshold circle. In a control case only the latter matters.

The three-axis average, counter average and time average all have nonnegative unit-sum weights. Their error remains at most D/2. The centered difference multiplied by 4π × 1.01 × r² therefore has error at most D × 4π × 1.01 × r²/(2hᵣ), where hᵣ is the radial sample spacing. Use the spatial RMS of this upper bound and the triangle inequality for each band.

Applying these inequalities to the unrounded R92 measurements before testing the quantizer gave sufficient depths of 36 bits for products, 37 for omitted-input controls and 28 for gradients. These conservative bounds assume exact detector arithmetic and the recorded unrounded trajectory. They do not establish a necessary precision.

## What the quantizers did

Across the three volumes, three launch gains and 25 input pairs there were 225 product trials and 99 missing-input controls at each setting. With any of the four bin offsets, 28 bits gave 195 correct products and 45 false controls. At 30 bits every product was correct, but 45 false controls remained. At 32 bits and every higher tested depth all products and controls passed for all four offsets. The gradient already passed for every product trial at 24 bits, with a worst spatial RMS discrepancy of .512% or less. The next coarser tested gradient setting, 20 bits, failed in every product trial.

A quiet control test is needed even when all supplied products decode correctly. A coarse observation can create apparent products in the absence of an input. The successful depths are specific to the tested writing amplitudes and fixed detector. We did not test 31 bits. Observation precision is separate from noise in the evolving field.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `shasum -a 256 -c bound.sha256` and `python3 run.py`. The latter recomputes bounds from the unquantized control independently of the earlier R92 readings. To reconstruct the originally saved bound run `python3 bound.py` with the neighboring R92/filtered binaries. Full CUDA repetition uses `sh launch.sh N` on cloudml GPU 2 for each size.

Binary order is the same three launch gains and 36 label pairs as R92, then 44 settings (11 depths in ascending order and four offsets) followed by one unquantized control. Each setting stores 366 averaged neutral samples and 61 complex arithmetic readings as little-endian doubles at tick 40 after A. The hash-checked protocol lists the depths.
