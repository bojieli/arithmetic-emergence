# A local equation residual recovers the separated product on a displaced source

**All 225 active trajectories in the nine held-out settings decoded correctly at every W origin. All 99 omission trajectories abstained at every origin.** No reflected write or spatially aligned pilot was used. The detector needs neutral field measurements, including neighbors and one slice before launch. It uses the wave equation to remove a stationary source of arbitrary shape. A separate calibration experiment also handled unknown source gain changes, provided the spatial profile stayed fixed.

This removes the centering requirement seen in [R90](../../round90/jointcollision/report.md). It introduces demanding measurement and model requirements. Rounding the neutral samples to eleven decimal places caused many false detections. A small change in source shape could also defeat the detector.

## One launch and one detector

The [protocol](protocol.md), [case list](cases.py), [GPU solver](origin.cu) and hashes (`protocol.sha256`) preceded the runs. Use an $M×M×5L$ visible torus with five internal values z. The update is

$$
u_{t+1}=2u_t-u_{t-1}+h^2[(L_5+κL_1)u_t+f(u_t)+g_t],
\qquad f(u)=u(0.1\log\max(u^2,10^{-100})-1).
$$

Each $L_j$ sums neighbor differences for the two signs of each visible axis at stride j. A signed unit Y hop r also adds $qrx$ to z modulo five. Stride-five hops leave z fixed. Use $h=0.2$, $κ=0.20890894205034952$ and the original checker $84.79318771573914(-1)^{x+y+w}$ on both starting slices. The counter-uniform external drive is an offset, normalized Gaussian of width 1.6 cut off at radius 8, with a half-cosine ramp over 32 ticks. Tests include a scaled ellipsoid, a two-lobe profile and amplitude variations. Launch time t=0 follows a specified preload.

At launch, add two disjoint instructions to the current slice only. Put $θ=2πw/(5L)$.

* A adds $e\cos(4θ+2πz/5)$ at $y=12,x≡a\pmod5$.
* B adds $e\cos(3θ+4πz/5)$ at every x on $y=12+d$, where $d=(10,6,2,-2,-6)$ for $b=0,1,2,3,4$ respectively.

Use $e=10$ unless specified. All d have graph length two in Y. The possible first meetings occupy $y=7,11,13,17$. These four planes are fixed before choosing either input. Missing an instruction adds nothing. Neither label is passed to the detector.

### The cancellation identity

Let m be the counter mean at a site. Each link permutes the counters, so averaging commutes with the linear operator. At every aperture site compute

$$R_t=m_{t+1}-2m_t+m_{t-1}-h^2[(L_5+κL_1)m_t+f(m_t)].$$

Here the operators are ordinary visible differences. The exact value is $h^2(g_t+\overline{f(u_t)}-f(m_t))$. At launch every aperture site is counter uniform. At tick one the charged deviation v at a contact is the sum of the two incoming cosines. Thus if $g_1=g_0$ at the site,

$$D=(R_1-R_0)/h^2=\overline{f(S+v)}-f(S),\qquad S=m_1.$$

This uses local means at ticks −1, 0, 1, 2 and their visible neighbors at ticks 0 and 1. There is no reference trajectory. The drive may have any spatial offset or shape. The difference is sensitive to changes between the two sampled source values.

The detector sums the following per-site contribution over x and the four planes for each w, with $V=35.20998364864988$ the original first-tick checker magnitude,

$$H=\frac{h^2|S|}{V}\left(D-\frac{5D^2}{2S}\right).$$

For a single incoming cosine of amplitude u, $D=u^2/(20S)+u^4/(160S^3)+O(u^5/S^4)$. The gain $|S|$ makes the quadratic term independent of the local magnitude. Checker parity cancels it in the transverse sum. The coefficient 5/2 cancels the solo quartic term. Mixed cubic terms remain. [The error bound](bound.md) controls the full series.

### Product phase

At a meeting $x≡a,y=12+r$ with $r,d-r∈\{±1,±5\}$, the incoming phase exponents in fifths of a turn are $α=-qar$ and $β=2qa(d-r)$. The counter-neutral mixed cubics have exponents $2α-β=-2qad$ and $α+2β≡4qad$ independent of the order of the short and long hops. The leading amplitudes on the ideal checker are equal,

$$C=\frac{M}{5}\frac{h^2}{40V^2}\sum_{r} E_r^2E_{d-r},\quad E_{±1}=eh^2κ,\quad E_{±5}=eh^2,$$

where only valid decompositions enter. For the summed H over any L successive W positions, compute $Z_k=(2/L)\sum_j H_j e^{-2πikj/L}$ at k=1,2. Accept only when both magnitudes exceed $10^{-10}$. Decode at tick two using

$$3\operatorname{round}\!\left(\frac{5}{2π}\arg(-Z_1^2\overline{Z_2})\right)\bmod5.$$

The leading minus compensates the negative cubic coefficient. The W origin drops out and the exponent is $-8qab≡2qab$. Three inverts two modulo five. The apparatus supplies the wavelength, orientation, clock, planes and a spatial aggregation channel. Amplitudes can carry operand information. The design does not provide privacy, an autonomous clock, or a cost-free physical aggregation mechanism.

## Prospective tests and failures

Primary results (`results.json`) contain all decisions summarized per trajectory, plus every origin's aggregate signal in the binary archives. A trajectory is a single input pair or single omission setting. The 5L overlapping windows from that trajectory test robustness to the origin. They are dependent.

Cases 0–2 used a centered source and Y displacements 1 and 12 in the same box. Cases 5–13 were held out, changing offsets along all axes, shapes, drive signs, twists $q=0,1,-1,2$, preloads and dimensions up to $400×400×420×5$. The angle and magnitude columns give maximum absolute angular error and maximum fractional departure from C.

Cases | Active failures / windows | False blanks / windows | Phase error | Magnitude error
---|---:|---:|---:|---:
0–2 | 0 / 9,000 | 0 / 3,960 | 0.000046 rad | 0.0102%
5–13 | 0 / 60,000 | 0 / 26,400 | 0.000035 rad | 0.0106%

The weakest primary amplitude exceeded $9.41×10^{-9}$. The largest weaker harmonic on a blank was below $1.83×10^{-13}$. Twist zero gave a detectable zero product, and reversal changed the product sign. At e=2.5 the separate centered test passed with minimum $1.469×10^{-10}$, while all 3,000 active windows at e=0.25 abstained.

The initial early-trigger forecast **failed** for preloads of 32. Before launch, code review recorded that the penultimate ramp value was still changing. The earlier window triggered on 10,872 of 12,960 windows in cases 0–2. In cases 5–13 every earlier window abstained. The scheduled measurement in cases 0–2 samples the stationary part of the drive.

### What the receiver needs

Same threshold across all controls in cases 0–2 and 5–13. The first column counts active failures among 69,000 windows, and the second counts blank acceptances among 30,360.

Receiver | Active failures | False blanks
---|---:|---:
Raw mean at tick two summed over the same aperture | 57,535 | 30,360
Single residual with gain and quartic correction | 28,114 | 16,478
Residual difference without either correction | 28,833 | 26,984
Difference with gain alone | 0 | 0
Difference with gain and quartic correction | 0 | 0
Neutral samples rounded to 12 decimal places | 0 | 0
Rounded to 11 decimal places | 0 | 11,794
Rounded to 10 decimal places | 154 | 30,073
Detector κ too large by a relative $10^{-8}$ | 1,562 | 28,160

Gain alone worked on these cases. The fourth-order correction reduced the largest weaker blank harmonic from $5.86×10^{-12}$ to $1.83×10^{-13}$ or less. Rounding occurs before taking differences at each measured point. This is a deterministic precision test. No stochastic noise robustness follows.

### Detuning and nonstationarity

Opposite constant phase errors $+δ,-δ$ in the two writes shift the combined phase by $7δ$. Every window passed at δ=.03 and .08 radians. At δ=.10 all 4,500 active windows failed as predicted by the $π/5$ decision boundary. For smooth opposite phase modulation $±δ\sin(2πw/(5L))$, the active failures at δ=.02,.10,.25 were 0, 820 and 3,446 of 4,500.

A relative linear drive slope of $10^{-6}$ already caused 468 active failures and 924 false blanks at L=36. At slopes $10^{-6},10^{-4},10^{-2}$ the second difference $(R_1-2R_0+R_{-1})/h^2$ recovered every active and blank decision. It uses one more prior slice and requires the source to be affine across those three ticks. Both methods failed on the incomplete ramp at preload 31.

## Joint estimation of the unknown weight and source gain

This [follow-up](calibration.md) followed inspection of the mismatch failures. At y=8 and 16, neither the initial writes nor either one-hop front is present. On these calibration planes, including a subsample around the full W cycle, form

$$U_t=m_{t+1}-2m_t+m_{t-1}-h^2(L_5m_t+f(m_t)),\qquad V_t=h^2L_1m_t.$$

If the drive across the array has $g_1=r g_0$, then $U_1-κV_1=r(U_0-κV_0)$. Let W be the projection of $U_0$ orthogonal to the span of $V_0,V_1$. When W and $V_1-rV_0$ are nonzero,

$$r=\langle W,U_1\rangle/\langle W,U_0\rangle,\qquad
κ=\langle V_1-rV_0,U_1-rU_0\rangle/\|V_1-rV_0\|^2.$$

Apply these estimates in $(R_1-rR_0)/h^2$. When there is no drive r is unidentifiable and irrelevant. The fallback uses r=1 for negligible projected energy. Other rank degeneracies can defeat the method. It now requires two extra planes, the shared calibration reduction and the known form of the force.

Calibration results (`calibration.json`) cover four repeats and five new positive settings including actual κ perturbations, ratio changes, no drive and a $400×400×480$ box. All 57,000 active windows and 25,080 blanks passed at full precision and twelve decimal places. At full precision the maximum absolute κ error was $5.50×10^{-15}$ or less. Maximum phase error was below 0.00065 radians. At eleven decimals there were 664 active failures and 13,194 false blanks.

In the negative controls, a fraction of the source moved one Y cell at the second update. No flags were used to alter the scores. Each row has 4,500 active windows and 1,980 blanks.

Moved fraction | Active failures | False blanks | Calibration RMS warning above $10^{-11}$
---|---:|---:|---:
1 | 2,076 | 1,276 | All trajectories
$10^{-4}$ | 488 | 946 | All trajectories
$10^{-6}$ | 0 | 396 | None
$10^{-8}$ | 0 | 0 | None

The warning can miss contamination. More fundamentally, if arbitrary unknown neutral forcing is allowed on the contact planes, add a force at tick one equal to the desired neutral discrepancy divided by $h^2$. It leaves the earlier means unchanged and reproduces the chosen tick-two mean. This prevents unconditional identification from this measurement window. The static, affine or common-gain assumptions are substantive.

## Independent neutral replay and scope

An independent [C++17 solver](neutral.cpp) uses $40×40×60$ sites with five counters, q=2, a 0.022% increase in κ and a displaced two-lobe periodic source with gain ratio .938. The [Python decoder](blind.py) receives only four local neutral means and four sums of visible neighbor differences at each sampled point. The generator scrambles input order. Scoring reads the labels after decoding. It passed all 1,500 active and 660 blank windows with minimum active magnitude $3.77×10^{-9}$ and maximum weaker blank harmonic below $1.75×10^{-13}$. This checks the sensor interface independently of the GPU implementation.

The experiment establishes an engineered modular operation in this model. It assumes the discrete law, input harmonics and graph. It does not derive integers or determine spacetime dynamics from the observations.

Run `python3 run.py`, `python3 bound.py`, `python3 calibrate.py`, `python3 blind.py`, then `shasum -a 256 -c checksums.txt`. The last script needs C++17. For fresh GPU trajectories, `python3 gpu.py`, `python3 signcuda.py` and `python3 calcuda.py` use the configured cloudml SSH alias and GPU 3. Native little-endian doubles in o*.bin are ordered by A then B (−1 through 4), W and 18 channels (16 receivers followed by extrema). In c*.bin the innermost dimensions are three precisions, each with five diagnostics and a W profile. Recomputed last bits may vary by platform. The supplied hashes refer to the archived runs.
