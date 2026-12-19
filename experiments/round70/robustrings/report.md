# Arithmetic gates and neutral clocks under one fixed wave law

**At constant κ=1/1024 the moving field passed all seven axial and five diagonal product tests with no bond switching.** The nominal local clock failed its full-time phase bound in four axial and one diagonal trial. At κ=.25 the product failed even under all-site routing. An independent gain analysis identifies an exactly solvable instability interval in a reduced oscillator.

## Comparison and controls

The [protocol](preregister.md) specifies every group before running this sweep. Use a real field with velocity on a periodic 150³ grid carrying 125 internal counter states per visible site. Each microscopic right edge $T_j$ shifts visible coordinates by $e_j$ and the counter by $3x×e_j$ modulo five. Let $L$ denote the sum of paired right differences and $L_5$ the corresponding pure stride-five differences. In all 108 experiments the force between routing layers is exactly

$$L_5 u+κ L u+u(-1+.1\log\max(u^2,10^{-100})).$$

The time integrator is velocity Verlet, with tick .2 and microscopic spacing .2. The parameter κ remains spatially constant and time independent. The zero-weight case disconnects residue classes and is a singular control. The default launch uses the entire [R68](../../round68/compact/report.md) initial state including the velocity prepared with κ=.25. A secondary matched launch uses $c^2=1+.04κ$ and tag frequency squared $1.3+κλ$ with λ the ground energy of the period-five magnetic cell. It also uses the tested κ in the initial velocity correction. These preparations test a coupled nonlinear initial value problem in a finite box.

The compact controller is the one-field nested circuit of R68 with 36-cell core half-width. A global control removes the exterior returns and uses the corresponding original one-edge layers at all sites. The controller externally supplies three rectangle sequences, one for each plane. Directed powers begin every three units from t=10 through t=43 with up to ten synchronous sends separated by one full tick. The final ideal signal is the registered pilot translated by $-ab(1,1,1)$ in the internal coordinates. Layer timings do not depend on a result. Global and compact routing both retain the full evolving force between layers. These are fixed-law **externally routed** systems. The Hamiltonian can jump on routing and the energy of a physical controller is not simulated.

## Why the effect of κ can be isolated

Let $P_i$ be the cumulative product of routing layers before the next free tick. In the corresponding moving coordinates the spatial operator becomes $P_i^{-1}(L_5+κL)P_i$. The onsite force commutes with every permutation. All global layers commute with $L_5$ by five-periodicity. The completed powers are left translations, which commute with both right stencils. Intermediate layers generally fail to commute with L. For the global system, the difference from free evolution at any intermediate step is therefore driven by

$$κ (P_i^{-1}LP_i-L).$$

At κ=0 global routing gives an exact reference at every step in the moving coordinates. For sufficiently small κ, over a fixed finite number of steps the discrepancy is $O(κ)$. Indeed each one-step force difference on a bounded neighborhood is bounded by a constant times κ, and the clipped onsite map is locally Lipschitz. Composing finitely many updates gives the estimate by induction. The constant can grow rapidly with time. It gives no upper threshold for this finite experiment. Compact completion introduces a second defect from the conjugation of $L_5$ at the exterior. This defect already exists at κ=0. The global and local controls are needed to separate the effects.

## Measurements

At t=60 the unchanged R68 receiver subtracts internal means in the moving radius-six aperture. For pilot and signal in phase space it uses real correlation C and the negative sign of the antisymmetric pairing J for signed product. The alternative receiver uses correlation with a pilot shifted by minus one. Both require registered internal observations. The pilot never receives the arithmetic commands. As a detector control, each pilot's measured autocorrelation and self-pairing at central lags one and two also synthesize the five ideal translations exactly via even and odd symmetry. This asks whether an exact translated state at this gain and time would decode correctly.

A strong gate passes the temporal decoder, retains over half of instantaneous and over one quarter of launch tag power in the aperture on each arm, has unwrapped tag centroid error ≤2.1 on both arms, relative tag norm error <.1 to the ideal shifted pilot and sampled relative energy budget residual <.01. Motion uses the prescribed displacement 21. Signed routing energy jumps are subtracted from the budget. Gross work sums the magnitudes of individual jumps, normalized to launch energy. The [replay](run.py) checks zero intervention on all bond weights.

### Gain, rotation and shape

For diagnostics only, align the signal with the correct internal translation. Write the pilot and aligned signal as complex phase-space vectors $U=u+ip,V=v+iw$. Define $r=\|V\|/\|U\|$ and $ρe^{iθ}=\langle U,V\rangle/(\|U\|\|V\|)$ with complex conjugation on U. Then

$$\frac{\|V-U\|^2}{\|U\|^2}
=(1-r)^2+2rρ(1-\cos θ)+2r(1-ρ).$$

The three terms are the squared contributions from gain, a common phase-plane rotation and remaining shape distortion. Normalizing away gain and applying the best single rotation leaves error $\sqrt{2-2ρ}$. This is an oracle diagnostic involving the true shift. It cannot improve the measured score. A common rotation in $(u,p)$ also need not correspond to a time translation of a nonlinear wave. The gain r is relative aperture amplitude. Reference tag gain below is a different observable, the ratio of final to launch total tag **power**.

### The separate neutral clock

Use internal means of $u-i p/\sqrt{1.3}$ in a ball of radius 1.2 following nominal displacement $vt$ at v=.35, with weights $(1-d^2/1.44)^2$ inside. Sample every .4 through t=60 and unwrap each adjacent phase step. Both arms must have each phase increment strictly between zero and π/2 and radius always above one quarter of its initial value. The primary lock further requires maximum absolute phase discrepancy below .15 radians. The clock is an operational phase readout. Sampling does not prove monotonicity between observations or relativistic clock behavior.

After the first limiting trials showed mid-gate excursions, I added a separately marked **post** diagnostic. It retains the increment and radius requirements throughout and checks .15-radian phase agreement only from t=46 onward, after every command has closed. It is combined with the original strong gate. It does not override the frozen score.

### Intermediate displacement as a phase control

An exploratory control compares the nominal clock lag to a prediction from the visible translations, using only completed powers. There are 30 sample instants during the idle ticks between completed powers and the next slot over each trial. Suppose a broad translated packet has local phase dominated by $\gamma(t-vq/c^2)$ along the launch direction. A signal displacement $\Delta x$ projected onto this direction changes q to $q-\Delta x$ at the same detector. The phase rate at the nominal center is the rest frequency divided by γ. The predicted signal-minus-pilot phase difference is therefore

$$\Delta\phi\simeq \omega_{\rm pilot}\,v\,\Delta x/(c^2-v^2).$$

[geometry.py](geometry.py) uses only the measured pilot frequency, the launch parameters and the commanded cumulative visible displacement. No phase coefficient is fitted to signal data. This is an explanatory test of a sampling effect. It uses known commands and is excluded from the registered product decoder and clock score. During a partial layer the local motion is generally not a pure translation.

## Measured outcomes

The first table counts successes, with **Both** for the primary combined gate and clock criterion. **Post** is the exploratory combined gate and post-command phase criterion. Ref gain is the pilot's global tag power ratio. The labels X and D denote axial and body diagonal motion. Tuned uses the matched launch and global uses the frozen launch. Only the frozen X groups form the primary weight sweep.

Axis, launch or routing, κ | N | Temporal | Pilot | Move | Gate | Local clock | Both | Post | Worst error | Peak lag | Post lag | Ref gain | Ref speed
---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:
X frozen 0 | 7 | 7 | 7 | 7 | 7 | 3 | 3 | 7 | 0.0786 | 0.2045 | 0.03514 | 13.66 | 0.3304
X frozen 1/4096 | 7 | 7 | 7 | 7 | 7 | 3 | 3 | 7 | 0.07922 | 0.2044 | 0.03522 | 13.79 | 0.3304
X frozen 1/1024 | 7 | 7 | 7 | 7 | 7 | 3 | 3 | 7 | 0.08254 | 0.2042 | 0.03547 | 14.19 | 0.3303
X frozen 1/256 | 7 | 7 | 7 | 7 | 5 | 3 | 3 | 5 | 0.1098 | 0.2032 | 0.03644 | 15.85 | 0.3299
X frozen 1/64 | 7 | 6 | 7 | 7 | 0 | 3 | 0 | 0 | 0.224 | 0.1996 | 0.04023 | 23.51 | 0.3286
X frozen 1/16 | 7 | 4 | 7 | 7 | 0 | 3 | 0 | 0 | 0.3 | 0.2096 | 0.05476 | 58.6 | 0.3269
X frozen 1/8 | 7 | 2 | 2 | 7 | 0 | 3 | 0 | 0 | 1.112 | 0.2229 | 0.07402 | 58.14 | 0.3284
X frozen 1/4 | 7 | 0 | 0 | 7 | 0 | 3 | 0 | 0 | 2.042 | 0.2479 | 0.1087 | 1.082 | 0.3306
D frozen 1/1024 | 5 | 5 | 5 | 5 | 5 | 4 | 4 | 5 | 0.07798 | 0.1638 | 0.01835 | 14.05 | 0.3391
D frozen 1/256 | 5 | 5 | 5 | 5 | 3 | 4 | 3 | 3 | 0.1035 | 0.164 | 0.01938 | 15.71 | 0.3387
D frozen 1/64 | 5 | 4 | 5 | 5 | 0 | 4 | 0 | 0 | 0.2118 | 0.1647 | 0.02343 | 23.35 | 0.3373
X global 0 | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 4 | 0 | 0.2012 | 2.842e-14 | 13.66 | 0.3304
X global 1/1024 | 4 | 4 | 4 | 4 | 4 | 0 | 0 | 4 | 0.01968 | 0.201 | 0.0003689 | 14.19 | 0.3303
X global 1/64 | 4 | 3 | 4 | 4 | 0 | 0 | 0 | 0 | 0.2166 | 0.1984 | 0.005821 | 23.51 | 0.3286
X global 1/4 | 4 | 0 | 0 | 4 | 0 | 1 | 0 | 0 | 2.049 | 0.2467 | 0.07805 | 1.082 | 0.3306
X tuned 1/1024 | 7 | 7 | 7 | 7 | 7 | 3 | 3 | 7 | 0.08193 | 0.2056 | 0.03619 | 14.49 | 0.3311
X tuned 1/256 | 7 | 7 | 7 | 7 | 4 | 3 | 3 | 4 | 0.1096 | 0.2047 | 0.03715 | 16.21 | 0.3309
X tuned 1/64 | 7 | 6 | 7 | 7 | 0 | 3 | 0 | 0 | 0.2255 | 0.2009 | 0.04087 | 24.04 | 0.3302

### Decomposition and ideal operation controls

Axis, launch or routing, κ | Ideal temporal /5 | Min gain | Max gain | Gain RMS | Rotation RMS | Shape RMS | Corrected max | Gross work % | Residual %
---|---:|---:|---:|---:|---:|---:|---:|---:|---:
X frozen 0 | 5 | 0.9984 | 1.003 | 0.002342 | 0.01004 | 0.06759 | 0.07718 | 0.3233 | 0.2366
X frozen 1/4096 | 5 | 1 | 1.007 | 0.005284 | 0.01109 | 0.06765 | 0.07715 | 0.3247 | 0.2366
X frozen 1/1024 | 5 | 1.006 | 1.019 | 0.01443 | 0.01415 | 0.06814 | 0.0774 | 0.3307 | 0.2365
X frozen 1/256 | 5 | 1.025 | 1.062 | 0.04854 | 0.02539 | 0.07356 | 0.08219 | 0.3937 | 0.2363
X frozen 1/64 | 5 | 1.072 | 1.173 | 0.1385 | 0.05794 | 0.1078 | 0.114 | 0.9799 | 0.236
X frozen 1/16 | 5 | 0.8783 | 1.008 | 0.08342 | 0.1139 | 0.2074 | 0.2564 | 3.607 | 0.242
X frozen 1/8 | 5 | 0.1606 | 0.565 | 0.7451 | 0.4125 | 0.3697 | 1.05 | 7.109 | 0.2591
X frozen 1/4 | 5 | 1.213 | 1.48 | 0.3764 | 1.541 | 0.9192 | 0.9599 | 14.53 | 0.3862
D frozen 1/1024 | 5 | 1.01 | 1.022 | 0.01953 | 0.01367 | 0.06452 | 0.07231 | 0.26 | 0.2019
D frozen 1/256 | 5 | 1.027 | 1.062 | 0.05452 | 0.02529 | 0.07015 | 0.0759 | 0.3275 | 0.2019
D frozen 1/64 | 5 | 1.075 | 1.167 | 0.1463 | 0.059 | 0.1033 | 0.1043 | 0.8456 | 0.202
X global 0 | 5 | 1 | 1 | 0 | 0 | 0 | 0 | 1.741e-11 | 0.2292
X global 1/1024 | 5 | 1.008 | 1.016 | 0.01384 | 0.004287 | 0.008697 | 0.009751 | 0.05656 | 0.2292
X global 1/64 | 5 | 1.094 | 1.181 | 0.1554 | 0.05147 | 0.09275 | 0.09519 | 0.8988 | 0.2307
X global 1/4 | 5 | 1.22 | 1.497 | 0.4358 | 1.536 | 0.8722 | 0.7868 | 14.55 | 0.3336
X tuned 1/1024 | 5 | 1.008 | 1.021 | 0.01721 | 0.01248 | 0.06751 | 0.07663 | 0.3358 | 0.2228
X tuned 1/256 | 5 | 1.026 | 1.065 | 0.05214 | 0.02402 | 0.07251 | 0.08063 | 0.3971 | 0.2227
X tuned 1/64 | 5 | 1.074 | 1.178 | 0.143 | 0.05617 | 0.1055 | 0.1117 | 0.9869 | 0.2234

RMS entries are square roots of the mean squared contributions over the specified cases. Corrected max uses both oracle corrections. Gross work is the maximum total absolute routing work in units of initial signal energy, expressed as a percentage. The residual is the largest sampled absolute relative energy discrepancy after accounting for net routing work. No changes of bond weights occur. Comparing groups with different command sets is descriptive.


### What fails and what survives

* **Small positive fixed couplings support the primary X arithmetic gate on this finite horizon.** At 1/4096 and 1/1024 every X case passes all strong gate criteria with no switching. At 1/1024 the velocity-matched preparation also passes all seven and the diagonal holdout passes all five. At 1/256 the primary X receiver still gets all labels, but two waveforms cross .1. At 1/64 all seven shifted-pilot labels survive, yet no X waveform is sufficiently faithful. A finite collection of weights does not locate a critical transition.
* **The strict nominal clock test fails at the group level.** At each weak X setting three of seven cases meet the uninterrupted phase bound. After closure all seven weak-weight cases meet the exploratory combined test. At 1/1024 the analogous diagonal counts are four and five of five. The largest phase discrepancy for the primary X trials at 1/1024 is about .204 rad, dropping below .036 after closure. Thus absolute phase lock throughout the scheduled moves and preservation of a clock through a command are different operational requirements.
* **A moved detector explains most weak-coupling lag.** At 1/1024 on X the plateau lag RMS is .06705 rad, falling to .00497 after the no-fit displacement prediction. At .25 the corresponding pair is .07797 and .04087. In the κ=0 global control the waveform is exact, yet none of the four stress commands passes the continuous local clock. The pilot and signal need not occupy the same position when the neutral phases are sampled.
* **The .25 gate failures are substantial even without the boundary.** All seven compact X inputs and all four global inputs transport successfully but both receivers miss every label. An ideal pilot translation decodes all five residues. The global actuator still has finite-duration intermediate maps that do not preserve the nearest stencil. The compact boundary is therefore unnecessary for failure. For compact routing the oracle rotation and amplitude correction still leaves .562–.960 relative error over the seven .25 cases. The uncorrected angular shifts are about 1.3–2.6 rad in absolute value. A scalar gain change alone cannot explain this.
* **Tag gain is not a surrogate for fidelity.** The X pilot tag power gains at 1/16 and 1/8 are both near 58, yet the shifted receiver drops from seven labels to two. The .25 pilot gain is only about 1.08 and its ideal sign margin is substantial. An exactly shifted pilot and a physically routed state need separate tests.


## Why the reference gain has a maximum

This **exploratory reduction** was developed after seeing the first sweep. Its proof concerns the continuous-time separable model. It is not a proof of the same spectral edges on a moving discrete nonlinear packet.

Approximate the neutral packet in its rest frame by $u=G f(t)$ with $G=\exp(-.05|x|^2/c^2)$ in three dimensions. Use the smooth envelope operator $c^2\Delta$ and retain the lowest discrete magnetic cell energy $δ=κλ$ for the tag. The λ computed by [gpu.py](gpu.py) is approximately 1.033552. Since $c^2\Delta G/G=-.3+.01|x|^2/c^2$, the spatial term cancels the logarithm of $G^2$. The neutral oscillator and the same-envelope tag linearization are

$$f''+(1.3-.1\log f^2) f=0,\qquad
y''+(1.1+δ-.1\log f^2)y=0.$$

The .2 offset follows by differentiating the onsite force. This approximation neglects envelope–cell derivative coupling, finite spacing, cutoff, motion-induced distortion, higher harmonics and tag backreaction. Set $f(0)=1,f'(0)=0$. The first zero $τ$ is finite and simple since $(f')^2=1.4(1-f^2)+.1f^2\log f^2$ on descent. The potential's logarithmic singularity is locally integrable. The coefficient of y has period $2τ$.

### Exact instability interval in the reduction

Let $C_δ,S_δ$ be the solutions initialized by $(1,0),(0,1)$. The quarter-period matrix M has entries $A=C_δ(τ)$ and $D=S'_δ(τ)$ on its diagonal and determinant one. Time reflection of the coefficient gives the half-period matrix $R M^{-1}R M$, $R=\operatorname{diag}(1,-1)$, of trace $4AD-2$.

There are two explicit edge solutions. $C_{.2}=f$ and $S_0=-f'/1.3$. Both are antiperiodic over $2τ$, with $C_{.2}(τ)=0$ and $S'_0(τ)=0$. For $0<δ<.2$, compare either $z=C_δ$ or $z=S_δ$ with f. The derivative of $z'f-zf'$ is $(.2-δ)zf$. This expression for the derivative is positive up to any first zero in $(0,τ)$. The Wronskian starts at zero or one and rules out a first zero all the way through τ. In particular $A>0$. Now compare $S_δ$ to $S_0$, which is positive on $(0,τ]$. The derivative of $S'_δ S_0-S_δ S'_0$ is $-δ S_δ S_0<0$, giving $D<0$ at τ. Consequently the trace is strictly below −2 and one real multiplier has magnitude greater than one.

Thus there is an open parametric instability band $0<δ<.2$ with upper edge **κ ≈ .1935074364**. The boundary multipliers have modulus one but may still produce polynomial growth. The argument does not preclude other bands. It characterizes infinitesimal tag response in the reduced model and predicts no automatic product fidelity.

### Finite-time comparison

[hill.py](hill.py) substitutes $f=\cos(π(2s-s^2)/2)$ on the first quarter period to regularize time integration at the log singularity. It obtains $τ≈1.357960417$. It propagates a complex tag with initial pair $(1,i\sqrt{1.3+.25λ})$ through proper time $60\sqrt{1-.35^2/1.01}$. Predicted power is $|y|^2+|y'|^2$ divided by its initial value. No parameter was fitted to the observed gain. This centerline surrogate omits boosted spatial phase variation across the packet. Increasing the quarter-period grid from 2,048 to 8,192 substeps changes the predicted gains by less than $1.4×10^{-5}$ with a common residual-time inversion tolerance.

κ | Half-period trace | Predicted | Measured | Absolute relative error
---|---:|---:|---:|---:
0 | -2.00000000 | 12.4 | 13.664 | 9.248%
0.0002441406 | -2.00007214 | 12.528 | 13.795 | 9.186%
0.0009765625 | -2.00028738 | 12.915 | 14.193 | 9.002%
0.00390625 | -2.00113076 | 14.539 | 15.854 | 8.297%
0.015625 | -2.00422441 | 22.15 | 23.513 | 5.799%
0.0625 | -2.01222229 | 60.705 | 58.602 | 3.588%
0.125 | -2.01247797 | 65.602 | 58.136 | 12.842%
0.25 | -1.98039553 | 0.99393 | 1.0815 | 8.099%

The comparison uses only the no-command pilot. A finite-time increase in power, even at a band edge, is not proof of a positive asymptotic exponent. The reduction explains a plausible mechanism for the nonmonotone gain curve while missing spatial, temporal discretization and nonlinear effects. The largest measured discrepancy here is roughly 13%. The [independent integration](../../round72/topband/pilot.py) checks the same reduced oscillator. The follow-up [held-out study](../../round72/hill/preregister.md) specifies previously unmeasured graph weights and separate amplitude and timestep checks before new simulations.
## Reproduction

Use Python 3 with the standard library and a C++17 compiler for the controller table audit.

```sh
python3 run.py
python3 margins.py
python3 verify.py
python3 audit.py
python3 geometry.py
python3 hill.py
python3 gain.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

The archived aggregates (`samples.txt`) extend R68's first 50 columns. The mode integer is 4096 times κ plus 10,000 for a matched launch or 20,000 for global routing. Each row additionally contains four raw antisymmetric pairings with the signal at lags 1…4, two pilot autocorrelations and two pilot antisymmetric self-pairings at lags 1 and 2. At the final row the two local clock streams are appended in order pilot then signal, each 151 pairs of real field and velocity means. [verify.py](verify.py) checks κ=.25 against the archived unswitched R68 X baseline, the frozen initial state summaries and zero switch work. [audit.py](audit.py) compares the C++ planner against the independently enumerated directions. [margins.py](margins.py) computes the R63 signal-only readout sensitivity for every primary and control group.

The standalone [wave.cu](wave.cu) runs through [gpu.py](gpu.py) on the authorized cloudml SSH alias with GPU index 3, over 84,000 MiB free and CUDA SM90 support. A successful rerun replaces the aggregate archive. Replaying archived diagnostics does not reproduce the full fields. Fixed time, mesh, launch, external routing, limited pairs and discrete weights constrain these results. Neighboring successful samples alone would not prove a full continuous interval.
