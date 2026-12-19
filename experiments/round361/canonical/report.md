# Which part of the neutral response survives a change of field coordinates?

The sum a+b determines both the soft coupling to quadratic wave energy and the leading resonant three-wave conversion. A local redefinition of a free wave can generate a raw second harmonic away from resonance. Its resonant conversion vanishes. In this graph a charged pair can emit a neutral wave resonantly at finite frequency, but there is a gap to arbitrarily soft three-wave emission at fixed lattice parameters. A static source, a propagating resonant wave and a detector signal have to be distinguished.

## Canonical coordinates

Use the positive unit-weight graph Laplacian L with X and W the ordinary advances and Y advancing y and adding x to the counter modulo five. Write t(q)=tanh q. The continuous Hamiltonian uses inverse inertia exp(2a t(q)) and bond energy

$$
V_{ij}=\tfrac12 e^{b(t(q_i)+t(q_j))}(q_i-q_j)^2.
$$

Define F(q) by F(0)=0 and F′(q)=exp(−a t(q)). Put Q=F(q) and P=p/F′(q). This is globally invertible since the derivative is bounded above and away from zero. The canonical one-form p dq=P dQ is unchanged, and the kinetic energy becomes P²/2. As an exact null replace the bond in the raw coordinates by (F(qᵢ)−F(qⱼ))²/2 and keep the original inverse inertia. This is a free wave at every amplitude in Q,P.

For the specified exponential bond the inverse starts q=Q+aQ²/2+a²Q³/3+O(Q⁴). The cubic Hamiltonian is

$$
H_3=\frac{a+b}{2}\sum_{ij\text{ edge}}(Q_i+Q_j)(Q_i-Q_j)^2
=\frac{a+b}{2}\sum_i Q_i^2(LQ)_i .
$$

The total canonical momentum rate at this order is −(a+b)Σ_edges(ΔQ)². Averaging over a free oscillation gives −(a+b) times the quadratic energy for a nonzero-frequency mode. Independently, linearizing around any uniform raw background s gives ω(s)=exp((a+b)t(s))√λ for each Laplacian eigenvalue λ. Its logarithmic derivative with respect to the canonically normalized background at zero is a+b. This frequency comparison assumes an external time unit and fixed boundary geometry. It gives no universal gravitational force law.

## What survives at b=−a?

Although the cubic interaction vanishes, the exponential bond differs from the exactly transformed free bond. Let q̄ be the midpoint of the raw endpoints. Taylor expansion around q̄ gives, through fourth order in their separation,

$$
V_{ij}-V^{\rm free}_{ij}
=-\frac{e^{2a t(\bar q)}}{24}
\left2a t''(\bar q)+a^2 t'(\bar q)^2\right (`Q_i-Q_j`)^4
+O((Q_i-Q_j)^6).
$$

Indeed F‴/F′=−a t″+a²(t′)², while the exponential uses the average of endpoint values of t. Replacing the raw midpoint by the inverse of the Q midpoint changes only the sixth-order remainder. At the origin the quartic coefficient is −a²/24. Its first derivative in the Q midpoint is (2a−a³)/12. Thus the first uniform force for the two nonzero tuned examples is −(2a−a³)Σ_edges(ΔQ)⁴/12. The quartic energy alone is invariant under constant shifts. The force comes from the fifth-order term.

On a periodic 5×5×4 spatial graph with five counters, signed random launches tested all nine a,b in {−1,0,1}. For a=1,b=−1 at amplitude .005 the quartic energy coefficient was −.0416652 and the uniform force coefficient −.0833398. The respective predictions were −1/24 and −1/12. The exact free control gave zero uniform force to numerical precision.

For a spatially alternating W mode Q=±x the leading energy per site is ẋ²/2+2x²−2a²x⁴/3. Uniform drift begins at fourth order, leaving the leading detuning unchanged. The oscillator equation is ẍ+4x−8a²x³/3=0 to cubic order. At initial amplitude A the leading frequency is 2−a²A²/2. Integrating the two-sublattice raw Hamilton equations and using the first quarter-period at A=.01 gave (ω−2)/A²=−.4998865 for a=±1,b=∓1. The exact free comparison gave −4.26×10⁻⁸. This short-time measurement verifies a leading nonlinear shift without assuming a periodic orbit at finite amplitude.

## Which mixed force is an artifact?

Use two positive-frequency charged waves with momenta p and p−k, frequencies s,t, and cell-normalized overlap M. Their difference product is neutral. Its frequency is Ω=s−t. The neutral free frequency is ω(k)=2√Σ sin²(kⱼ/2). The mixed coefficient of the high complex amplitude times the conjugate of the low amplitude in the canonical force is

$$
S=-(a+b)(s^2+t^2+\omega^2) M.
$$

The three Laplacian eigenvalues enter by differentiating H₃. In the raw field equation the force to second order is

$$
\ddot q+Lq=a\dot q^2-(2a+b)qLq-\tfrac b2 L(q^2).
$$

Its projected mixed force is S+a(ω²−Ω²)M. The extra term is the free wave operator acting on the quadratic change of variable. It vanishes at resonance. The exact redefinition of the free graph has only this extra term. Away from resonance a launch specified in q generally includes different quadratic initial data from one specified in Q. Transforming probes and initial data is essential.

## Kinematics at fixed graph scale

For charge r=1 or 2 use D(p) with three blocks exp(ipⱼ)Uⱼ−I, where U₁ is the five-slot shift, U₂ the diagonal exp(2πira/5) at slot a and U₃ the identity. The singular values of D are the charged frequencies. For any unit vector v the norm of (D(p)−D(p−k))v is ω(k). The triangle inequality is strict for k nonzero modulo reciprocal periods. Equality would require the two three-block vectors D(p)v and D(p−k)v to be parallel with a nonnegative real ratio. Unless they coincide, each block then forces v to be an eigenvector of Uⱼ. The first two operators have no common eigenvector. Compactness of the unit sphere and the min-max principle transfer the strict inequality to each ordered singular value. Hence no same-band difference beats at exactly the neutral frequency.

For distinct bands, the transverse adjacency energy E satisfies the directly expanded five-slot determinant

$$
E^5-10E^3+[15-10\cos(2\pi r/5)]E
=2\cos(5p_x)+2\cos(5p_y).
$$

For both charges the polynomial on the left is above 4 at E=.65, below −4 at 2.25, and above 4 at 4. Odd symmetry supplies the negative points. These six alternating signs isolate all five roots for every right-hand side in [−4,4]. Each band edge therefore occurs at an endpoint. The numerically evaluated smallest gaps in E are .520147 and .157179. If that gap is g, the same-momentum frequency separation is at least g/(2√12) because λ≤12. The same-band shift is smaller than ω(k). A difference resonance therefore requires ω(k)>g/(4√12), giving conservative thresholds about .03754 and .01134. These thresholds need not be optimal. This argument concerns the leading charged difference process. It does not forbid broadband transient radiation, higher-order interactions or a separate continuum scaling.

## Continuous Bloch test

At p=(.23,.31,.37) vary k along x. Each of the ten ordered high-to-low pairs per charge exhibited a sign-changing crossing on the sampled intervals. We selected the smallest detected k with overlap above 10⁻⁵ and fixed the phase so M is positive. Band indices start at zero.

* For r=1 the transition 2 to 1 occurred at k=.2634815774 with ω=.2627200901. The projected resonant source for a+b=1 was −2.483239.
* For r=2 the transition 4 to 3 occurred at k=.1011682414 with ω=.1011251028. The matching source was −1.488096.

We evaluated the original site and bond mixed forces directly with cell shifts. With zero mixed initial data solve ÿ+ω²y=R exp(−iΩt) in that projected sector. The diagnostic (ẏ−iωy)exp(iωT)/T equals the source at resonance and otherwise equals R times the average of exp(i(ω−Ω)t). Over 1, 4 and 16 periods the absolute error stayed below 1.48×10⁻⁹. The inertia-only and bond-only laws with a+b=1 agreed at resonance. Reversing a with b=0 reversed the sign. Both tuned and exactly free controls gave magnitudes below 2×10⁻¹⁵ there. At half the chosen k for r=1 their raw mixed forces were both −.008386. The detuned signal alone would incorrectly suggest physical conversion.

## Whole nonlinear periodic check

A separate test used the unexpanded Hamilton equations in the original q,p. Choose period 200 in x and restrict to fields independent of y and w. This is an invariant sector, retaining all five labels at each x. The Y edges now act as local counter permutations. Use periodic momenta in units 2π/200, and choose nearly resonant pairs independently of the continuous tests. For r=1 the chosen high momentum index was −3 with transfer 11, bands 4 to 3, absolute frequency detuning .00001156. For r=2 the respective indices were 14 and 9, bands 1 to 0, detuning .00004311.

At launch Q contains two hard waves of equal complex amplitude h and their conjugates. P is the velocity for the corresponding free traveling waves. Invert F numerically and transform the momenta before evolving. Average over the two overall launch signs to isolate the leading even response. The measured quantity is

$$
\frac{(P_k(T)-i\omega Q_k(T))e^{i\omega T}}{Th^2},
\qquad T=4\pi/\omega .
$$

The prediction uses S multiplied by the finite-time detuning factor above. It includes no fitted coefficient. The simulation uses fourth-order Runge–Kutta and pointwise canonical conversion with four-node Gaussian quadrature. The static comparison uses 16 nodes. The largest measured |q| stayed below .000738.

At h=.000025 and time step below .025, the r=1 inertia-only response was −2.765894−.000710i versus −2.765909−.000584i predicted. For r=2 it was −.604854+.000570i versus −.604856+.000581i. Across all ten finest settings the largest complex error was .000128. The largest tuned response magnitude there was 8.67×10⁻⁹ and the largest exact-free response 4.07×10⁻¹³. At r=1 on the coarser step the tuned normalized response fell from 1.39×10⁻⁷ to 3.47×10⁻⁸ to 8.67×10⁻⁹ with successive amplitude halvings. This is consistent with a fourth-order signal before division by h². The maximum sampled relative energy drift over all 40 settings was below .00003932.

At a neutral propagator pole the extra force proportional to ω²−Ω² cancels the propagator, leaving a regular change of coordinates. A nonzero on-shell S survives that cancellation. The finite tests support stimulated transfer in the presence of two incident modes. They do not measure a spontaneous decay rate of one isolated wave, an infinite-time radiation law or gravity.

## Replay

All numerical work ran on the cloudml CPU with a single numerical thread. Run `bash remote.sh` for the static, oscillation and Bloch tests, `bash remote_finite.sh` for the nonlinear periodic tests and `bash verify.sh` to validate the archives and thresholds. These wrappers use separate temporary directories on cloudml. The remote dependencies are Python 3, NumPy and a C++17 compiler. The initial and follow-up designs are protocol.md and finite.md. All sign-crossing candidates and controls are retained. In finite.txt the columns are charge, trial index, h, time step, complex observation, complex prediction, absolute error, maximum sampled relative energy drift and peak sampled field. Trial indices 0 through 4 denote (1,0), (0,1), (−1,0), (1,−1) and the exact free comparison at a=1. The error checks are numerical and provide no rigorous interval enclosure.
