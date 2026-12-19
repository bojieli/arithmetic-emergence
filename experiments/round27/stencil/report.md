# A second numerical test of the continuum resonance

The earlier 1,4,2 chain was tuned on one specific lattice. Here we freeze two physical circumferences using the continuum resonance calculation for a different triple. We compare spatial finite differences against the separate spectral study. The two tests share the continuum parameters.

## What is held fixed

Use a rotating background on two periodic coordinates with axial fundamental q of 0.8651534144943511 and internal fundamental h of 0.6295882304218697. Launch (internal, axial) labels (1,1), (3,−1), (2,3) with amplitudes 0.03 and their lower-branch partners. The proposed path is (4,0) followed by (6,3). The observable is the modulus of the spatial Fourier coefficient (6,3) at time 640. Controls suppress both signs of (4,0) continuously in the acceleration. There is no intervention in the baseline run.

Keep the logarithmic field equation and fourth-order time integration of the chain study. For a grid pitch a approximate a second derivative by the sum over j from 1 to R of $w_j(f_{i+j}+f_{i-j}-2f_i)/a^2$, where

$$w_j=2(-1)^{j+1}(R!)^2/[j^2(R-j)!(R+j)!].$$

Use the actual stencil symbols for the launch eigenvectors and the corresponding quadratic energy. R of two gives fourth-order spatial accuracy. R of four gives eighth-order spatial accuracy. These are approximations of a continuum equation and need not be positive individual hopping rates.

## Results

At 16 by 32 sites the fourth-order baseline amplitude is 0.00015610. Switching to eighth order gives 0.00109698. With eighth order at 24 by 48 and 32 by 64 sites it reaches 0.00113019 and 0.00113158. The corresponding blocked amplitudes on these two finest meshes are 0.00018455 and 0.00018466. Thus the suppression persists as the spatial approximation improves, with a residual around 16.3 percent of the amplitude. The effective propagation of a distinct output particle is untested here.

Time steps are 1/48 for the first two meshes and 1/64 for the finest. All sampled relative energy drifts were below $4×10^{-10}$ and relative charge drifts below $6×10^{-15}$. Configuration order is axial size, internal size, q, h, steps per unit time, blocked harmonic, input amplitude, omitted harmonic and stencil radius. Trace order is time, intermediate magnitude, final magnitude, energy, charge and mean squared field. A finite set of meshes cannot prove convergence at infinite times.
