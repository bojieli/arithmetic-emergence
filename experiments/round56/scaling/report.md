# The inward kick tracks a logarithmic gradient

Increasing source energy by a factor of 1,000 raised the outgoing transfer by factors of 981 to 1,009. The immediate force per unit probe intensity changed by factors of 0.907 to 1.169. **For infinitesimal probes the measured gradient of the geometric-mean amplitude predicts the entire initial kick.** A finite probe gives a different limit when the background becomes weak.

## Fixed-frequency experiment

Use the round 52 real wave with step 0.2, unit distance for the long links and 0.2 for the short links. X and W advance their coordinates. Y advances y and increments the internal residue z by x modulo five. Long links apply each operation five times. Denote the positive weighted graph Laplacian by L, with long link weight one and short link weight 0.25. Evolve
$$
\delta_t^2 U=-LU-U+0.2U\log|U|+J.
$$
The onsite logarithmic force is zero at zero. The drive J has 28 cycles per 80 time units. It is a Gaussian of width 0.45, 0.8 or 1.2 cut at radius 2, with a squared sine ramp over the first ten time units. Every case starts from zero and is driven through time 240. The incident field is independent of the internal residue.

Calibrate each width by doubling and bisection for stored energy targets 0.0001, 0.001, 0.01 and 0.1 at time 80. The diagnostic is
$$
E=\tfrac12[25\|U_n-U_{n-1}\|^2+U_n^T(I+L)U_{n-1}+\sum_i(V(U_n)+V(U_{n-1}))],
\quad V(u)=0.05u^2(1-\log u^2),
$$
with cell volume and all five internal entries included. This is the two-slice diagnostic of rounds 52 and 53. It is sensitive to ongoing work and discrete defects. Matching at time 80 does not guarantee later energy equality.

No nonmonotonicity appeared among sampled calibration amplitudes. Calibration on side 80 and production on side 200 gave maximum relative target error below $4.0\times10^{-6}$. Increasing the side to 280 for both endpoint energies at width 0.8 changed immediate forces by less than $2.2\times10^{-16}$ in absolute units. The twelve distinct width-energy combinations each used a separately evolved source.

## What the detector measures

Release probe packets at radii 8, 16, 24 and 32. They have a width-1.5 Gaussian envelope cut at radius four. Each packet includes one transverse cell profile $V_q(x)e^{2\pi i q z/5}$ for $q=0,1,2$. The profile is the lowest transverse eigenvector at the chosen harmonic, normalized to unit peak. The initial axial amplitude f is real in the reduced harmonic representation. The previous slice has a common quadrature phase chosen from the lattice dispersion. This gives zero initial axial momentum.

The tangent wave obeys $\delta_t^2v=-Lv-sv$ with $s=0.8-0.2\log|U|$. With the centered unit-distance W difference D and $I=\sum f_i^2$, define
$$
P_n=\tau^{-1}\Re\langle v_{n-1},Dv_n\rangle,\qquad
B(U)=\frac{P_1-P_0}{\tau I}.
$$
Positive B is outward. D commutes with L and is skew. These identities cancel all translationally invariant terms. Denoting the unit long link by a, one obtains
$$
B(U)=\frac{1}{2I}\sum_i f_i f_{i+a}(s_i-s_{i+a}).
$$

At each launch tick in time windows 120–160 and 200–240, the GPU computes the next wave step and differences the momentum. Separately accumulate $G_i=\exp\langle\log|U_i|\rangle_t$ over those times. The exact prediction is
$$
\overline B=\frac{0.1}{I}\sum_i f_i f_{i+a}\log(G_{i+a}/G_i).
$$
The maximum absolute discrepancy was $3.16\times10^{-16}$ over all settings. This equality is a check of the force mechanism using the full recorded field history. It is not an independent forecast from the source energy alone.

Replacing G with the RMS amplitude produced discrepancies reaching 42.3%, with absolute difference divided by the larger magnitude. A simple spherical wave $U\approx A\cos(kr-\omega t)/r$ gives the approximate scale $-0.1/r$ after phase averaging, neglecting overlap and finite-width corrections. In the late window, 135 of 144 width-energy-mode-distance combinations satisfied $|r\overline B+0.1|\le0.02$. This is not a universal inverse-distance law. The previously observed frequency dependence remains.

## Separating energy and profile

Multiplying the recorded incident field by a positive constant c adds a uniform term $-0.2\log c$ to s. A uniform term cannot change B. Direct evaluations at $c=0.1,1,10$ agreed within $4.07\times10^{-16}$. This is a counterfactual one-step control. The nonlinear wave law does not allow arbitrary rescaling of whole solutions at unchanged forcing.

For actual new launches, the late-window endpoint ratios across all widths, radii and modes were as follows.

- Raising stored energy from 0.0001 to 0.1 multiplied net outgoing energy transfer across detector cubes by 981 to 1,009.
- The immediate B ratios ranged from 0.907 to 1.169, with median 1.059.
- For releases every tenth tick allowed to evolve for two time units, the momentum change divided by elapsed time and initial frozen probe energy grew by factors of 1.347 to 1.801. The changing oscillator frequency and energy normalization matter over a finite interval.

At fixed calibrated energy, changing drive width altered B by up to 22.34%, with median 6.44% across combinations. The largest difference occurred for q=2 at radius 16 and energy 0.0001. The three B values there were −0.006067, −0.005490 and −0.004712. The control does not hold the whole later energy history fixed. It shows that a single calibration energy gives insufficient information to predict this detector.

## Finite probes and the order of limits

The log derivative diverges at U zero. A separate follow-up tested a symmetric finite perturbation of size e in the visible mode. Compute the full nonlinear update for local amplitudes $U\pm ef$. Subtract, divide by $2e$ and take the same initial kick. Only the nonlinear part survives in the momentum difference, giving
$$
B(U,e)=-\frac1I\sum_i(Df)_i
\frac{F(U_i+ef_i)-F(U_i-ef_i)}{2e},\qquad F(u)=0.2u\log|u|.
$$
For positive c,
$$
B(cU,e)=B(U,e/c).
$$
Indeed $F(cu)=cF(u)+0.2cu\log c$ and the extra term vanishes by $\langle Df,f\rangle=0$. Matched rescaling pairs in the follow-up agreed within $5.73\times10^{-16}$.

With the detector held fixed, sending c to zero gives zero kick by reflection symmetry of the free packet. When $|cU_i|\ll e|f_i|$ on its nonzero finite support, the first surviving correction is quadratic in $cU_i/e$. In contrast, sending e to zero first at nonzero sampled U retains the logarithmic gradient for every positive c. The two limits generally differ. This statement concerns the controlled rescaling experiment. It does not prescribe how a nonlinear source changes shape as its power decreases.

At width 0.8, radius 16 and energy 0.0001, the tangent value was −0.005700. Detector amplitudes 0.0001 and 0.01 gave −0.000654 and $-6.57\times10^{-8}$. At energy 0.1 the tangent result was −0.006209 and the same finite amplitudes gave −0.006248 and $-3.82\times10^{-5}$. Across the sampled sites the smallest detector strength $10^{-9}$ recovered the tangent value within 0.022%. The zero-background control was below $1.55\times10^{-19}$.

This is coherent wave refraction in a particular nonlinear model. The weak-probe answer depends on the operational limit. It does not establish a source-energy law for finite matter or gravity.

## Reproduction

The main and follow-up designs were recorded separately in `preregister.md` and `finite-plan.md` with SHA-256 files. Run `python3 run.py` to analyze the saved GPU traces. Local reanalysis was byte-identical. To repeat on the cloudml host use `sh launch.sh` and `sh finite.sh`. Both restrict CUDA to GPU 2 and compile in temporary directories. The finite script uses the calibrated amplitudes from the main run.
