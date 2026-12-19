# Clock agreement improves while massless bending disappears

The [positive one/four interaction](../../round128/control/report.md) changes the leading rest frequencies of massive modes while leaving the limiting spatial gradient coefficient unchanged. At a fixed, weak normalized field, standing and moving clocks approach a common fractional rate change. **The same limit gives zero first-order deflection of the smooth massless scalar branch**, even with a gradient that accelerates a massive probe. At finite spacing the bending can depend on frequency and even reverse sign.

These are scalar excitations of the lattice model. They have no demonstrated electromagnetic polarization. The background field in all these tests is externally maintained.

## Which perturbations and which dispersion?

The [R125 standing pair](../../round125/time/report.md) consists of a neutral transverse cosine and the second charged harmonic. They have exactly the same vacuum frequency at each axial momentum p. Use the smooth axial representative, lattice phase \(q=.2\epsilon p\), \(K=\kappa_0\epsilon^2\), \(\kappa_0=.20890894205034952\), and \(H=1+\kappa_0-K\). For the pair the transverse eigenvalue is \(l=K(5-\sqrt5)/2\). The first charged harmonic has \(l=.21591825714207\epsilon^2\). For a smooth neutral ray use l=0. Define

\[
\lambda=l+4K\sin^2(q/2)+4H\sin^2(5q/2),\qquad
J=l+\tfrac{4K}{5}[4\sin^2(q/2)+\sin^2(2q)].
\]

The fourth hop agrees with an inverse single hop on the transverse fast cell. The full-edge control sets \(J=\lambda\). For a ray with two nonzero momentum components, add both axial symbols once to l=0. Use \(t=1-\lambda/[12(1+\kappa_0)]\), \(m_n=\epsilon g_n\Phi\), \(b_n=g_n\Phi/\sqrt{1+g_n^2\Phi^2}\), and γ=.001. With the [unit-mean critical temporal mode](../../round126/time/report.md) g and local energy \(\beta S^6/6\), the two tangent stiffnesses are

\[
D_C=\lambda-2\gamma b_nJ,\qquad
D_N=\lambda+t^2(5\beta m_n^4-2\gamma b_n J).
\]

Here β=1 except in the curvature control. The neutral field has no background bond difference, so the two filters on the neutral perturbation give the factor \(t^2\). The dispersion follows exactly from the four-step transfer. For the first two update coefficients X,Y the trace is \((XY-2)^2-(X-Y)^2-2\), giving \(\Omega=\arccos(\mathrm{tr}/2)/(.8\epsilon)\) on the tested branch. An independent matrix product agreed in trace to \(4.45\times10^{-15}\). The analytic derivative \(v=\partial_p\Omega\) agreed with fourth-order differences within \(4.8\times10^{-12}\).

## Comparing time rates at the same velocity

The clock readout is \(\Omega-vp\). We solve \(\Omega_p=v\) separately with and without the held field and compare the two readouts at the same velocity. We also evaluate the change in group velocity at fixed vacuum momentum. The [protocol](protocol.md) specifies the momenta, strengths and scale choices. Of 1,920 requested settings, 84 at d=1/ε of 1 or 2 did not reach the requested .9c on the searched low branch. We retained the failed rows. Here c is the vacuum long-wave speed at the given spacing.

Define \(D_0=\langle1/(g_ng_{n+1})\rangle\langle g^2\rangle\), \(R_0=\langle g^3\rangle/\langle g^2\rangle\) and
\[
a^2=1-2\gamma\langle g^2 b\rangle/\langle g^2\rangle.
\]
At fixed Φ, the soft-limit squared dispersion for the one/four law is \(a^2 M^2+c^2p^2\), where M is the vacuum rest frequency. The full-edge law gives \(a^2(M^2+c^2p^2)\). For initial speed \(u=v/c\), the comoving clock ratios are therefore a and \(\sqrt{(a^2-u^2)/(1-u^2)}\), respectively. At fixed momentum the corresponding new group speeds divided by c are \(u/\sqrt{a^2(1-u^2)+u^2}\) and au.

At Φ=.01 the common one/four target is .999990000388. The largest clock-ratio error for the three massive probes through .9c was \(7.03\times10^{-8}\) at d=8 and \(4.16\times10^{-12}\) at d=1024. The matched neutral and second harmonic split at rest was \(7.57\times10^{-9}\) at d=8 and \(4.62\times10^{-13}\) at d=1024. At .9c it was \(3.45\times10^{-8}\) and \(2.08\times10^{-12}\). Their rest values exactly reproduce the earlier full-edge symbol because J=λ at p=0.

For the second charged clock at .9c and d=1024 the full-edge ratio was .999947369308. At the original momentum the full-edge speed fell to .899991000c, whereas the one/four speed rose to .900001710c. Thus two models agreeing on the resting charged clock make opposite predictions for the velocity response.

The field scaling matters. At \(m_n=.01\sqrt\epsilon\,g_n\) the reduced sextic curvature stays finite. At d=1024 the matched-clock split was \(8.66\times10^{-8}\) at rest and \(8.67\times10^{-8}\) at .9c. The common-rate result requires a sufficiently weak sequence of fields.

## What does a massless ray measure?

For a smooth scalar wave, l=0 and
\[
f_\epsilon=\lim_{p\to0}J/\lambda=4K/(K+25H).
\]
Take the field derivative at Φ=0 before sending p to zero. Then
\[
\partial_\Phi\log c_{\rm ray}=-\gamma R_0 f_\epsilon.
\]
The sextic Hessian has no linear contribution. At finite Φ the curvature instead gives the smooth neutral mode a gap, so a zero-momentum signal in that field is no longer massless. For the full-edge control \(f_\epsilon=1\). For the blend the factor falls from .0331484 at d=1 to .000433142 at d=8 and \(2.63684\times10^{-8}\) at d=1024. Relative to the weak response of a massive clock in the limiting theory, this is a suppression proportional to ε².

For a slowly varying static field, use the local frequency as the Hamiltonian. Let the incident ray point along x and pass above a positive source. At first order the group-direction deflection is
\[
\theta=-\frac{\Omega_{p_yp_y}\Omega_\Phi}{\Omega_{p_x}^2}
\int_{-\infty}^{\infty}\partial_y\Phi(x,y_0)\,dx.
\]
The momentum-to-direction conversion uses the transverse Hessian, since the finite lattice dispersion is anisotropic. In the long-wave limit on a \(1/r\) field with value A at closest approach, the integral is −2A, giving \(\theta=-2\gamma R_0 f_\epsilon A\). Negative angles point toward the source. This statement is a first-order ray prediction for a prescribed scalar profile.

## Finite fields can reverse the deflection

[rays.py](rays.py) integrates the two momentum equations and transverse position with x as the independent variable. It uses \(\Phi=A\exp[-(x^2+y^2)/(2R^2)]\), incident y=R and x from −8R to 8R. The geometric approximation requires a background width much larger than the wavelength. R cancels out of the leading ray equations. No finite-packet or diffraction correction is included.

At A=.01 and d=8 the blend bends p=1 toward the source by \(6.38\times10^{-9}\) radians. At p=.1 it bends away by \(1.54\times10^{-8}\) radians. At d=64 those angles fall to \(9.92\times10^{-11}\) inward and \(2.40\times10^{-10}\) outward. The full-edge control at d=64 bends both frequencies inward by approximately \(1.52\times10^{-5}\) radians.

The two terms have different origins. Positive Φ reduces the spatial stiffness, while the sextic curvature increases the local gap. To leading order at small A and ε, let \(f_0=4\kappa_0/[25(1+\kappa_0)]\), \(H_g=\langle1/(g_ng_{n+1})\rangle\) and \(c_0^2=D_0(1+\kappa_0)\). For this Gaussian geometry the blend gives

\[
\theta\simeq\epsilon^2\left[-\gamma R_0 f_0 A\sqrt{2\pi/e}
+\frac{10\beta H_g\langle g^6\rangle A^4}{c_0^2 p^2}e^{-2}\sqrt{\pi/2}\right].
\]

The crossover at A=.01 is near p=.183. The sign reversal is a dispersive effect in a weakly gapped scalar. It is distinct from the linear, massless response and vanishes with refinement at fixed p and A.

Across 800 rays, reflecting the impact parameter reversed the angle. Doubling the integration resolution changed the angles by at most \(5.90\times10^{-12}\) radians and the largest sampled relative frequency drift was \(5.58\times10^{-11}\). At A=10⁻⁶ the largest relative discrepancy from the first-order deflection integral was \(1.29\times10^{-9}\). At A=.01 with β=0 it was below .0032%.

## A discrete test of the transverse impulse

The ray calculation uses the local dispersion. A separate tangent experiment retains spatial derivatives of the interaction. In the pure neutral sector the cubic identity \(\sum_i S_i M_{J,i}(S)=\tfrac12\sum_i S_i^2(JS)_i\) gives the mixed derivative directly. Prescribe \(\epsilon g_n\Phi\sin(k y)\) and launch a positive-frequency plane wave at longitudinal p. The scattered sine coefficient per unit Φ obeys the ordinary discrete transfer at spatial momentum (p,k) with forcing proportional to the incoming amplitude. The acceleration coefficient is

\[
\gamma g_n t_k t_p t_{(p,k)}[J_k+J_p+J_{(p,k)}].
\]

The three symbols in brackets include the background-gradient terms. [sidebands.py](sidebands.py) checked this formula by a centered mixed derivative of the nonlinear real-space force on a 40 by 40 periodic plane. The maximum error relative to the coefficient was \(1.81\times10^{-10}\) at amplitude 10⁻⁵. It then evolved the scattered component for 200 scaled time units and projected onto the forward temporal mode of the incident carrier. Its accumulated relative phase per unit time and field approaches \(-\Omega_\Phi\) as k tends to zero. At k=0 the code uses the uniform coefficient limit, since a literal zero-wavevector sine vanishes.

For d=1,8,32,128 and p=.1,.3,.6,1 the largest relative error across both interactions fell from .00584 at k=.01 to .000299 at .002 and .0000189 at .0005. The uniform coefficient agreed to \(2.69\times10^{-14}\). This checks the first-order transverse momentum change. It does not verify the finite-field Gaussian trajectories as wave packets.

Run `sh replay.sh` here. clocks.json (`clocks.json`) records rates, fixed-momentum velocities and unserved settings. rays.json (`rays.json`) contains momentum and group angles and controls. sidebands.json (`sidebands.json`) gives the discrete impulse checks, and summary.json (`summary.json`) contains paired comparisons and the Gaussian sign estimate.
