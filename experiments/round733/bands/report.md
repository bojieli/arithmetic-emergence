# Two dispersion measurements in three dimensions

**Correction, Dec 15.** Map slots 0 and 2 were applied with x and z exchanged relative to R725. This experiment used transverse correlations on two axes. Its measured waveforms remain valid for that medium. It cannot validate the specifically aligned R725 ensemble. See [R739](../../round739/aligned/protocol.md) for the corrected dispersion test.

All 36 cases completed. Three independent samples per mesh each supply two directions and two masses. Fit one frequency by least squares on the normalized initial-pattern projection at 64 spatial taps over 65 times. Use the measured vacuum masses and the discrete uniform time and space derivatives to infer the effective speed. No speed parameter enters the mixed-medium evolution. [Protocol](protocol.md) and measurements (`results.log`).

| Grid side | Speed range | Largest paired gap | RMS offset from .88941 |
|---|---|---|---|
|64|.890100–.890731|.000237|.001073|
|128|.889799–.890011|.000086|.000498|
|192|.889748–.889895|.0000474|.000418|

All criteria pass. Every finest estimate is above the side-32 static estimate. Its sampling error excludes finite-size bias. Resolving the absolute coefficient warrants a larger static solve. The species comparison within one sample is tighter. The two directions also have different wavelengths, limiting the angular comparison. This probes two weak modes and long wavelengths in a frozen spatial ensemble. A microscopic limiting speed does not follow.

One waiting script for seed 7330 was moved from GPU 2 to GPU 3 on cloudml before it started because another workload occupied GPU 2. No active simulation was interrupted.
