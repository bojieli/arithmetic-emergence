# Observing transport of phase directly

For the full-stencil evolution, drive, and three incoming waves see [R290](../../round290/late/methods.md). The prediction follows from the homogeneous displacement estimate in [R291](../../round291/drift/methods.md). The mean-force intervention is defined in [R292](../../round292/intervene/protocol.md). This experiment samples complex Fourier coefficients of the original waves themselves. No subtraction of total energies enters the score.

For one positive-frequency input let $r$ denote the ratio of predecessor to current Fourier amplitude at launch, and let $\theta$ denote its free phase advance per four-tick period. The free period matrix is real. The two eigenvectors on these consecutive slices are $(1,r)$ and $(1,\bar r)$, with eigenvalues $e^{-i\theta}$ and $e^{i\theta}$. For consecutive Fourier amplitudes $X,Y$ of this input, define

$$
Z(P)=\frac{Y-\bar rX}{r-\bar r}.
$$

This coordinate isolates the positive-frequency component in the free basis. For an interacting trajectory, it remains an observable relative to that fixed basis. The measured excess phase is

$$
\Psi(P)=-\arg\left(\frac{Z(P)}{Z(0)}e^{iP\theta}\right).
$$

The principal argument suffices if shifts stay within one turn centered at zero. The corresponding amplitude change is $|Z(P)/Z(0)|-1$. The combined shift adds the first phase twice and the other two once. Separately, divide the uniform Fourier coefficient by the tick-zero homogeneous profile and subtract its initial value to obtain displacement.

## Absolute predictions

For the primary amplitude, normal mean acceleration and endpoint $P_*=1642863$, the leading displacement calculation predicts excess phases of −0.03210158, −0.00034019 and −0.00015122 radians. The sum is −0.06469458 radian. The predicted displacement is $6.66599\times10^{-6}$. All four phases are proportional to $M a^2(P/P_*)^3$ where M scales the nonlinear mean acceleration and a multiplies the three launch amplitudes together. Displacement scales as $M a^2(P/P_*)^2$. In the coupling-null control the prediction is zero. The coupling-null run retains the sixth-order potential.

Each observable is read at 54 times including launch and the endpoint. The three scales, cumulative phase and mean displacement do not constitute independent samples. The sum is determined algebraically by the individual phases. Sign-flip comparisons and cancellation controls help test sensitivity to the selected input phase and to the assumed mechanism.

## Interpretation

The measured projection allows the oscillating amplitudes to change. This avoids turning amplitude drift into a nominal phase shift by measuring only one real quadrature. Residual contamination can still occur from changes of the basis produced by the evolving mean and nonlinear mixing with other modes. The frequency shift prediction treats the homogeneous displacement as slowly varying and neglects higher-order corrections. The diagnostic does not determine the accuracy of any signed-energy measurement below its own sensitivity threshold.
