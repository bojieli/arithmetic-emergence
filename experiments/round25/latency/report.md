# Can one detector identify the generated sum harmonic?

One detector at a fixed internal site recovered the magnitude of the sum in 500 of 500 noisy trials after 16 time units, compared with 201 of 500 after four. This required 16 phase-controlled preparations per input pair and a calibrated spectrum. The fit allowed the free frequency and the forcing frequency to vary independently. Reflection makes the overall winding sign unobservable here.

## Preparation and observation

Use the invariant Gaussian subsystem of round 21, with 48 periodic sites, spacing 1/4, and

$$
\ddot u_j=16(u_{j+1}-2u_j+u_{j-1})+(0.1\log |u_j|^2-1.3)u_j .
$$

The unit neutral pump has angular frequency $Ω=\sqrt{1.3}$. Write $u_j=e^{iΩt}(1+z_j)$. Expanding the onsite force in this frame gives the linear term $0.1(z+\bar z)$ and quadratic term $0.1(z^2/2+z\bar z-\bar z^2/2)$. The linearized left side is $\ddot z+2iΩ\dot z-\Delta_h z$. For internal label k set

$$
K=64\sin^2(πk/48),\qquad ν_k^2=K+2.5-\sqrt{6.25+5.2K},\qquad
B_k=0.1/(K-ν_k^2+2Ων_k-0.1).
$$

These give the low-frequency branch by substituting $f_k+B_k\bar f_k$ with $f_k=\exp[i(2πkj/48+ν_k t+θ_k)]$ into the linear equation. Initialize z and its derivative from the sum of two such solutions with amplitude ε equal to 0.02 each. The unknown pair consists of distinct labels from one through five. Evolve the full nonlinear equation without further forcing.

Vary each launch phase independently in quarter turns. At site zero only, average the 16 complex records after multiplying by $\exp[-i(Ωt+θ_r+θ_s)]/ε^2$. Sample every 0.25 time units including both endpoints. This procedure removes the pump and linear responses. At quadratic order it retains the spatial sum r+s driven by the product of the two inputs at angular frequency $ν_r+ν_s$. Higher terms with the same phase indices modulo four can leak through.

The initially absent sum response must satisfy zero initial displacement and velocity. The driven solution generally includes homogeneous components. For example, inputs 1 and 4 drive at 1.2623 while the low free frequency of 5 is 1.6547. This distinction allows a temporal test. The model also permits other branches, omitted in our approximate two-line fit.

## Avoiding circular inference

For every window fit two complex exponentials by least squares. Try each of ten possible drive frequencies independently with each of seven free frequencies for labels three through nine. Select the smallest squared residual among all 70 fits. Count a detection only when the reduction from the best single line among all 17 exceeds $36σ^2$, where σ is the noise standard deviation per quadrature after phase averaging. This fixed cutoff is a diagnostic. Its false-alarm behavior was checked on synthetic single-drive signals of matched root mean square amplitude. It has no general significance guarantee.

With independent Gaussian noise of standard deviation 0.01 per processed quadrature, equivalent to 0.000016 on each raw reading, use 50 repeats for each of the ten simulated pairs. At four time units the unrestricted fit detected two lines 369 times and assigned the correct free label in 201 of those cases. At 16 and 120 units it detected and labeled all 500 trials correctly in each window. Lowering processed noise to 0.0025 gave 405, 500 and 500 correct detections. No single-drive control crossed the threshold in any of the six noisy settings. The repeats quantify readout variability around ten fixed trajectories.

A fit restricted to the ten expected drive and sum combinations assigned the expected label in all 500 single-drive controls at time 16 when used without a detection threshold. A correct label alone can reflect recognition of the inputs. A simpler scan for the strongest free-frequency projection on noiseless nonlinear traces got one of ten, seven of ten and ten of ten correct across the three windows.

## Limits and verification

A simultaneous sign reversal reflects the lattice about site zero and leaves every local reading unchanged. For the 1 and 4 example the relative trace difference was $3.04\times10^{-11}$. The free frequency is consistent with the sum label under the assumed dispersion. A single site cannot establish spatial propagation, exclude arbitrary multifrequency drives or identify a signed winding. External spatial motion is frozen by the Gaussian reduction.

Run python3 run.py with a C++17 compiler. The solver uses fourth-order symmetric composition with step 1/32. For 1 and 4, halving the step changed the normalized record by 0.0523% in relative Euclidean norm. Halving both input amplitudes changed it by 0.261%. A clean repeat reproduced results.json byte for byte. The unrestricted_detected_correct_sum column is the primary endpoint. A zero-noise row uses zero threshold and serves only as a fit diagnostic.
