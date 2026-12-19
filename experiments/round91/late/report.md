# A reliable product can obscure the gradient at the same instant

The [mixed coefficient calculation](../dual/report.md) selected 40 ticks after the second input. Can one observer recover both a product and a long-range gradient from the same evolving state at that time?

In N = 400 and N = 600 we prepared the [opposed law](../../round89/opposed/report.md) with its compensated spherical source and three checkerboard gains. The field remains exactly uniform across counter labels before either input. We evolved this reduced sector to tick 26,976 and expanded all five counter labels. The B input acts then and A acts two ticks later. A reflection in the w direction still reduces storage. The full twisted evolution continues under the same external source.

The arithmetic observation uses the original R90 detector at 10⁻⁹. The gradient uses the mean over the five counter values at each point, averaged over the eight ticks ending with the arithmetic reading. We computed radial centered differences on the w axis, xw diagonal and xyw diagonal in both R84 bands. Joint success requires the correct class and RMS gradient errors below 2% in both bands.

## What failed

At the chosen time, all 150 products were correct and all 66 omitted-input controls were quiet at the arithmetic detector. The weakest product signal was 6.22 × 10⁻⁹. At the original tick 20 all products were also correct but the weakest signal was 1.88 × 10⁻⁹.

**No product trial satisfied both gradient criteria at either time.** At tick 40 the worst spatial RMS reached 890.3%. Yet on the w axis considered alone it stayed below .58%. Omitting A restored both gradient measurements in every case. Omitting only B failed in every A-only control. This localizes the failure to the neutral field excited by A. A reference subtraction would require knowledge of another trajectory. The next test instead averages over neighboring sites of the same field.

Each case passed the correction-window check. These trials share a prescribed source, geometry, detector and update. They are deterministic cases and do not represent independent random samples.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. CUDA repetition uses `sh launch.sh 400` and `sh launch.sh 600` on cloudml GPU 2. Each binary stores gains 1, .999, 1.001, both labels from −1 through 4 with omission coded −1, then 48 ticks of 488 little-endian doubles. Each tick contains three rays at 122 sites followed by 61 complex projected amplitudes. Logs record ppm, a, b and the cumulative correction-window flag per gain.
