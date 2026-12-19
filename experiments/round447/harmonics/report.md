# R447 · Radiation in the first variation away from rev

**The lightest channel gives the wrong suppression scale.** The J38 and J44 rotating rev solutions radiate almost entirely through the third eigenvalue of the counter-one operator at leading order in the interaction change toward orig. A fourth channel opens at ω=0.40882507. This interrupts the trend toward longer-lived weakly bound objects. Farther toward zero binding the power falls steeply again.

## Scope

Take Vε=Vrev+ε(Vorig−Vrev), ε=0 for rev and ε=1 for orig. Compute P₂=lim P/ε² for a steadily forced, outgoing linear response around the rev profile in d=3. This is a frequency-domain scattering calculation in the y,w-independent 25-component sector. It describes the coherent first-order field before backreaction. It does not give a lifetime for ε=1, where profile relaxation, nonlinear response and additional channels can dominate. Near a resonance even a small ε can invalidate perturbation theory.

## Derivation

Write v=exp[i(4πz/5−ωt)]. The real rotating background is X=Y+u(v+v⁻¹)/√2. The odd sector force components of ∇Vorig= X M(X²)/2, expanded in powers of v, are

    S₂ = Y D(u²)/4 + u C(Yu)/2
    S₃ = u D(u²)/(4√2)

plus their conjugates. Products are componentwise and C=M(2), D=M(4)=M(1). The rev force has neither term. Odd fields have counter labels ±1, hence harmonics 2 and 3. The odd-odd Hessian of rev coincides with that of orig at this background. Write a₀=Y, a₊₁=a₋₁=u/√2, other a=0. The Hessian's (i,j) block for i,j in {2,3} is the sum over t of

    diag(aᵢ₋ⱼ₋ₜ) M(2(j+t)) diag(aₜ)
        + diag(M(2(i−j))(aᵢ₋ⱼ₋ₜ aₜ))/2.

Only differences up to two occur, and the rev projection preserves odd parity. The positive-frequency pair closes without truncating other first-order forced channels. In the eigenbasis of D, solve

    [−∂ᵣ² + H(r) − diag((jω)²)] y = −r S
    δX = ε Σⱼ vʲ W yⱼ/r + complex conjugate.

W has orthonormal columns. Set y(0)=0 and impose the outgoing or decaying discrete dispersion at the outer face using the local diagonal potential. The continuum channel power coefficient is (8π/5) jω Im(y* y′), from radial energy flux averaged over z and x. This uses complex Fourier coefficients, not cosine amplitudes. The discrete check sums flux divided by frequency, equaling −∫r S·Im(y) dr by Hermiticity. The unweighted energy itself can exchange work with the rotating background. Replacing H by its vacuum value gives a separate Born control with

    P₂,jα = (8π/5) jω k |∫ r² Sⱼα sinc(kr) dr|²
    k²=(jω)²−μᵅ > 0, sinc(x)=sin(x)/x.

## Measurements

| ω | J | vacuum Born | dressed P₂ | largest channel |
|---|---:|---:|---:|---|
| 0.394591845 | 38.396 | 2.261e−5 | 1.793e−7 | 2ω, μ=.452254 |
| 0.385336 | 44.477 | .003006 | 4.708e−5 | 2ω, μ=.452254 |
| 0.270 | 135.22 | .315 | .00409 | multiple open |
| 0.2277 | 251.22 | 7.71 | ~59 | multiple open |

J38/J44 values use R=400 h=.0625. Changes halving h from .125 are 0.12% and 0.048%. R=200 to 400 at h=.125 changes them by 0.012% and 0.017%. The corresponding lightest-mode contributions are 1.68e−11 and 1.61e−8, respectively. The next odd-reflection eigenmode is absent by symmetry. Thus P₂(J44)/P₂(J38)≈263. This is a testable prediction for weak breaking, independent of any rate fitted to periodic simulations. R444's time-domain probes test it separately. Large-J values use R=1600 h=.125 with agreement to 0.01% against R=800. The compact-domain h-refinement at .2277 shifts the result by ~1%. A large susceptibility there is a warning against extrapolation.

### Weak binding and thresholds

Modes with μ=.129194, .452254 and .668552 are reflection even. The latter has 2ω threshold .40882507. At ω=.4085 P₂≈1.33e−16, while at .4089 P₂≈7.13e−9. Most power above this threshold is in the newly open mode. These two finite offsets do not resolve a mathematical discontinuity or a threshold exponent. The long-range potential requires Coulomb scattering and can support near-threshold resonances. The vacuum k factor alone does not establish the threshold law.

An important failure was found and retained. At .4085 an R=800 outer boundary reports 1.54e−8 because a channel closed at infinity is locally open at the boundary. R=1600 and 2400 give 1.33e−16 and 1.31e−16. The R=2400 test used h=.25. At .4089 it gives 7.09e−9. Similarly, the compact-box .335 result .261 at R=400 becomes .00038646 at R=800 and 1600. Reject data when a closed channel has not reached its forbidden region. The replay prints a diagnostic for this case. Use s1600 and w1600 over shorter-box scans.

For κ=√(m₂²−ω²), the vacuum source scales as κ⁴ times a function of κr under the weak-binding rescaling of the rev branch. Thus the Born power carries a factor κ² times the squared transform at k/κ. At fixed nonzero limiting k, smooth scaled profiles with integrable derivatives yield suppression faster than any fixed power in the leading scaled transform by repeated integration by parts. This alone does not give an exponential constant or control higher-order corrections. The dressed numerical results for the dominant μ=.668552 channel are

| ω | k/κ | P₂ |
|---|---:|---:|
| .413 | 2.511 | 4.93e−13 |
| .414 | 3.552 | 1.44e−15 |
| .4146 | 4.723 | 6.33e−19 |
| .4149 | 5.758 | 4.31e−22 |
| .415 | 6.251 | 1.23e−23 |
| .4151 | 6.873 | 1.30e−25 |

Adjacent log-power slopes against k/κ drift from −5.60 to −7.31 on the finer frequency list. The last value changes by under 1% between R=800 and 1600 and the R=800 mesh change gives 0.25%. Small signals require caution given cancellation. The trend supports strong suppression without establishing an asymptotic exponent. Here J falls toward zero and radius grows. Persistence in this limit alone says little about robust matter.

## Controls and replay

control.py differentiates the real-space cell force with 17 temporal phases and 25 random draws. The largest absolute errors in S and H are 6.8e−16 and 3.9e−11. At J38/J44 relative work errors are below 5e−12. Their vacuum numerical Green functions reproduce continuum Born powers within 0.04% at h=.0625. Work errors rise to order 10⁻³ at the smallest signals.

Run sh replay.sh on a CPU host with NumPy and SciPy. radial.py is the R412 solver and sol1.0.npz matches the R410 archive by SHA256. d files have the column header for all scans. P20 through P34 are the two harmonics with zero-based eigenindices. kappaRatio there uses the lightest channel for comparison with the handoff. compare.py explicitly recomputes the relevant fourth channel ratio. Compact-domain data include unreliable threshold values as explained above. The initial exploratory march toward .19 failed Newton convergence there. No prediction below .20 was obtained.

### Time-domain check from R444

After this scan R444's independent full-force weak ε=.01 experiments projected the outgoing 2ω harmonic at radius 200 over t=1000..8000. The measured P/ε² values 1.79016e−7 and 4.69557e−5 differ by under .3% from the corresponding J38 and J44 predictions. See R444 results.txt and R457 for the separate 3ω channel. This tests linear response at weak symmetry breaking.
