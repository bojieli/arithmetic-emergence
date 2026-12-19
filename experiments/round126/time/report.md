# A sextic potential restores clock agreement only within a specified range of fields

The [vacuum-matched standing modes](../../round125/time/report.md) converge to the same rate if the held field is proportional to ε. A field proportional to √ε also vanishes, yet it leaves a finite frequency difference. The limiting result depends on how the field and the lattice scale approach zero together. A finite difference of rates can also become too small to resolve in physical amplitude over a fixed observation period.

## What changed?

Use the R125 affine five-counter graph, h=.2 and γ=.001. P averages the counter, \(T=I-L/C\), \(C=12(1+\kappa_0)\), \(\kappa_0=.20890894205034952\) and \(S=TPu\). Replace the quartic potential with \(\beta\sum S^6/6\). Hold a spatially uniform deviation \(m_n=g_nm\) using the prescribed additive force \(\beta m_n^5\). The unit-mean critical temporal mode is \(g=2(1,\eta,\eta,1)/(1+\eta)\), \(\eta=1+.04(.2\log(84.79318771573914)-.8)\). The holding force is independent of the probes.

The neutral clock is \(\cos(2\pi x/5)\) and the charged clock is \(v_x\cos(4\pi z/5)\) with \(v=(1,c,c,c,c)\), \(c=\cos(2\pi/5)\). Their common vacuum spatial eigenvalue is \(\lambda=\kappa_0\epsilon^2(2-2c)\). Write \(t=1-\lambda/C\) and \(b_n=m_n/\sqrt{\epsilon^2+m_n^2}\). Linearizing about the held state gives

\[
D_C=\lambda(1-2\gamma b_n),\qquad
D_N=\lambda(1-2\gamma b_nt^2)+5\beta m_n^4t^2.
\]

These stiffnesses enter the four-tick transfer in R125. The sextic curvature enters only the neutral clock. The filter alone already contributes \(2\gamma b_n\lambda(1-t^2)\) to the difference. Subtracting β=0 at fixed m isolates the sextic effect.

## Three scales of held field

Let Ω be the angular frequency per scaled time \(T_{\rm obs}=.2\epsilon n\) and \(H=\langle 1/(g_ng_{n+1})\rangle\). For \(m=O(\sqrt\epsilon)\), expanding the four-tick trace yields

\[
\Omega_N^2(\beta=1)-\Omega_N^2(\beta=0)
=5H\langle g^6\rangle\frac{m^4}{\epsilon^2}\,[1+O(\epsilon^2)].
\]

The multiplicative error follows by factoring out the curvature from the difference of the analytic squared-frequency functions. Both stiffnesses are \(O(\epsilon^2)\). The edge filter difference also gives an \(O(\epsilon^2)\) contribution to the scaled squared frequencies. The leading coefficient of momentum squared remains common on the two vanishing-field paths.

Define the isolated shift as the β=1 minus β=0 neutral frequency, divided by the common vacuum frequency. At A=.01 and d=1/ε, the measured spectral dependence was as follows.

* For \(m=A\epsilon\), the isolated shift falls from \(8.33\times10^{-8}\) at d=1 to \(5.16\times10^{-15}\) at 4096. The entire neutral-minus-charged difference there is \(2.89\times10^{-14}\). This is the soft limit at fixed normalized field.
* For \(m=A\sqrt\epsilon\), the isolated shift is \(8.66\times10^{-8}\) at d=128 and \(8.66\times10^{-8}\) at 4096. The limiting squared gap is \(5H\langle g^6\rangle A^4\). Although m vanishes, \(m/\epsilon\) diverges, eventually saturating the bond response. The required holding force decreases as \(\epsilon^{5/2}\).
* At fixed \(m=A\), the isolated shift reaches .977 at d=4096. Here the stiffness no longer scales as ε², so the exact spectral transfer was used. At sufficiently small ε the neutral frequency in scaled units grows as \(1/\epsilon\).

The spectral archive (`spectra.json`) includes signed A=.001,.01,.03,.1 on the two decaying paths and .001,.01 on the fixed path, with γ=.001 and zero. It uses 58-digit decimal arithmetic on the critical coefficients. These checks concern an externally held field. Whether an autonomous source selects any of these paths remains open.

## Can a finite record distinguish the clocks?

The trajectories used the nonlinear equations, both signs of the probe, and no response-dependent feedback. Each run started with equal current and previous probe amplitudes \(\pm\delta\epsilon\). We projected the difference of opposite launches divided by two onto the known spatial shape with unit coefficient for a unit launch. The projected record y contains 251 samples every .8 scaled units through time 200. We estimated Ω by fitting \(y_{j+1}+y_{j-1}=2\cos(.8\Omega)y_j\) by least squares.

The exact spatial reduction evolves five neutral coefficients and five real second-counter amplitudes. The two y directions preserve this real subspace and the counter average removes their cross terms. For a physical perturbation x, write \(x_n=g_nr_n\) and \(W_n=g_ng_{n+1}(r_{n+1}-r_n)\). With F the force after removing the critical linear on-site term, \(W_n-W_{n-1}=h^2g_n F_n\). This exact representation avoids subtracting stiff temporal terms at small ε. The spectral prediction independently propagates the four-step trace using the measured initial-slice convention.

Of 720 paired trajectories, 360 used \(\delta=10^{-5}\) and 360 used \(10^{-4}\). Their largest absolute frequency discrepancies from the tangent predictions were \(5.12\times10^{-12}\) and \(5.12\times10^{-10}\), respectively. The largest bound on physical deviation stayed below .101. A separate 40-case comparison with the untransformed microscopic scalar update at d=1,8 gave a maximum absolute projected discrepancy below \(9.33\times10^{-18}\).

We also tested the physical projection directly at \(\delta=10^{-5}\). For two calibrated tangent templates separated by maximum sample difference G, nearest-template classification is guaranteed against bounded sample error σ and template discrepancy E if \(G>2(\sigma+E)\). We used the larger measured finite-amplitude discrepancy plus \(2\times10^{-17}\) as E. The allowance is empirical. It is not a verified roundoff bound. The tolerances below apply to the final projection and assume a known initial phase, field, amplitude and observation time.

At A=.01, comparing β=1 to β=0 on the neutral clock alone, the maximum sample differences at d=1,8,32 were:

* For \(m=A\epsilon\), \(8.66\times10^{-11},1.78\times10^{-13},2.78\times10^{-15}\). At σ=10⁻¹² the test passes through d=2 and at 10⁻¹⁵ through d=32.
* For \(m=A\sqrt\epsilon\), \(8.66\times10^{-11},1.14\times10^{-11},2.84\times10^{-12}\). At σ=10⁻¹² it passes through d=32, and at 10⁻¹⁵ through the last trajectory scale d=256.
* For \(m=A\), the test passes at all sampled scales at σ=10⁻¹², and from d=32 through 256 at 10⁻⁹.

At fixed normalized field, the probe amplitude is proportional to ε and the isolated rate difference to ε². Their product explains the observed ε³ decline in physical record separation at fixed observation time. On the square-root path the rate difference remains finite while the physical record separation still falls linearly with ε. A failed threshold here does not exclude longer observations or another detector.

## A false positive for universality

An exploratory signed-field check exposed cancellation. When m is negative the filter and local curvature act in opposite directions. At d=1, bisection on the full four-step spectrum found \(m/\epsilon\simeq-.01679401503\) where the neutral and charged standing rates coincide. The isolated sextic shift is still \(6.62\times10^{-7}\). Giving both modes axial wavenumber \(.1\epsilon\) changes the relative split to \(-8.74\times10^{-7}\). At d=8 the zero moves to −.01662839. A single coincidence of two clocks at one momentum does not fix the dispersion.

Run `sh replay.sh`. detection.json (`detection.json`) records the isolated and total template gaps and pass flags at 10⁻⁹,10⁻¹²,10⁻¹⁵ in that order. validation.json (`validation.json`) gives d, field law, A, charged flag, β, maximum physical discrepancy and discrepancy divided by probe amplitude. The standing-mode reduction, holding force and phase references are explicit experimental assumptions.
