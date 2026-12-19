# Preparing equal-energy temporal quadratures

## System and launch

We retain the [R163 force laws, slab, source and matched probe](../../round163/flux/methods.md). Each geometry is simulated separately under one/four and full spatial coupling. No model forecast is fed into the dynamical update. The independent, joint and intensity-driven histories all have the same cadence and duration as in R163. Here a source may have zero action. Consequently source motion is never inferred by dividing by its net action. The transverse probe impulse and matched phase remain well-defined, since the probe is an independent positive-action state.

For fixed physical wave number q the spatial source profile is a tapered Gaussian in X times the lowest angular cell eigenvector, and a Gaussian times $e^{iqW'}$ in W. The time-zero and previous slices are that common spatial profile multiplied by coefficients d and p defined in the [protocol](protocol.md), then scaled together. The angle $\delta$ measures relative temporal phase between opposite temporal signs. The angle in the rotation control instead multiplies **both** slices by the same complex phase. These operations are physically distinct.

For a balanced temporal superposition and central previous-slice factor $\zeta$, the coefficients before a common rotation are

$$
d=\sqrt 2\cos(\delta/2)e^{i\delta/2},\qquad
p=\sqrt 2\,\mathrm{Re}(\zeta e^{-i\delta/2})e^{i\delta/2}.
$$

The signed action density at launch is proportional to $\mathrm{Im}(\bar d p)$ and vanishes pointwise. At $\delta=\pi$ the spatial displacement vanishes but its previous slice generally does not. The update can therefore emit an ordinary wave starting after the first tick. The solver constructs this initial zero explicitly.

## Independent energy matching

We use the free stroboscopic energy of the finite source with all spatial modes, following the [R163 spectral method](../../round163/flux/methods.md). The carrier eigenvector used at launch is common to the finite envelope. At each spectral eigenvalue $\lambda$ the appropriate ratio $\zeta_\lambda$ can differ from the carrier ratio $\zeta$. Divide out the spatial amplitude and separate temporal branches,

$$
u_{+,\lambda}=\frac{p-\bar\zeta_\lambda d}{\zeta_\lambda-\bar\zeta_\lambda},
\qquad u_{-,\lambda}=d-u_{+,\lambda}.
$$

Their squared moduli enter the positive free energy with a plus sign for both. The signed action uses their difference. Scale the field amplitude by $0.03\sqrt{E_0/E}$, where both energies are computed for unit overall amplitude and the reference is the positive temporal sign at q zero. The signed action is measured in the GPU run every tick for the isolated source and every 0.8 units for the joint source. We report source drift and the magnitude of residual balanced action relative to the resting positive source. This avoids unstable relative errors near zero.

## Fixed windows

The four-step transfer at the isolated free carrier has angle $\theta$. With $h=0.2/n$ the carrier period is $P=8\pi h/\theta$. It was calculated and saved in schedule.json before acquiring data. Each window uses the same period specific to q and n. The phase of the interaction and the probe velocity are absent from this definition. For tick sample $F_i$ held constant over $[ih,(i+1)h)$, window $m=0,1$ gives

$$
\bar F_m=\frac1P\sum_i F_i\,
\max\{0,\min[(m+1)P,(i+1)h]-\max[mP,ih]\}.
$$

The measured F values are the isolated source intensity integral N and the chosen spatial strength $J_D$, obtained by summing all of that law's bond energies. This is a finite-time average over a central free period. A finite packet has no single exact period.

## Scoring

With B the probe response predicted by the auxiliary wave driven by isolated intensity, use the common calibrated formula

$$
\widehat Y_Q=Y_0\frac{B/\bar N}{B_0/\bar N_0}\frac{Q}{Q_0}.
$$

Here 0 denotes the centered resting source at the same n, law and observable. Choose Q from free energy E, instantaneous $J_D(0)$, first-window $\bar J_D$ or magnitude of launch signed action. Repeat the energy and averaged predictions with second-window averages on both reference and test sources. As a separate check predict $B\bar J_D/\bar N$ without calibration, using the first window. This expression uses the same bond normalization as the microscopic force. A more complete microscopic forecast uses the measured isolated ordinary wave, the isolated probe and the [discrete first variation](../../round133/packet/free/methods.md). It needs neither a cycle estimate nor a gain. All these calculations have access to isolated histories, so none represents a prediction from scalar launch data alone.

The biased-mixture test uses only matched experiments at the same q and offset. First divide each measured response by its own launch amplitude squared. Denote the resulting responses for the two pure signs and balanced state at the same phase by $R_+,R_-,R_b$. The incoherent interpolation is $a^2 R_++b^2 R_-$. The coherent version adds $2ab[R_b-(R_++R_-)/2]$. Multiply by the biased case's own squared amplitude after interpolation. This last step matters because equal total energy does not imply equal amplitude. The coherent interpolation uses one extra measurement relative to the incoherent estimate.
