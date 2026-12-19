# One source, five traveling probes

A localized disturbance shifts phase and moves a passing beam sideways. A common change of clock rate calibrated from the spatially uniform derivative overestimates the phase shift for all five probes in the main experiment. A spatially varying restoring force predicts their waveforms. A conformal change in dispersion can reproduce that same calculation exactly. The measurement therefore fails to identify a unique geometric origin.

## Design recorded before the runs

The original plan and separate follow-up plans have local SHA-256 records. These are local analysis plans, without independent timestamping. The original graph uses periodic base coordinates x,y,w and a hidden cycle z of length five. X and W advance their coordinates. Y advances y and adds x to z. Use both directions of each edge. The real update is
$$
U_{n+1}=2U_n-U_{n-1}+\tau^2(\Delta_G U_n-U_n+0.1U_n\log U_n^2).
$$
The original time step is 0.2 and all edge lengths are one. In axial refinement only, W differences are divided by $h^2$. Prepare $U_{-1}=0.5$ and $U_0=0.5+a\exp(-R^2/8)$ for $R\le6$ with zero excess outside. Here R measures distance to $(b,0,0)$. The nominal $a=0.06$, and offsets are 0 and ±2. The background has no z dependence. The uniform reference omits the excess.

The nominal excess energy diagnostic is 20.46968464. In modified grids solve for a by matching
$$
\frac{5h}{2}\sum_{x,y,w}\left[(U_0-0.5)^2/\tau^2+0.5(U_0-0.5)+V(U_0)-V(0.5)\right],
\quad V(u)=0.05u^2(1-\log u^2).
$$
This follows from the two-slice diagnostic with constant old slice. It matches the initial excess only. Changing time step also changes the details of the initial velocity and the discrete rule.

## Calibration and held-out predictions

The uniform one-step derivative gives the restoring coefficient $s=0.8-0.1\log U^2$ at each site and time, computed analytically. Call its reference counterpart r and define $N^2=s/r$. All forecasts take the background history as input. No traveling-wave data are fitted. In the original system the infinitesimal wave obeys the exact equation $\delta_t^2 v=\Delta_Gv-sv$. This is the additive forecast and the simulated tangent response. Its agreement with itself is an identity. We checked the response separately using centered finite differences of the full real update.

The five traveling beams start with transverse amplitude $\exp[-(x^2+y^2)/32]$, longitudinal envelope $\exp[-(w+4)^2/12.5]$ and phase $k(w+4)$. Three use $k=0.6,1,1.4$ with no internal variation. Two use $k=0.9,1.3$ with factor $V_1(x)e^{2\pi iz/5}$, where $V_1$ is the lowest transverse band profile of period five, normalized to unit peak. Denote that transverse gap by $K=1.03355201086$, or zero for the visible sector. The previous slice multiplies the beam by $e^{i\phi}$ where $4\sin^2(\phi/2)/\tau^2=r_0+K+4\sin^2(kh/2)/h^2$. Complex waves encode two real quadratures. Each probe is infinitesimal and leaves the same source history unchanged.

Because the source is independent of z the sector reduction is exact. In harmonic q the Y hops acquire phases $e^{\pm2\pi iqx/5}$. The hidden probe needs a detector sensitive to this phase.

- Fixed spatial lengths with a common lapse predict acceleration $N^2\Delta_Gv-sv$.
- Equal rescaling of time and lengths with a fixed internal gap predicts $\Delta_Gv-[s+(N^2-1)K]v$.
- If K is spatial momentum under equal rescaling, the predicted acceleration is exactly $\Delta_G v-sv$. Dispersion alone cannot distinguish this choice from the additive model.

## Phase, delay and lateral response

On the plane W=4, collect the complex projection onto the initial transverse profile, intensity, and its first x moment. Phase is the argument of the complex waveform overlap with the source-free reference. Delay and lateral displacement are shifts in the time and x centroids weighted by intensity over the observation window. Relative waveform error uses the complex projection norm. The main comparison uses b=2, base side 240 and time 20.

For the visible $k=1$ packet, the phase shift was +0.03976 radians versus +0.07730 under the pure lapse forecast. The time centroid moved by −0.02117 versus +0.02866. Lateral displacement was +0.06394 versus +0.12628. Across the five ordered momenta the pure lapse waveform errors were 3.47%, 4.80%, 6.59%, 9.07% and 10.41%. The fixed internal gap forecast gave 4.91% and 4.34% errors for the two hidden patterns.

The visible $k=1$ centroid shift is +0.00427 at time 12, +0.01372 at 16 and −0.02117 at 20. This rules out interpreting its value as an invariant delay. Mirroring the source reverses lateral displacement and centering it reduces that displacement to numerical noise.

## Finite volume and refinement

Base side 240 contains the source and its entire 100-step disturbance without crossing a periodic boundary. The incident Gaussian has noncompact tails. Across all three windows, side 60 agreed with side 240 in phase, time and displacement within $9\times10^{-14}$ in model units. Side 40 differed by up to $2.33\times10^{-7}$.

Time convergence is nonmonotone. At fixed unit spacing the visible $k=1$ phase shifts for time steps 0.2, 0.1, 0.05, 0.025, 0.0125 and 0.00625 were 0.03976, 0.07544, 0.06374, 0.06992, 0.07015 and 0.07108. The local log derivative is singular at zero. The standard grid is quantitatively coarse, and these values do not justify a precise continuum extrapolation. At step 0.025 and W spacings 1, 0.5, 0.25 and 0.125 the same phase shifts were 0.06992, 0.06000, 0.05819 and 0.05774. The hidden $k=0.9$ time centroid shift changed sign during this refinement. This family keeps the transverse grid fixed.

## Follow-up checks

**Independent nonlinear calculation.** A CPU calculation on side 20 evolves all five hidden entries, applying both signs of each real quadrature without harmonic reduction. At amplitude $10^{-7}$ the relative projection discrepancies against the GPU tangents were below $8.2\times10^{-8}$ for all probes. Smaller perturbations increase subtraction error.

**Weak sources and scalar actions.** The nominal inferred lapse spans 0.845 to 1.461, so a weak perturbation requires smaller launches. Additional runs varied signed launch strength and included zero. Two further equations used a minimally coupled scalar action, discretizing
$$
\partial_t[(A^3/N)\partial_tv]=\operatorname{div}(NA\nabla v)-NA^3r v
$$
with arithmetic averages of time and link coefficients, for $A=1$ or $A=N$. The inferred N was unchanged. At $a=6\times10^{-6}$, $|N-1|<6.4\times10^{-5}$. For hidden $k=0.9$ the waveform change relative to no source was $1.906\times10^{-5}$. Error relative to the whole waveform was $2.421\times10^{-5}$ for the pure lapse dispersion and $2.176\times10^{-5}$ and $2.189\times10^{-5}$ for the two actions. Both source signs gave nearly identical error-to-signal ratios. These tests specify field normalization, initial data and coupling. Other curvature couplings or field redefinitions are outside their scope.

**Transverse momentum.** On side 80, visible modes allow the centered derivative $D_i$ to commute with the free Laplacian. Define $P_i(n)=\Re\sum v_{n-1}^*D_i v_n/\tau$. The exact change is
$$
P_i(n+1)-P_i(n)=\frac{\tau}{2}\sum_j(s_j-s_{j+i})\Re(v_j^*v_{j+i}).
$$
Direct momentum and local force sums agreed within $1.22\times10^{-12}$ per step. At time 20 the ratios $P_X/P_W$ for b=2 were 0.02916, 0.01215 and 0.00829 for the three visible momenta. Reflection reversed their signs. The source-free and centered cases gave zero transverse change to numerical precision. This establishes finite-time momentum transfer, with no asymptotic ray-angle claim.

## Reproduction

Run `python3 run.py` for the stored traces and assertions. Two analyses produced identical JSON. To regenerate the GPU traces on the assigned cloudml host, run `sh launch.sh`, `sh fine.sh`, `sh small.sh`, `sh weak.sh`, and `sh direction.sh`. Each uses only GPU index 2, builds in a unique temporary directory, and replaces its own local trace. The follow-up scripts generate their CUDA source from `metric.cu`. For the independent CPU trace run `c++ -std=c++17 -O3 -ffp-contract=off validate.cpp -o validate && ./validate >check.txt`. Then rerun the analysis.
