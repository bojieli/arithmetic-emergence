# Can one velocity and one interval predict unfamiliar clocks and pulse spectra?

Train on two internal harmonics at launch speed 0.6 and two pulse spectra. Then change all three inputs. At the coarsest spacing the largest disagreement between clock time and signal-inferred time in the held-out experiments was 1.7752 over an eight-unit laboratory interval. At the finest spacing it was 0.02778. Halving the spacing reduced this discrepancy by a factor close to four each time. A separate sequence near the lattice cutoff retained an error of 1.22835.

## The events

Use 40 actual clock records from round 21 embedded in run.py. These are Gaussian solutions of the nonlinear logarithmic wave, evolved for T = 8 time units in an axial reduction. Each record supplies its charge-centroid displacement $vT$ and unwrapped internal phase divided by the measured stationary phase rate, $\tau_{\mathrm{clock}}=RT$. The launch parameter u specifies the initial boost. The measured mean velocity v need not equal u on a coarse grid. Each resting harmonic has its own measured tick period. That calibration is independent of the moving records.

At both ends of each recorded interval, launch independent test pulses from the measured clock center to stationary receivers at coordinates ±40. The two launch events are externally marked. The second pulse uses the recorded endpoint, eliminating any need to extend the clock trajectory beyond the earlier simulated window. The receiving clocks use a common laboratory time unit. Their offsets cancel when taking differences on each receiver.

Each signal is a separate solution of the one-dimensional massless scalar lattice wave on the same base spacing as the nonlinear clock. We propagate the spectral amplitudes
$$
a(k)=\exp[-(k-k_0)^2/(2\sigma^2)],\qquad \omega(k)=2\sin(kh/2)/h
$$
with width 0.3 in wave number, using coordinates oriented toward each detector. Carrier wave numbers are 0, 1, 2 and 3. The entire wave packet evolves by its lattice phases. We take the maximum of its intensity as the arrival. The script uses trigonometric interpolation to center launches between lattice sites. These are scalar signal analogues and independently prepared nonlinear clocks. Their emission and reception do not come from a microscopic interaction.

## Two estimates of the same interval

Let P be the difference between the two arrivals at the rear receiver and F the difference at the forward receiver. For an ideal nondispersive signal of speed c,
$$
P=T+vT/c,\qquad F=T-vT/c .
$$
The measured quantities are therefore
$$
\beta_{\mathrm{signal}}=(P-F)/(2T),\qquad
\tau_{\mathrm{signal}}=\sqrt{PF}.
$$
For constant velocity the latter equals the proper time of the straight inertial path between these events. This comparison is independent of the fitted speed scale. If the extended clock accelerates or deforms, its elapsed time can differ even in a relativistic model. The study measures the total disagreement. It does not separate those effects from lattice dispersion.

## Joint fit and held-out prediction

At each spacing fit only records with u = 0.6, internal harmonics 0 and 1, and carriers 0 and 1. We fix the common speed scale c by dividing the known baseline 40 by the mean stationary travel time of those two spectra. Fit a single response coefficient b so the normalized velocity is bu and the clock rate is $\sqrt{1-(bu)^2}$. In this model the physical velocity is cbu. The least-squares projection of the training mean $(\bar\beta,\bar R)$ onto the positive unit quadrant gives
$$
b=\bar\beta/[0.6\sqrt{\bar\beta^2+\bar R^2}].
$$
This weights the two dimensionless readings equally. The unit-circle constraint is the hypothesis tested on held-out cases. It is imposed during calibration. The predicted velocity and elapsed time for u = 0.8 use only this fit. We keep all clock records at that speed out of the fit, along with both higher test harmonics and both higher-frequency spectra. No parameters are retuned for those cases.

The four simultaneous holdouts at each spacing use u = 0.8, harmonics 3 and 6, and carriers 2 and 3 in all combinations. Each clock endpoint record is reused for two pulse spectra. The cases are deterministic and are not independent statistical trials.

* From h = 1/2 to 1/16 the fitted c went from 0.981685 to 0.999712. The launch gain cb went from 0.959639 to 0.999365.
* The largest absolute difference between signal-inferred speed $c\beta_{\mathrm{signal}}$ and the simulated charge-centroid speed fell through 0.206253, 0.052763, 0.013262 and 0.003319. The maximum error of the fitted velocity prediction cbu fell from 0.430762 to 0.008316.
* The direct interval discrepancies fell through 1.775207, 0.443832, 0.111105 and 0.027782. The largest error of the fitted interval against the clock reading fell through 3.191464, 0.957535, 0.249013 and 0.062838. The extrapolation includes the additional assumption that the same launch parameter generates the same velocity across modes.
* At h = 1/16 the joint fit predicts velocity 0.799492 and interval 4.802963. Harmonic 3 gives velocity 0.796913 and interval 4.822847. Harmonic 6 gives 0.791176 and 4.865800. Carrier 3 at harmonic 3 yields 4.795065 from signal arrivals. Even the finest finite-grid tests do not coincide exactly.

For the stress test $r=\mathrm{round}(3.6/h)$, the largest discrepancy between signal and clock intervals at launch 0.8 across all four carriers changed from 1.32851 to 1.22835 across the same refinement. This changes the physical excitation to keep its carrier near the cutoff. The observed agreement for fixed harmonics cannot be extended to all microscopic states.

## Reproduction

Run python3 run.py with a C++17 compiler. The 376 unique propagations include longer-box checks. We use a box of length 512, signed spectra truncated at eight widths and the first zone boundary, a coarse time scan through 100 in steps of 0.2 and 44 ternary refinements. All peaks were interior with normalized intensity above 0.72. Repeating selected spectra and distances in a box of length 1024 changed peak times by less than $2.1\times10^{-7}$. The complete output includes all 160 clock-spectrum combinations, with fit and interval residuals. These are simulator cross-checks. They do not show that one fundamental rule generates light and matter or that observations in nature require such a lattice.
