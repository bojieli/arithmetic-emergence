# R576 | Comparing propagation without synchronized clocks or a ruler

**Two stationary observers distinguished the R570 split-speed law from both R573 common-speed controls by exchanging packets.** Ratios inferred for the split branches were .90995 and .74085 against .90954 and .74010. Recovering these ratios requires a dispersion model and a common path. It requires neither a numerical path length nor a common clock origin, rate or direction.

## What is measured

Run nonlinear R570 dynamics, original nearest-neighbor quartic, in the invariant sector independent of y and counter z, periodic in W with period 5. Keep microscopic x and all five W fields. With a=5h, the exact reduced equation is

    X''=C Δₐ X − X M(X²)/2
    C=A I + B(U_W+U_W⁻¹)
    M=(4I−U_x−U_x⁻¹−U_W−U_W⁻¹)/8.

Here Δₐ is the second spatial difference divided by a². The three (A,B) pairs are (1,0), (.75,0), (.75,.125). The principal speed of W mode j in the continuum is √(A+2B cos(2πj/5)). Only the comparison with truth uses these coefficients. No R372 seven-hop operator is used.

In separate trials initialize a Gaussian packet of width 4 and amplitude .001 around vacuum X=1, with carrier cos(kx) times cos(2πjw/5), zero initial velocity. Sample the matching W projection at the receiver 32 units away. This is a controlled extended preparation with two outgoing halves. It has nonzero tails, so no first-arrival or strict support claim is possible. Reflection and translation symmetry make reverse-direction trials identical up to relabeling. I reused the same deterministic propagation for both directions, adding independent measurement noise. This tests a reciprocal medium. No wall-clock transmission is simulated.

## Local messages and gauge

Let the recorded times be a t+α and b t+β with signed a,b. Repeat a labeled pulse twice in an unchanged medium. The ratio of emitter to receiver elapsed readings is r=a/b since fixed propagation delay cancels. This identifies relative orientation as well as relative clock rate. Reversing both clocks remains a gauge choice. The repeat delay cancels exactly in the affine arithmetic, so its nominal value was held fixed across laws.

Let Aₑ be a launch stamp at A and Bᵣ its recorded reception at B. Similarly Bₑ and Aᵣ belong to a separate launch in the reverse direction. Form

    τ = |(Aᵣ−Aₑ) + r(Bᵣ−Bₑ)|/2.

This is |a| times the mean of the two transit delays. It cancels unknown clock origins and permits arbitrary launch times. In the primary simulation the two directions use a prearranged launch schedule. The follow-up randomizes it. The estimator never receives that schedule. Labeled events, stable clocks and repetition in an unchanged medium are supplied. No synchronized cross-clock timestamps are passed.

A receiver estimates delay from the intensity centroid, and angular frequency from the square root of integrated squared derivative divided by integrated squared signal. Convert receiver B frequency to A ticks by division by |r| and average with the A estimate. The observer is told which branch and trial correspond. Neither input wavenumber nor spatial units are used by the fit.

## Why multiple frequencies matter

For continuum dispersion ω²=m²+c²k², group velocity squared is c²(1−m²/ω²). In each branch regress τ⁻² on the inverse square of the measured angular frequency, allowing an independent slope. The intercept is c²/(a²L²) when the propagation distance L is shared and the packets are narrow. A square root of an intercept ratio removes a and L. This reasoning needs a frequency model. It is not exact for finite meshes, broad packets or nonlinear conversion. Test six distinct carriers k=1.5,2,2.5,3,3.5,4.

| Law | True c₁/c₀, c₂/c₀ | Finest inferred ratios | Single lowest carrier transit ratios |
|---|---|---|---|
| Common unit | 1, 1 | 1.00040, 1.00085 | .96209, .90883 |
| Common matched trace | 1, 1 | 1.00051, 1.00101 | .95037, .88349 |
| Split | .90954, .74010 | .90995, .74085 | .86833, .62914 |

A single carrier would incorrectly classify the second W branch as split even for both common-speed controls. This is gap dispersion. Testing only W=0 would miss R570's split altogether.

## Resolution and noise

On a length-128 ring, leapfrog step dt=h/2, the split estimates at h=.05,.025,.0125 are (.90908,.73835), (.90979,.74038), (.90995,.74085). Richardson extrapolation gives (.91001,.74101). The discrepancy does not vanish under mesh refinement alone. At h=.025 halving dt changes ratios by at most .000064. Multiplying amplitude by ten changes them by <.000008. Increasing Gaussian width from 4 to 5 changes them by up to .000733. Changing the initial measurement gate [10,65] to [12,63] at h=.0125 shifts ratios by ≤.000179. The maximum fraction of squared signal outside the inner gate relative to gate power was .00572 on this mesh.

With independent signed clock rates of magnitude .4–2.2, additive offsets ±200, timestamp centroid errors of standard deviation .01 in simulator units and relative frequency errors .001, all 256 random clock settings classified all three laws correctly. The rules were within 2% for common and >5% separation for split. The largest 95th percentile absolute ratio error over the six comparisons was .00134. Repeated calibration pulses span 11,500 simulator units, yielding 2.39 ppm relative rate error at the 95th percentile. This long time baseline is assumed, and the jitter experiment repeats the same simulated packet records. In the noiseless test clock variation changes ratios by <10⁻¹².

### Separately sampled clocks and unknown processing delay

In a follow-up length-160 ring, h=.025 and dt=.0125, repeat at distances 24 and 32. Receivers sample their own uniform .025 ticks with random starting phase, independent rate magnitudes .5–2 and signs, noise RMS 10⁻⁶ in the projected field. Interpolate the simulated .025-cadence output onto each local grid. Identify packet samples above 3% of peak smoothed analytic envelope independently within broad per-trial records. No shared crop boundaries enter this fit. Source pulses are identified and captured without overlap. The receivers still need these event associations.

Each common law passed 32/32 and the split law was recognized 32/32 at each distance. Largest 95th absolute ratio error was .00150. Adding a fixed two-unit receiver delay in branches 1 and 2 made the common unit law look split (.94306,.94355). Both common controls failed their 2% gate. Differencing transit times across the two paths before fitting removed the fixed processing delay, giving medians (1.00036,1.00080), (1.00061,1.00112), (.90992,.74105). Every trial passed again, assuming the same clock conversion and stable additive branch delays on both paths.

## Limits

* If branch j follows an unknown length Lⱼ, the experiment measures cⱼ/Lⱼ. A rescaling of both by the same factor is indistinguishable. Reciprocity and mode-independent paths are physical assumptions. The reciprocal sum cannot isolate directional one-way anisotropy.
* Without a dispersion family, any finite set of group delays can agree while high-frequency asymptotes differ. Gaussian packets do not measure the outer causal bound. A common time scale, absolute distances and the direction of time remain undetermined.
* The two common laws differ in absolute speed but deliberately yield equal branch ratios. Passing this test in one direction on three bands is insufficient to establish full universal Lorentz geometry. The observations are made by ideal stationary instruments, without a demonstration of observers assembled internally from bound matter.

## Replay

Use `sh replay.sh` here. The C++17 threaded programs generate reduced packet traces locally. Set PYTHON to a NumPy/SciPy environment if necessary. infer.py reads packet time series and retains four sets of noisy message fields in messages.npz. In order these are paired repetition stamps, A launch, B reception, B launch, A reception and two local frequencies. sample.py tests local sampling and saves ratio results in sample.npy. Full summaries are results.txt and sample.txt. CPU only.
