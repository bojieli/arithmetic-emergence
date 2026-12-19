# Predicting energy, speed and clock rate from a local crossing

For prepared isolated Gaussian rotors, a winding measurement, a calibrated amplitude and a spatial phase difference suffice to estimate all three quantities. With detector separation one, three of 45 clean cases at the finest mesh have the wrong inferred direction. Halving the separation fixes these cases. A separate counterexample in the recover study shows why no such inference applies to arbitrary fields.

## Launch and independent targets

We use the one-harmonic moving clock reduction of round 21. Put $h=1/m$, $α=0.1$ and $C_r=1.3+4m^4\sin^2(πr/(12m^2))$. Write $A$ for the peak and $ω^2=C_r-α\log A^2$. Evolve

$$u_{tt}=Δ_hu-(C_r-α-α\log |u|^2)u.$$

Launch the axial Gaussian $A\exp[-αγ^2(x+4v)^2/2-iγωv(x+4v)]$ with velocity field given by its translating derivative plus $iγωu$. Here $γ=1/\sqrt{1-v^2}$. We choose the initial position so that the nominal crossing is at time four. The observer knows the sampling time. The peak need not arrive precisely then. Ordinary transverse profiles are fixed Gaussians. Harmonics 0, 1, −2, 3, 5 are tested separately at three amplitudes 0.5, 1, 1.5 and velocities −0.6, 0.2, 0.8. No interaction between harmonics is allowed in this test.

We compare local predictions to the charge-centroid speed and the phase rate at that moving centroid averaged over times four to eight, using the spatial phase correction from round 21. Targets for energy and charge are numerical integrals of the entire profile. Divide by the Gaussian volume $(π/α)^{3/2}$ and work per unit internal length. Use the gradient energy of the actual grid. No normalization or fitted parameter comes from the test records.

## Estimators

At time four, measure $P=|u(0)|$ and phase slope q as left minus right phase divided by detector separation. Take the principal angle before division. A separate phase difference over half a time unit at the origin gives temporal slope f. For a continuum traveling Gaussian, $f=γω$, $q=γvω$. The amplitude estimator uses

$$W^2=C_r-α\log P^2,\qquad G=\sqrt{1+q^2/W^2}.$$
$$v_{est}=q/(WG),\qquad R_{est}=W/G,\qquad E_{est}=P^2G(W^2+α/2),\qquad Q_{est}=P^2W.$$

Thus f is available as a check. A second method discards P, sets $W^2=f^2-q^2$ and estimates $P^2=\exp[(C_r-W^2)/α]$. A third replaces $q^2$ in this inversion by $4m^2\sin^2(q/(2m))$, retaining $q/f$ for speed as a diagnostic. This is a partial grid correction. It leaves the exponential sensitivity to errors in $W^2$.

## Tests

At m of 16 and separation one, the calibrated method's median absolute speed error is 0.00056. Its median relative rate and energy errors are 0.0372 and 0.0289 percent. But the maximum energy error is 21.06 percent. The three cases at r of 5 and speed 0.8 have phase differences past π. Halving detector separation, a follow-up after inspecting the errors, reduces worst energy error to 0.320 percent. That change doubles noise in the phase slope.

Independent phase errors and log-amplitude errors use the same Gaussian standard deviation. At 0.001, 40 repetitions of each trajectory at separation one give median relative energy errors of 8.15 percent from phase alone and 0.153 percent with measured amplitude. These compare methods assuming a known harmonic. In a separate check we sample the prepared internal character at twelve equally spaced positions and select the strongest discrete Fourier bin. All labels remain correct through noise of 0.01. Sampling at six positions instead aliases 3 with −3 and 5 with −1, leaving 60 percent correct. This is synthetic readout of the assigned single harmonic.

We also change the real launch velocity by ±0.15 times the initial field. This excites a changing envelope. Median energy error at the finest resolution without noise rises to 0.805 percent. A discrepancy above 0.02 in temporal slope flags 680 of 1,800 perturbed and 60 of 900 nominal readouts without noise. These counts repeat each exact record twenty times. The test does not reliably certify the profile.

## Reproduction

The RK4 time step is h/12. Repeating nominal runs at h/24 on the finest mesh changes the original sampled targets and local features by at most $1.56×10^{-7}$. Across the sweep relative energy drift stays below 0.000091. The JSON observation columns are m, r, nominal velocity, launch amplitude, inverse step fraction, measured peak, f, unit-baseline q, center speed, phase rate, energy, charge, short-baseline q, kick and relative energy drift. The summary gives median, 95th percentile and maximum errors for speed, rate, energy and charge in that order. Speed errors are absolute. The other three are relative.
