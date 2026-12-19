# Measuring an unknown phase symbol

## Sender and receiver

The underlying wave, graph, moving packet, second residue harmonic and initial pilot are the same as in [the second-harmonic experiment](../../round60/harmonic/report.md). The writer has access to a moving pilot with a known phase at launch. At the chosen write time it transfers half the complex second harmonic of that pilot into the neutral field, on both time slices and only inside a prescribed sphere. At radius eight the sender rotates the transferred complex number through $k\pi/4$, where k is any integer from zero through seven. Four rotations and their opposite signs generate these eight settings. At radius six we use only the two opposite signs. Once the field has been set, the sender stops intervening.

The receiver has an independently measured neutral center and thus knows where to observe the wave. It also has the launch time and phase, the known graph and carrier model, and earlier **first-harmonic** stationary measurements. It gets no later moving pilot phase and no target second-mode rest record. It cannot use the chosen k, a phase fitted after writing or a velocity measured after writing. A separately reported assisted receiver uses the actual moving pilot for comparison.

## Independent forecast

We first recorded neutral centers through laboratory time 54 at all speeds and directions. The write times are 38 and 54. For each prediction, use only the 30 time units ending at that write. The Euclidean norm of the two fitted position slopes gives the speed. We then froze all forecasts before running the written trajectories.

For the phase reference, let f be the central neutral field in the older stationary record and let $\lambda_2=(5-\sqrt5)/2$. With tick $\tau=0.2$, integrate
$$
z_{i+1}=2z_i-z_{i-1}+\tau^2[-1.1-0.25\lambda_2+0.1\log f_i^2]z_i.
$$
The initial magnitude is 0.004. We use known initial phase zero and previous phase $-\tau\sqrt{1.3+0.25\lambda_2}$. This equation approximates a weak perturbation about the neutral field. It cannot know which symbol will be written.

Take the reference angular frequency from z over times 60–180, using the same interval as the preceding study. Compute the moving-to-rest frequency ratio with the [projected Gaussian dispersion](../../round58/dispersion/methods.md) and X-neighbor overlap $(3+\sqrt5)/8$. The receiver interpolates the complex sequence z at elapsed time **from launch** multiplied by that ratio. This preserves the initial phase. The definition assumes an approximate phase scaling even though the instantaneous frequency of this nonlinear oscillator varies. We also test a simple kinematic factor, the earlier first-harmonic overlap and an unscaled phase history.

The rate test retains the distinct, previously specified calibration for a truncated write. For the tag it multiplies the old positive first-harmonic written rest rate of that radius by the simulated second-to-first tangent frequency ratio. For the carrier it reads the old neutral history over the corresponding 120 units. Apply the projected frequency mapping to each. No symbol-specific rest record is used.

## Scoring

If u is the measured complex tag and r is the forecast phase reference, the raw angle is $\arg(u\overline r)$. We require $|u|\ge0.0002$ and $|r|\ge0.0004$. A failed magnitude check counts as an abstention and an incorrect decision. Every late tick means all 121 sampled times from 96 through 120 units after writing. The selected sparse readouts occur at +96, +108 and +120.

* **Binary sign.** The sign of the real projection must be correct for both k=0 and k=4. This tolerates an angular error of nearly a quarter turn.
* **Eight classes.** Round the raw angle to the nearest multiple of $\pi/4$. All eight settings must remain correct. The angular tolerance is only $\pi/8$.
* **Fine phase.** After prediction, subtract the programmed phase and take the circular difference. Require late angular RMS below 0.10 radians and maximum error no greater than 0.20 radians for every trace, with no abstention. No offset is fitted.
* **Clock rates.** Over all 120 units, both phase slopes must be within 0.1% of prediction and closer than the baseline stationary rates. Also require amplitude and phase-step validity and less than a quarter turn of accumulated tag deviation from the predicted reference by the end.

A [supplementary diagnostic](common.md) uses the true settings to remove the applied phase from each trace. Average the resulting eight unit phasors, and measure their residual angles relative to that mean. This distinguishes position of the alphabet as a whole from distortions among symbols. It requires all labeled records together and cannot be used for decoding an unknown input. A second diagnostic uses the measured zero setting as a reference and is similarly assisted.
