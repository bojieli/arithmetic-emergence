# The isolated sampling grid accounts for much of P's scaling discrepancy

The finer rest solver saves every internal step (.0625). All original isolated samples reproduce exactly, including the extension. Replacing the isolation lookup alone reduces the corrected width-1440 odd scaling discrepancy from 11.90 to 1.90 microtime and the even discrepancy from 8.97 to .60. Both meet the [protocol](protocol.md). These residuals are still 6.7% and 32% of the corresponding small signals. The remaining differences cannot be attributed to continuum dynamics by this test.

The fixed-area corrected active RMS at widths 360, 720 and 1440 is 418.4, 144.7 and 28.6 microtime. The coarse lookup gave 418.6, 145.5 and 32.3. The longer-pulse trend persists. R1042 scaled odd and even curves use amplitude factors to the first and second powers respectively. Results (`results.log`). Run fine.py with the R417 environment and R1022 fine executable. Every exposure record is unchanged.
