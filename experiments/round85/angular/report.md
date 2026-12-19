# A driven two-input dipole survives away from the axis

A neutral probe resolves an angular effect of the two inputs. Exchanging the operands at equal product can reverse most of this signal. For example, on the innermost ring at unit twist, $(1,2)$ and $(2,1)$ have phases −1.849 and +1.489 radians. The fourth-order calculation and the nonlinear experiment agree on all six first-moment classification scores. No individual angular harmonic can universally encode the signed product by the nearest fifth root, even after a fixed phase correction.

## Measurement

[Protocol](protocol.md) and hashes (`protocol.sha256`) precede the GPU runs. The on-axis [R81](../../round81/twist/report.md) data were known. The field lives on a periodic $500^3$ grid of spacing 0.2 with five internal sites. At each step of size 0.2 a centered second time difference equals the sum of neighbor differences, the force $f(u)=u(0.1\log u^2-1)$ and an external source. Unit steps in each direction carry weight $κ=0.20890894205034952$, fifth steps weight one. A unit Y step of sign $r$ increments the counter by $rqx$ modulo five. Reflection in W gives an exact reduction to 251 W slices. The nonlinear solver uses a small logarithm floor, with its paired evaluation guard never triggered.

Both starting slices equal $χU$, with $χ=(-1)^{x+y+w}$ and $U=84.79318771573914$. Add $β\cos(2π(z-by)/5)$ to the current slice and $αχ\cos(2π(5ax+y)/25)$ just before update three, where $α=β=0.01$. The source $σρ$ uses a unit-integral sampled Gaussian of width 1.6 cut off at radius 8, with a half-cosine turn-on over 32 ticks. For $σ=±2$, define $R$ as the counter and tick 217–256 mean of $(u_+-u_-)/4$ times $4π(1+0.04κ)$ and the spherical physical distance. The joint response is

$$J=R(α,β)-R(α,0)-R(0,β)+R(0,0).$$

This takes four write conditions and two drive signs. A zero label still includes its write. The finite-amplitude solver evolves the half-sum and half-difference with log1p identities to reduce cancellation. Each of 48 paired simulations measured 37 transverse offsets and 61 axial positions $w=30,…,90$. The response is source-driven, with no inference about spontaneous emission or a standalone one-shot gate.

## Fourth-order prediction

On the unperturbed checker the scalar recurrence has acceleration $-12(1+κ)U+f(U)$. For each Taylor coefficient of the perturbation use the ordinary power-series convention with factorial divisors already included. Each field obeys the same centered recurrence, linearized with $f'(χU)$ and its own Laplacian and source. First counter harmonics have representation $\Re[B e^{2πi(z-by)/5}]$, so the Y neighbors acquire factors $e^{±2πi(qx-b)/5}$. Neutral coefficients carry no phase. At degree two in $β$, a second harmonic could only return to the neutral sector at higher degree. Its removal is exact for the requested coefficients. The first possible joint neutral response odd in drive is proportional to $αβ^2σ$.

Let $A,B,D$ be first-order coefficients for $α,β,σ$, respectively, using the writes at unit amplitude and the source $ρ$. Denote the coefficients of $β^2,βσ,β^2σ,αβ,ασ,αβ^2,αβσ,αβ^2σ$ by $C,E,G,X,Y,Z,T,H$. Put $[B,X]=\Re(B\bar X)/2$ and $d_j=f^{(j)}(χU)$, so $d_2=0.2/(χU)$, $d_3=-0.2/U^2$, $d_4=0.4/(χU^3)$. The nonlinear sources are

$$
\begin{aligned}
S_C&=d_2[B,B]/2, & S_E&=d_2 DB,\\
S_G&=d_2(DC+[B,E])+d_3D[B,B]/2,\\
S_X&=d_2 AB, & S_Y&=d_2 AD,\\
S_Z&=d_2(AC+[B,X])+d_3A[B,B]/2,\\
S_T&=d_2(AE+DX+BY)+d_3ADB,\\
S_H&=d_2(AG+DZ+CY+[B,T]+[X,E])\\
&\quad+d_3(ADC+A[B,E]+D[B,X]+Y[B,B]/2)+d_4AD[B,B]/2.
\end{aligned}
$$

The last three contributions to $H$ propagate separately. The 17 real fields in [full.cu](full.cu) thus predict $J$ using $10^{-6}H$ with the same normalization and averaging. All 27 triples $q,a,b∈\{0,1,2\}$ were run. [verify_formula.py](verify_formula.py) checks nine coefficient identities by direct Fourier-polynomial convolution on 500 dyadic assignments including arbitrary omitted second harmonics. The largest relative profile difference in $G$ from the separate [R84](../../round84/mixed/report.md) solver is $3.06×10^{-15}$.

## Tests against full dynamics

Pooled axial errors use all four pairs $a,b∈\{1,2\}$ and all 61 W positions. The last column compares against half the difference between the positive and negative A **amplitudes** at fixed label. This cancels even powers of A.

Twist difference | Observed RMS | Predicted RMS | Relative profile error | Error odd in A
---|---:|---:|---:|---:
0 minus 1 | 1.12753e−10 | 1.12544e−10 | 3.363% | 1.122e−5
2 minus 1 | 3.63923e−11 | 3.65249e−11 | 3.967% | 2.431e−5

Both pooled forecasts pass 10%. The same accuracy does not extend uniformly to zero labels. The worst individual profile error was 18.13% at $(q,a,b)=(0,2,0)$, and $(0,0,0)$ gave 11.64%. Off-axis pooled relative errors over all angles and W positions were 4.25%, 4.37% and 4.22% for $q=0,1,2$. The component odd under Y reflection agreed to $3.23×10^{-5}$ relative for both nonzero twists. Oddness in Y is distinct from inversion of both X and Y.

## Angular results

Each ring samples the 12 integer points at radius five scaled by 1, 2 or 3. These angles are unevenly spaced with exact antipodal and reflection symmetry. Average over W first and compute $F_m=\sum J(θ)e^{imθ}/12$. The observed flat-control maximum $|F_1|$ was below $4.8×10^{-17}$, versus $2.7×10^{-25}$ in the Taylor calculation. The detection threshold was $10^{-14}$. All 16 nonzero signed cases at each nonzero twist exceeded this in both magnitude and absolute imaginary part. The primary detector rounds the phase to the nearest fifth root and compares with $k=q^{-1}ab\bmod5$. The sign-only test orients the imaginary part using $(1,1)$ and compares with the sign of $\sin(2πk/5)$, including calibration in the score.

q | Radius in grid cells | Observed dipole magnitude range | Product /16 | Sign /16 | Best character correlation
---|---:|---:|---:|---:|---:
1 | 5 | 2.7e−12 to 8.7e−12 | 4 | 8 | 0.009
1 | 10 | 2.7e−12 to 7.9e−12 | 4 | 8 | 0.001
1 | 15 | 1.0e−12 to 2.8e−12 | 4 | 8 | 0.083
2 | 5 | 7.0e−13 to 3.7e−12 | 4 | 8 | 0.115
2 | 10 | 5.2e−13 to 1.9e−12 | 4 | 8 | 0.055
2 | 15 | 9.5e−13 to 3.1e−12 | 6 | 12 | 0.388

The prespecified mixed receiver $P=\sum J e^{-2πiy/25}/12$ combines angular parities. The R81 rule $3\operatorname{round}(5\arg P/π)\bmod5$ scored zero of 16 on every ring for both nonzero twists, despite detectable signals even on the flat graph. The late localized joint response differs from the early spatial mode on which that rule succeeded. results.json (`results.json`) gives each decision and coefficients for $m=0,…,4$ and the mixed receiver.

## Why every single harmonic fails

Reflecting $y,z$ preserves the graph and B while changing the A label sign. Inverting $x,y$ leaves A unchanged and changes the B label sign. Both preserve the centered drive. Consequently
$$
 F_m(-a,b)=\overline{F_m(a,b)},\qquad
 F_m(a,-b)=(-1)^m F_m(a,b).
$$
Thus the axis loses either sign. For zero twist the extra reflection in $z$ alone also reverses B, forcing all odd moments to vanish. The 16 sign variants use these exact symmetries on four positive representatives. They are dependent cases. Direct additional runs with $a=-1$ or $b=-1$ checked the reflection rule to within $4.8×10^{-15}$ maximum absolute error before W averaging.

For any character $e^{2πink/5}$ with $n=1,…,4$, compare to the unit phases of $F_m$ by the magnitude of their mean complex inner product, allowing any common angular offset. Pair the two B signs at fixed A. The triangle inequality bounds their mean contribution by $|\cos(2πnk/5)|$ for even m and $|\sin(2πnk/5)|$ for odd m. Uniform nonzero products give bounds 0.55902 and 0.76943. Both are below $\cos(π/5)=0.80902$, necessary for every nearest-root decision to succeed. A vanishing signal already fails by abstention. This proof holds independently of the fourth-order approximation. More general multi-channel inference and learned operand templates remain outside the proof.

## Replay

Run `python3 run.py`, `python3 verify_formula.py` and `shasum -a 256 -c checksums.txt` in this directory. baseline.json (`baseline.json`) is extracted by `subset.py` from R81 and R84 archives. For fresh GPU simulations `python3 gpu.py` uses the configured cloudml SSH alias and GPU 3 with CUDA, replacing the four binary files. They contain native little-endian doubles summed over 40 ticks. Exact hashes check these archives, and last bits can vary on other systems.
