# R451 • The large charge oscillation comes mainly from a higher internal mode

## Verdict

Both published period predictions fail the dominant-line criterion on the completed runs. The large oscillation is reproducible at high cadence. The evidence points to conversion between two k=2 amplitudes and the conjugate of a **higher** k=1 mode. This gives an approximate charge during conversion, distinct from the rev Noether charge. It also makes the slow breakdown of that approximation much easier to see.

## Direct test of R441

In the unmodified R410 periodic 25-component orig runs (L=512, dx=2, dt=.4, pin=1, noise=1e-4), detrended Hann spectra of N1+N2 give the following. Peak locations have been interpolated by zero padding, which does not increase resolution. These are period estimates, not decay fits.

| rev input ω | published T | strongest T in first 5000 | strongest T, independent high-cadence radial T=1200* |
|---|---:|---:|---:|
| .394592 | 221 | 222 | 218 |
| .391000 | 438 | 210 | 199 |
| .388200 | 1998 | 202 | 187 |
| .385336 | 726 | 192 | 180 |

*Last column uses only 1200 units, dx=.5, dt=.1. All evolutions use orig. Only the input profiles were solved in rev.*

At ω=.391 the first and second 5000 intervals each span >11 predicted cycles. The line near 210 is stronger than the line at 438 by a factor 23 in the first interval alone. Both histories now cover 20000 units. The .391 full-spectrum peak has period 211.07 and amplitude 4.228, versus .0457 at 438. At .3882 the full trace covers 10.01 predicted cycles, with period 211.27 and amplitude 1.138 at the strongest peak versus .0745 at 1998. Its dominant period drifts from 202 to 348 between the first and last quarters. This rejects a stationary dominant 1998-unit clock and does not exclude a weaker slowly varying component. At J44, 770 is a local autocorrelation maximum, not a stationary spectral peak. The dominant period changes from 192 to 317 between the first and fourth windows. The secondary 688 peak in the first window weakens substantially. R441 inverted selected recurrence lags to estimate a mass and overinterpreted their agreement.

The exact gaps from the counter blocks are .35943567 and .41562694. The former is present in the spectrum. The reported fitted .3591 and exact second gap yield predictions of 432 and 1878, slightly different from the published targets. Using both exact gaps gives 453 and 2349. Free leapfrog frequencies are (2/dt)asin(m dt/2), or .359746 and .416107. Applying the same map to the initial ω gives 452 and 2364. These free estimates ignore the inhomogeneous profile, the pinned mean near .999, mode mixing and the relaxation of the initial state. No version explains both large observed peaks.

There is also a selection issue. Two k=2 modes have total label 4 mod 5. A pair of labels ±1,±2 sums to ±1 or ±3. The only match is 1−2=−1. Thus a conjugate k=2 would be required. In addition a quadratic observable involving two amplitudes normally carries their **difference** frequency, without an automatic factor two. The difference of free masses and the supplied initial frequency alone has no such predictive status.

### Direct cadence check

R452 fast44 (same orig 3D configuration as J44) reaches t=1200. Every-step logging reproduces the archived Q samples to 1.0×10⁻¹³. The peak is 183.96 at stride .4 and 184.19 at stride 10. At stride 100 the strongest peak moves to 242, with fewer than 13 sample intervals. The large early charge oscillation survives removing the light-log sampling alias. The full-log cadence undersamples this mode, so E25 from the old logs needs separate cadence controls.

## Independent radial intervention

R406 radial leapfrog, 25 real fields, no pin or noise, exterior 1/r matched at r=300, boundary r=1600, t≤1200. The core cannot receive ordinary reflected core waves during this test. This is a separate grid experiment with different initial exterior and no long-time lifetime claim. At fixed dt=.2, halving h=2 to 1 changes the reported peak by less than the displayed resolution. Changing (h,dt) from (2,.4) to (.5,.1) shifts it by 3–5%. Stride 10 and true high cadence agree to 1%. The early carrier measured at r=4 differs from the initialized ω by .005–.009. Both are substantial discrepancies for a prediction based on near cancellation.

For the independent intervention runs at h=1, dt=.2, diagonalize the k=1 block by increasing mass. Indices 0,2,3 are even in x and accessible to these symmetric initial conditions. Their masses are .359436, .672499, .817650. Remove exactly one eigenvector, both quadratures, from the force at every radius and repeat from the same data. This deliberately deforms orig. The initial k=1 amplitude is zero. These results test whether the specified mode is needed for the large early signal.

| ω | intact Q peak amplitude | omit 0 | omit 2 | omit 3 | two largest angular frequencies, intact index 3 | difference period vs Q |
|---|---:|---:|---:|---:|---|---|
| .394592 | 3.87 | 4.25 | 4.36 | .28 | −.7708, −.7986 | 226 vs 220 |
| .391000 | 4.41 | 4.96 | 5.15 | .40 | −.7634, −.7943 | 203 vs 202 |
| .388200 | 4.77 | 5.46 | 5.75 | .51 | −.7584, −.7914 | 190 vs 190 |
| .385336 | 5.06 | 5.91 | 6.32 | .62 | −.7538, −.7890 | 178 vs 181 |

The intervention meets the predeclared selectivity criterion in all four cases. The residual dominant period after deleting index 3 is about 39. The faster of the two index 3 carriers is close to minus twice the actual k=2 carrier. A forced and a shifted natural mode could beat in this way. The frequency differences are measurements on the same trajectories, so the table does not constitute an independent frequency prediction. Deriving the shifted frequency from the coupled fluctuation operator remains open. R457 independently finds a frozen-core eigenfrequency .76636–.74852 with strong overlap, close to the slower component. Combining the initial frequencies without depletion predicts periods 275–284 and misses the trend. The k=1 modes share open lower channels, so a line below .81765 alone does not prove a true bound state.

## A charge that distinguishes conversion from slower losses

The vertex X₀X₁X₂² permits q₁+2q₂=0. The diagnostic generator for N1 has half the normalization of N2. Therefore this interaction alone conserves **I=N2−4N1**, predicting δN1/δ(N1+N2)=1/5. The large oscillations have N1 and N2 changing with the same sign, unlike an earlier interpretation in the brief. In the radial simulations the index 3 contribution alone is .201–.203 of the total line amplitude with negligible phase offset. The counter-two contribution is .800–.801.

The independent periodic first-5000 windows give residual amplitude |I|/|Q| of .0030, .0026, .0004 and .0075 in descending ω at each Q peak. The coefficients were fixed from the vertex. In J38 the first-window standard deviation falls from 3.46 to .070. This cancellation permits a direct view of the other interactions.

| orig run | I mean 0–5k | 5–10k | 10–15k | 15–20k |
|---|---:|---:|---:|---:|
| J38 | 38.34 | 38.30 | 38.23 | 38.01 |
| .391 | 40.88 | 40.49 | 38.39 | 31.73 |
| .3882 | 42.53 | 37.27 | 22.45 | 14.02 |
| J44 | 44.13 | 39.06 | 21.31 | 13.61 |

Thus the approximation can break badly. Other vertices, including X₀X₁²X₋₂, do not preserve I. This is evidence for an approximate symmetry of the early dominant process only. The slow evolution of I does not measure spatial escape, energy or an object lifetime.

## Replay

From round451/beat use ../../round408/clocks/.venv/bin/python for all local Python commands. Run run.py (includes original multiper.py with paths and file names changed), invariant.py, radcheck.py, cutcheck.py and fast.py. Results appear respectively in results.txt, invariant.txt, radial.txt, cuts.txt and fast.txt. sh fetch.sh and sh fast.sh update the compact periodic histories. sh rad.sh then sh cut.sh reproduce radial trajectories on cloudml3 using CPU and archived R410 input profiles. rad.py patches the R406 source for high cadence. ablate.py adds the projectors. The parent R452 fast run replays J44. No GPU jobs were started by this lane.

## Slow changes do not require periodic wave returns

I also ran the four orig radial starts through t=20000 on the R444 absorber (R=400, h=1, dt=.2) with and without an x-odd perturbation of amplitude 10⁻⁵. Here x is the internal index. The measured initial-norm amplification never exceeded 1.27, and the maximum relative mean E100 change due to this perturbation in the last quarter was 5.5×10⁻⁸. No evidence of this specific odd instability. These coarse controls do not exclude other modes. The R444 fine energy runs take precedence for quantitative estimates.

Unperturbed J44 had mean I inside r=100 of 42.61, 35.56, 25.52 and 20.92 over successive 5000 windows. Its E100 means were 17.33, 15.76, 14.05, 13.14. J38 also lost energy (15.49 to 14.78) with less change in I (38.08 to 36.14). This intervention leaves no periodic boundary or imposed x-odd disturbance. Both transport through r=100 and symmetry breaking can change I100. The comparison underlines the need for direct energy and charge fluxes. The spherical boundary is absorbing only approximately.

Replay this part with sh odd.sh, wait for remote odd.py completion (eight files each 2002 lines), copy /public-tools/r451/odd*.txt into this directory and run oddcheck.py. See oddresults.txt.

## Completed R441 trajectories, R476 follow-up

Both tests reached 20000. The whole-record peak periods are 211.07 and 211.27 for .391 and .3882. Published lines at 438 and 1998 have amplitudes .0457 and .0745 against leading amplitudes 4.228 and 1.138. The synthetic detector recovers both injected lines at stride 10. Neither prediction describes the dominant oscillation. The .3882 second half spans just five predicted cycles and the dominant frequency moves, precluding a precise upper bound on any slow component. See complete.txt and the updated data.jsonl.
