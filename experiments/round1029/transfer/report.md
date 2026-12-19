# R1029 · Can isolated calibration transfer an age correction?

**A restricted carrier-amplitude correction transferred to both broad pulses. Scaling all five shape features failed.** The pulse with zero net area defeated the registered halving criterion for every method. The three available profiles support a narrow observation about which features transfer, with no evidence here for a universal pulse-independent clock.

## Split and observable

For each of W, M, P in turn, exclude **every exposure of that profile** from fitting, regularization and feature selection. W is keyed `l` in these scripts. The two source profiles each supply eight signed pairs from R1017, with dense and one irregular schedule per pair. The four training groups are the three stretches, null and delay, extreme, and R999 in two launch preparations. Each source record has its own matched isolation. The held-out profile supplies a no-drive reference only during calibration. All static feature means use the loaded R1002 isolation, including for source profiles with both launch preparations. The R1028 extra isolated samples extend interpolation support for both nonzero pulses.

The estimator uses the unwrapped k2 overlap against launch to look up raw age A and reference features at the same phase by local 16-knot interpolation. From simultaneous center channels it extracts the fractional scalar change and five R939 shape differences after normalization by the instantaneous scalar. The five are the centered k0 norm, k2 norm p, k1 norm, absolute k2 bilinear ratio and k2 fourth-moment concentration. Form current values and differences from 1, 2, 4, 8, 16, 32, 64, 128 raw age units ago, interpolating the history up to the current sample. The estimate is A less a linear combination of trapezoidal feature integrals in A. Prefix tests agree to absolute feature-integral tolerance 1e−8 on dense runs. All reported frozen methods have positive increments.

Training labels and evaluation use nominal age t + ∫b dt with sampled center drive b. Measured timestamps never enter the exposed-history estimator. The isolated lookup **does** provide a time unit and age origin. Channel organization, launch alignment, sufficient sampling for monotone phase unwrapping and matched stationary preparation are inputs. The evaluation concerns accumulated nominal drive age in these numerical radial records. It does not establish an independent absolute time standard.

Fixed bases choose ridge by four-fold waveform-group CV on source profiles, with equal record weight and mean square age error over prefixes. The selected variant trains on one source and validates on the other in both directions, choosing basis, lags, input and output scales and ridge, then refitting on both sources. It picks different models for each omitted profile. For W it chooses scalar and three normalized norms with response scaled by the isolated scalar deficit, for M k2 and scalar lag differences to 8 with current k2, and for P current k2 alone with response scaled by isolated angular frequency. Full choices are in design.txt.

The protocol, coefficients and scoring method were hashed before scoring. Aggregate baseline failures were already known. This is a retrospective transfer test, with three profiles and reused wave families.

## Frozen evaluation

Each cell reports pooled trajectory RMS / mean absolute late bias in millionths of one time unit, rounded. Compute per-record mean squared error across observed prefixes, average over signs and available profiles, then take the root. Late bias is first averaged **with sign** in t=2096…2176 for each record, then taken in absolute value before pooling. The registered goal was to halve both statistics per waveform relative to A. R1027 and R1028 have both signs on W, M and P. R1008 has both signs on W and P only. Their nominal final signed age shifts are respectively ±0.5539625, ±0.4055796875 and zero.

| Dense method | R1027 smooth | R1028 asymmetric | R1008 zero-area |
|---|---:|---:|---:|
| Raw A | 2535 / 1535 | 2261 / 1634 | 498 / 543 |
| R1028 pooled baseline | 6533 / 2934 | 6139 / 3842 | 8960 / 717 |
| Physical five-shape scaling | 7486 / 7382 | 6740 / 6643 | 6274 / 1801 |
| Divide all five by own means then multiply by deficit | 5178 / 5351 | 4862 / 4565 | 3688 / 1052 |
| Scalar and scaled k2 | 730 / 679 | 756 / 665 | 1264 / 458 |
| Same, scalar differences only | 733 / 463 | 764 / 576 | 1280 / 462 |
| Source-selected | 843 / 588 | 753 / 634 | 487 / 499 |
| Source-selected within k2 family | 740 / 401 | 696 / 517 | 720 / 504 |

Physical scaling divides amplitude residuals by their isolated amplitudes and multiplies all five shape changes by the isolated scalar deficit δ. The scalar stays unchanged. The two-channel estimate uses δΔp/⟨p⟩ with δ = 1 − mean isolated scalar. δ is 0.04022, 0.09812, 0.10079 and ⟨p⟩ is 0.10831, 0.27408, 0.27152 for W, M, P. The resulting factors are similar at 0.371, 0.358, 0.371. Other descriptors vary substantially, for example the isolated absolute bilinear ratio averages 0.266, 0.317 and essentially 1.

| Irregular method | R1027 | R1028 | R1008 |
|---|---:|---:|---:|
| Raw A | 2536 / 1534 | 2263 / 1628 | 497 / 543 |
| Scalar and scaled k2 | 727 / 698 | 753 / 656 | 1266 / 506 |
| Source-selected | 844 / 588 | 755 / 632 | 487 / 500 |

The 20 schedules use independent integer spacing draws 1–4 with seeds 1028–1047 on the same trajectories. They measure sampling sensitivity only. Pooled success can mask individual failure. On R1028, the fixed two-channel estimate improved W trajectory RMS from 1008 and 1002 to 842 and 842, short of halving. M negative late bias worsened from +292 to +881. On R1008 the same method raised W trajectory RMS from 429 and 384 to 1667 and 1669. Its modest late improvement therefore cannot establish accurate passage timing.

## Attribution after scoring

Dense ablations use the same split and source-only training. They are exploratory.

| Method | R1027 | R1028 | R1008 |
|---|---:|---:|---:|
| Full raw basis at two-channel ridge 0.01 | 4684 / 1703 | 4285 / 2365 | 2511 / 611 |
| Scalar alone with lags | 2455 / 1929 | 2177 / 1867 | 693 / 548 |
| Scalar and k2 with lags, no scaling | 784 / 653 | 802 / 678 | 1278 / 459 |
| Same but divide k2 by isolated mean only | 2027 / 2019 | 1619 / 1733 | 474 / 358 |
| k2 alone with lags, no scaling | 708 / 319 | 694 / 401 | 555 / 483 |
| Scaled k2 alone with lags | 641 / 334 | 638 / 374 | 565 / 482 |
| Scaled current k2 alone | 631 / 177 | 630 / 313 | 492 / 488 |

Restricting features accounts for most of the broad-pulse improvement. Deficit scaling provides a smaller trajectory gain with inconsistent late benefit. Ridge alone cannot explain the result. A particularly simple candidate for a **new** test is A − c∫Δp dA. After absorbing δ/⟨p⟩ into c the fitted coefficients are −0.0466054, −0.0487942 and −0.0417540 for omitted W, M and P. This post-score candidate more than halves trajectory RMS individually for every broad pulse sign and profile. R1028 negative M still worsens in absolute late bias from 292 to 381. R1008 P trajectory RMS rises from 576 and 573 to 577 and 588. The estimator still misses history-dependent effects. Its coefficients differ across source pairs, so a genuinely common fixed coefficient requires a fresh test.

Run `sh replay.sh` from this directory with the existing repository archives. `freeze.sha256` verifies the original design and coefficients before and after training. `scores.txt` and `detail.csv` give pooled and per-record results. `ablate.txt` and `simple.txt` cover the exploratory checks. No new trajectories are stored.
