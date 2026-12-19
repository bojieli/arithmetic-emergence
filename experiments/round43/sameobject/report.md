# Can one moving packet carry two clocks?

Two phases measured in the same real field slowed by nearly the predicted amount while the packet remained localized. At measured speed 0.373 the expected rate was 0.92783 relative to rest. The carrier oscillation gave 0.92495 and the internal tag gave 0.92415. The deviations persisted under numerical controls. Faster launches exposed a limit to treating this packet as one object.

## One real field

Use the graph of round 42 on periodic coordinates x, y, w and r of lengths 20, 20, 121 and 5. The six neighbors are the forward and backward steps along x, y and w. A y step of sign s also adds sx to r modulo five. Evolve one real field by centered second differences in time with step 0.2,

$$
\ddot u=\sum_{j\sim i}(u_j-u_i)-(1-0.1\log u_i^2)u_i .
$$

The right side uses a squared-amplitude floor of $10^{-100}$ in the logarithm. The pulse travels along the commuting w direction. Let $a=0.1$, $B=2π/5$, $b=\sqrt{a^2+B^2/4}$, $F=\sqrt{1+2b+a}$ and $R^2=x^2+y^2$. For launch parameter v put $W=γ(w-vt)$, $s=γ(t-vw)$ and $γ=(1-v^2)^{-1/2}$. At time zero and one step earlier prepare

$$
u=e^{-a(R^2+W^2)/2}f(s)+ε e^{-(bR^2+aW^2)/2}\cos(Br+Fs-Bxy/2).
$$

Use ε = 0.01 and integrate $f''=(a\log f^2-1.3)f$ from unit amplitude and zero velocity. The launch uses a continuum boost ansatz. Subsequent evolution has no prescribed trajectory, oscillator forcing or independent tag update. The two components interact through the logarithm.

## Tracking and calibration

Use the circular energy centroid along w. At each site the energy weight is the squared centered time derivative plus $(1.1-a\log u^2)u^2$ and half the sum of squared differences to neighbors. Sample the unwrapped center X once per time unit. The predicted proper-time fraction over 120 units is

$$
P=\frac1{120}\sum_{j=0}^{119}\sqrt{1-(X_{j+1}-X_j)^2}.
$$

This takes the continuum wave speed as one. The tracker uses the full packet. The clock readings use cubic interpolation along w at that center, at x = y = 0, with all five internal residues available.

* For the real carrier take the angle of the residue mean of $u-i\dot u/\sqrt{1.3}$. This phase convention need not rotate uniformly.
* For the tag take the angle of $\sum_r u_r e^{-iBr}$. Scaling by $1/(2.5ε)$ normalizes its amplitude.

Unwrap consecutive angles and fit a straight line to phase against laboratory time. Divide by the slope of the corresponding independent stationary launch. The measured rest rates were 1.15859 and 1.45673 radians per unit time. No launch velocity or predicted frequency enters the tag phase extraction.

Measure tag localization by subtracting the residue mean from both field and time derivative, then summing their squared deviations. The table gives the smallest fraction within radius five of the energy center over the 121 samples. This includes all nonuniform internal components. It is a share of the tag norm, not a fraction of the total energy.

| Launch v | Measured speed | Predicted P | Carrier rate | Tag rate | Minimum tag fraction |
|---|---:|---:|---:|---:|---:|
| 0.2 | 0.19413 | 0.98091 | 0.98064 | 0.98068 | 0.939 |
| 0.4 | 0.37298 | 0.92783 | 0.92495 | 0.92415 | 0.963 |
| 0.5 | 0.44397 | 0.89603 | 0.89021 | 0.88742 | 0.896 |
| 0.6 | 0.47400 | 0.88026 | 0.87750 | 0.87271 | 0.493 |

For launch 0.4, the tag centroid stayed within 0.262 of the energy center. Fitting against integrated proper time directly left fractional slope errors of −0.313% and −0.399%. The maximum cumulative phase discrepancies against the two calibrated clocks were 0.446 and 0.705 rad. The late half alone gave a tag ratio of 0.92528 against 0.92785 predicted. At launch 0.6, the tag centroid separated by as much as 8.09 and its own normalized local tag amplitude reached a minimum of 0.014. A phase observed at the energy center then describes only part of the tag.

## What the controls establish

At launch 0.4 reversing direction reproduced both ratios to six decimal places. Enlarging the transverse periods to 30 gave a tag ratio of 0.92404. Reducing ε tenfold gave 0.92417. Reducing the prepared tag frequency by 20% in both stationary and moving launches gave 0.92409. The persistent rate is therefore insensitive to that change in initial oscillation.

Halving the time step gave prediction 0.92879 against 0.92560 and 0.92382. This check does not refine the spatial graph. The maximum sampled relative change of the continuum-style energy sum in that moving run was 0.952%, compared with 0.560% at the original time step. The energy estimate is a tracking diagnostic with finite-step oscillations. Precision at the level of the residuals requires further study.

Using the centroid of mean field squared plus mean velocity squared instead gave P = 0.92356 at launch 0.4 and 0.93486 at launch 0.2. Oscillations in this alternative centroid contaminate successive position differences. Following the tag centroid instead gave 0.92728 and 0.96848. The trajectory convention matters even when the mean speeds agree closely.

Removing the neutral carrier altered the rest tag rate to 1.80835 and the measured speed to 0.31813 at launch 0.4. The tag alone remained localized about its own energy center. These tests support co-transport and approximate rate agreement in a particular preparation. They do not establish that the carrier is necessary for localization, that the packet is permanently bound or that all clocks obey a universal rate law.

Run python3 run.py with a C++17 compiler. The 16 configurations in results.json list transverse period, launch parameter, inverse time step, tag amplitude, prepared tag frequency multiplier and carrier flag. Samples are saved every ten units. A clean repeat reproduced the results byte for byte.
