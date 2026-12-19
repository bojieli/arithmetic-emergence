# How accurate must a local write detector be?

The detector recovered all 16 replacement answers when its forecast was rounded to single precision. It also succeeded at a fixed rounding step of 2⁻¹⁵ with no missed or false activations. At 2⁻¹⁴ it still decoded every answer while missing some intended cells. At 2⁻¹³ it recovered only two answers and failed every full control comparison.

**The detector needs a minimum signal strength.** It receives no amplitude, position or support radius as a runtime parameter. Its fixed threshold nevertheless assumes that a meaningful pulse can be distinguished from ordinary prediction error. No purely local classifier of the same observation can separate arbitrarily small signals from bounded nonzero uncertainty.

## What was measured

The R67 controller compares five field values at a spatial cell with its stored prediction. It removes the mean difference across the five labels and measures the root mean square of the remaining differences. Above 3.16228 × 10⁻⁵, it resets the previous counter variation while preserving the inferred incoming pulse. Only the forecast delivered to this controller was quantized. The propagation and measured field remained in double precision.

At W launch parameter 0.35 we tested the four initial products 1 through 4 with replacement by their negatives modulo five. We observed the combined result at +36, +42, +48 and +60 after the final source. The 16 observations reuse four input transitions, each realized through five synchronized phase histories. Controls omit the first write, the second write, both writes or the moving carrier. See [method and replay](method.md).

## Where precision begins to matter

The single-precision and 2⁻¹⁵ trials had no missed cell activations or false triggers. At 2⁻¹⁴, the controller missed 1,346 of 41,882,880 intended carrier-cell activations and triggered nowhere else. Its maximum relative Euclidean change from the exact observed disk was 0.53%. All 16 replacement readings and their paired controls remained correct. Eight also met the spatial criteria, the same as the exact case. These word-level successes do not satisfy the stronger test of perfect event detection.

At 2⁻¹³ the system had 51.84 billion false cell activations on silent ticks summed across carrier histories. A run receiving no inputs from the beginning still showed zero false activations. The undisturbed carrier is uniform across the five labels, so equal rounding errors cancel exactly. After an input makes the labels different, the rounding errors also differ. Testing silence after a message is essential.

A separate systematic-error control added +q/2 to two forecast labels and −q/2 to the other three. With q=2⁻¹⁴ an undriven trajectory stayed silent. With q=2⁻¹³ every cell fired on every tick even without a write. These constructed cases demonstrate a worst-case possibility. They do not represent a measured noise distribution.

## The sharp detection limit

At the edge of the prescribed pulse, the counter-varying root-mean-square signal is M=4.76445 × 10⁻⁵. The frozen detector tolerates projected error strictly below 1.60217 × 10⁻⁵ at every cell. In principle a threshold at M/2 could increase that uniform margin. Once uncertainty reaches M/2, the observation halfway between silence and the edge pulse is compatible with either cause. A new threshold cannot resolve the ambiguity.

For independently bounded component errors the first possible full-strength edge miss occurs at an absolute error of 1.82119 × 10⁻⁵. A false trigger becomes possible above 3.22749 × 10⁻⁵. These distinct thresholds explain how one rounding grid can miss intended sites without firing elsewhere. The [derivation](margin.md) states the norms, assumptions and numerical checks. The bounds concern one local decision. Subsequent field dynamics have separate sensitivity.

## Transfer to weaker inputs

At radius ten, ideal detection throughout the continuum pulse requires a source amplitude above 0.00663724 in simulation units. We halved the b-pattern amplitude from 0.01 to 0.005 with the same threshold and an exact forecast. The effective activation radius shrank to 9.71261. The controller missed 3,499,560 intended cells, or 8.36%, yet recovered all 16 replacement answers. The matched half-strength run without control recovered four. This finite experiment shows that full coverage was unnecessary for decoding these transitions. It establishes no general tolerance to loss of support.

The no-input stimulus, biased silent tests, matched blank and current-message results are in [counts](counts.md). The small overlap with R67 agreed within 2.45 × 10⁻¹⁵. Run sh replay.sh for archived-data verification. The trigger still uses an explicit field forecast and externally supplied inputs, and the detector still uses a separate trajectory and five settings.
