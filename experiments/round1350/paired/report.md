# At equal peak amplitude, the wider pulse adds more short-term error

All 72 batches finished. Contrary to the prediction, the fast pulse never had the larger paired 32-window peak in 48 matched low-noise signed comparisons. The same ordering held in 48 first-site comparisons and 26 valid high-noise comparisons.

| Half-duration | Worst paired detector ppm | After 2600 | Linear forecast error | Quadratic forecast error |
|---|---:|---:|---:|---:|
|96|826.08|5.68|102.44|18.33|
|384|1528.37|71.16|1104.10|629.63|
|576|2155.07|148.82|2316.04|1942.76|

These are maxima for low noise over 32-unit windows. The paired residual removes the actual unforced history and the incident prediction. Section 7 asks whether wave shape predicts the residual. For a derivative pulse with width W the peak of its integrated central signal scales as bW, even though the final integral vanishes. Fixing b confounds duration with this excursion. R1394 will hold bW fixed. The quadratic forecast offers little protection on the longest strong pulse at this resolution.
