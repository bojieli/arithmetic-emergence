# Selecting a sum without supplying its index

We use the exact Gaussian subsystem of the nonlinear logarithmic clock. The pulse is stationary in three ordinary dimensions. Only the internal field evolves. With N sites around a circle of length 12, the complex field obeys

$$\ddot u=Δ_h u-1.3u+αu\log |u|^2,$$

where h is 12/N and α is 0.1. Initialize $u=1+ε(e^{iφ}e_a+e^{iψ}e_b)$ with $e_a(j)=\exp(2πiaj/N)$. Each component starts with velocity i times its amplitude times $\sqrt{1.3+4\sin^2(πa/N)/h^2}$ for its own label. This is a preparation choice. Leapfrog starts with a second-order Taylor step of size 1/64 in the main run.

## Readout

The preparer selects all 36 unordered pairs with repetition from one through eight. For every pair run the Cartesian product of three equally spaced values for each input phase. At each of four times, take each complex spatial Fourier coefficient from 1 through 16 and average over launches weighted by $\exp[-i(φ+ψ)]$. Report the index with largest magnitude. The selector never receives the candidate pair or their sum. This procedure filters for the joint phase signature. Terms whose phase orders differ by multiples of three can also pass. Changing to four phase steps per input checks for some aliases.

For small z the source contains
$$
(1+z)\log|1+z|^2=z+\bar z+z^2/2+|z|^2-\bar z^2/2+O(|z|^3).
$$
The selected term in $z^2/2$ is $ε^2 e^{i(φ+ψ)}e_{a+b}$. The acceleration therefore predicts an early signal of order $α ε^2t^2/2$. The time evolution also affects this estimate. No product is inserted numerically into the field law.

## Controls

At N of 96, ε of 0.1 and time two, every sum wins after phase cycling. A largest-line detector on the single unfiltered first launch gives none. Doubling temporal resolution, doubling both resolutions, and using four phase steps preserve all 36 classifications. The weakest signal changes from 0.000119 to 0.000107 with combined refinement. Labels are more robust than amplitudes. Removing either the neutral reference or the nonlinearity leaves only numerical noise in this channel. The selector still outputs an index on a null record. The peak amplitude must also be inspected.

At time two, adding independent Gaussian noise of standard deviation 0.0001 per quadrature of each normalized Fourier coefficient per launch gave 3,536 correct responses in 3,600 trials. At 0.001 this fell to 419. We use the exact distribution of the averaged noise, with standard deviation divided by three. The single-setting control gets equivalent averaging precision. These are simulated repeated readouts of 36 preparations. The pulse has no spatial transport and detectors have access to the entire internal field.
