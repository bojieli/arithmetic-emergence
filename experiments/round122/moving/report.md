# Can a charged packet move in all three directions?

Yes, in the linearized 25-residue model. At ε = 1/64, finite packets in harmonics 1, 2 and 5 moved at 0.99276 to 0.99803 times the neutral long-wavelength speed. The tests included both transverse axes, the untwisted axis and the body diagonal. Harmonic 5 had about half the inertial mass of harmonic 1 while approaching the same limiting speed.

This calculation extends the [axial clock study](../../round120/clock25/report.md) to packets localized in all three spatial coordinates. It tests the charged tangent equation on the checkerboard. At zero background deviation, the extra edge potential starts at cubic order and contributes no linear force. Finite-amplitude binding, feedback on the mean and the earliest possible signal remain separate questions.

## How the tensor is measured

Use spatial and temporal step $h=0.2ε$ in reported units. Strides one and five have weights $K=0.20890894205034952ε^2$ and $J=1+0.20890894205034952-K$. Let $q=h p$ for physical momentum p. With x-cell index i and internal harmonic r, the transverse matrix has diagonal

$$
\sum_{s=1,5}w_s [4-2\cos(sq_y+2πsri/25)]
$$

and hopping elements $-w_s\exp(±isq_x)$ to cells $i±s$, where $w_1=K$ and $w_5=J$. Use the smallest eigenvalue and add the axial contribution $4K\sin^2(q_w/2)+4J\sin^2(5q_w/2)$. The exact cell period is 25 for harmonics coprime to 25 and five for harmonics 5 and 10. Both long and short hops retain their counter phases.

For eigenvalue λ, define $x=2+0.04(f'(A)-λ)$, $y=2+0.04(f'(B)-λ)$, with $f'(u)=-0.8+0.2\log|u|$, A = 84.79318771573914 and B = 35.209983648649875. The four-tick transfer matrix gives the positive low frequency Ω by

$$
\cos(4hΩ)=\frac{(xy-2)^2-(x-y)^2}{2}-1.
$$

Compute the neutral speed c independently from the slope of this formula at zero momentum in the untwisted neutral sector. Define the dimensionless tensor $D_{ij}=\partial_i\partial_j Ω^2/(2c^2)$ at zero momentum. The inverse inertial mass tensor is $c^2D/Ω(0)$ there. The diagonal masses below use the reciprocals of its diagonal entries since the mixed entries vanish by symmetry.

Use physical momentum differences 0.04, 0.02 and 0.01 and fourth-order extrapolation from each adjacent pair. Across all twelve nonconjugate charged harmonics, the largest diagonal deviations from one at successive scales were 0.0000870, 0.0000218, 0.00000548 and 0.00000128. The mixed entries were below $2.2\times10^{-10}$. The largest change between extrapolations was $1.35\times10^{-7}$ at the finest scale. The finest digits are sensitive to numerical cancellation.

| Harmonic | ε | X mass | Y mass | W mass |
|---|---:|---:|---:|---:|
| 1 | 1/8 | 0.757433 | 0.757433 | 0.757331 |
| 2 | 1/8 | 0.757875 | 0.757875 | 0.757791 |
| 5 | 1/8 | 0.385396 | 0.385396 | 0.385362 |
| 1 | 1/64 | 0.756178 | 0.756178 | 0.756177 |
| 2 | 1/64 | 0.756185 | 0.756185 | 0.756184 |
| 5 | 1/64 | 0.384386 | 0.384386 | 0.384385 |

The mechanism is explicit. A square of fifth hops shifts the counter by 25, so the long bonds commute in every representation. On the soft subspace the leading long-bond dispersion is quadratic with equal coefficients along X, Y and W. For primitive r, the short hops contribute a transverse floor of $4K+O(K^2)$, as in round 120. For r = 5 they act as the five-site magnetic matrix with a smaller minimum. The mass splitting therefore survives in the scaled limit despite the common leading gradient coefficient.

## Propagating a finite packet

In a periodic box of side 200, sum a Gaussian spectrum of width parameter 18 with weight $\exp[-18^2|p-p_0|^2/2]$. The main calculations use 23 modes per direction, centered on the nearest Fourier bin. Give each mode its own normalized transverse ground eigenvector and positive-frequency time history. Real fields are obtained by pairing conjugate harmonics. Counter-summed intensities then agree with the complex envelope intensities up to a constant.

Observe the packet every eight time units through time 48. These times contain integer numbers of four-tick periods. Multiplying each mode by its exact Floquet phase therefore evolves the full linear packet at these samples. For a direction j, let Δ be one momentum bin along that direction, a the mode coefficient and u the transverse eigenvector. Compute the first circular intensity moment by summing

$$
a_p\bar a_{p+Δ}\langle u_{p+Δ},u_p\rangle\exp[i(Ω_{p+Δ}-Ω_p)t]
$$

and dividing by total spectral weight. This identity follows from Fourier orthogonality. The occupied support lies inside one cell zone, with no aliases separated by a reciprocal cell vector. The angle divided by the momentum spacing gives the center. Its displacement over 48 time units, projected along launch direction and divided by c, gives the reported speed. No group velocity is fed into the propagation.

One set of launches uses the momentum predicted for 0.68c from each rest frequency. At the finest resolution those finite packets moved at 0.67847–0.67848c for harmonics 1 and 2 and 0.67417–0.67422c for harmonic 5. Finite momentum spread matters more for the lighter branch.

A second family uses $|p_0|=1/\sqrt ε$. Momentum grows compared with the finite rest mass while lattice wavenumber $h|p_0|$ tends to zero. This tests whether the limiting cone can be approached by actual wave packets. The entries below give speeds divided by c.

| Harmonic | ε | X | Y | W | Body diagonal |
|---|---:|---:|---:|---:|---:|
| 1 | 1/8 | 0.94452 | 0.94452 | 0.94462 | 0.95479 |
| 2 | 1/8 | 0.94451 | 0.94451 | 0.94457 | 0.95475 |
| 5 | 1/8 | 0.97397 | 0.97397 | 0.97402 | 0.98433 |
| 1 | 1/64 | 0.99276 | 0.99276 | 0.99276 | 0.99406 |
| 2 | 1/64 | 0.99276 | 0.99276 | 0.99276 | 0.99406 |
| 5 | 1/64 | 0.99673 | 0.99673 | 0.99673 | 0.99803 |

Across all launches the largest transverse speed relative to the intended direction was below 0.000064c. Circular spread, computed as the square root of minus twice the logarithm of the moment magnitude divided by momentum spacing, remained below 13.22 units per axis. The largest center increment was 8.77 units, well below the half-box ambiguity.

## Verification and limits

For harmonic 1 launched along X at ε = 1/8 in the growing-momentum family, a direct real-space marginal intensity sum differed from the Fourier moment by $2.1\times10^{-14}$. Iterating the scalar recurrence tick by tick in that case agreed with the final modal phases within $5.7\times10^{-13}$. Eight additional runs with 29 bins per axis gave unchanged speeds at output precision. The largest sampled transverse eigenpair residual was below $3.2\times10^{-13}$.

The largest within-period modal amplitude factor was below 1.004. Normalizing the absolute spectral amplitudes to sum to 0.001 bounds the linear field perturbation by 0.001004 throughout the sampled evolution and all intervening ticks. This fits inside the unit affine interval. It does not eliminate nonlinear generation of a neutral field at finite amplitude. Access to the limiting speed here requires prepared low-band superpositions. It does not imply that generic launches select this sector or that every signal travels at c.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The calculation requires a C++17 compiler. A clean repeat reproduced results.json byte for byte. In that file m is reciprocal ε, axis 0–3 means X, Y, W and the body diagonal, kind 0 is the 0.68c design and kind 1 is growing momentum. Tensor entries are ordered XX, YY, WW, XY, YW, WX.
