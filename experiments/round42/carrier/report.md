# Can a moving scalar pulse carry a distinguishable internal pattern?

Yes along W for a specially prepared weak excitation. After 600 ticks the center of the internal variation had moved 44.696 sites. The independently tracked scalar carrier had moved 44.773. Within five sites of the carrier we found 96.99% of the internal variation. Only 21.42% reached that region when the same perturbation traveled alone. A translated copy of the original spatial profile accounted for 93.24% of the final variation with the carrier and 6.52% without it.

The transverse X test failed. After 150 ticks, 0.44% reached the X carrier and about 90% remained near the launch site. The experiment establishes conditional transport in one direction. It does not recover an isotropic particle, closed circulation, or an internally generated preparation.

## How to measure the tag alone

Keep the round 38 real field, five residues, unit spatial steps and time step 0.2. X increments x, W increments w, and Y increments y and adds x to z modulo five. The same six-edge update applies to every site,
$$
u_{j+1}=2u_j-u_{j-1}+0.04\left[\sum_{a\sim i}u_j(a)-7u_j(i)+0.1u_j(i)\log u_j(i)^2\right].
$$
A connected commuting comparison graph replaces the Y shift with a shift by one only on a single Y seam near the far boundary. A full Y circuit advances z, keeping the graph connected, but the shift does not depend on x. Every local XY rectangle now commutes.

First evolve a reference scalar packet U identical across z. Its axial position is the unwrapped circular centroid of $U^2+\dot U^2$, using centered time differences. We run that reference even when it is absent from the test field. For every finite-amplitude test evolve the full five-residue real field independently. At each base site subtract the mean over z from both u and its time difference. Sum their squared deviations over z to obtain the internal weight. **The reference packet itself contributes zero internal weight.** Divide by $5\epsilon^2/2$ for comparison with the complex linearization. This normalization cancels in all reported fractions.

Use minimum-image distances on the periodic base. The core fraction counts only that internal weight within radius five of the reference position. The initial-position test uses the same radius around the origin. The gain is final total internal weight divided by its initial value, a diagnostic that need not be conserved. We track sample times every five ticks.

## Preparing a candidate with the same velocity

The two initial frames are at t = 0 and −0.2. For signed axial position q, squared transverse distance l and speed v = 0.4 let $\gamma=(1-v^2)^{-1/2}$. The launch uses $U=\exp[-0.05(l+\gamma^2(q-vt)^2)]a(\gamma(t-vq))$ with $a(0)=1$, $a'(0)=0$ and $a''=a(0.1\log a^2-1.3)$. The oscillator is used only at launch.

For a weak perturbation $\epsilon\,\mathrm{Re}[d\exp(iBz)]$ with $B=2\pi/5$, the tangent update has Y factors $\exp(\pm iBx)$ and on-site term $(-6.8+0.1\log U^2)d$. The tangent coefficient is singular at field zeros. We use a squared-amplitude floor of $10^{-100}$ in the logarithms, so the tangent runs are diagnostics near zeros. The finite tests use the actual nonlinear update, including harmonic mixing. Their conclusions do not rely on globally differentiating the force at zero.

In the continuous-base approximation the carrier contributes a quadratic transverse potential with coefficient $0.1^2$. In a uniform magnetic phase connection the lowest transverse Gaussian width parameter b satisfies $b^2=0.1^2+B^2/4$, with phase $-Bxy/2$. This follows by applying $\partial_x^2+(\partial_y+iBx)^2$ to the Gaussian. This motivates the W launch
$$
d=\exp[-(b(x^2+y^2)+0.1\gamma^2(w-vt)^2)/2]
\exp[iF\gamma(t-vw)-iBxy/2],
\qquad F=\sqrt{1+2b+0.1}.
$$
F is a trial carrier frequency motivated by the complex magnetic Gaussian. It does not solve the periodically varying real tangent equation exactly. No field constraint is imposed after the two starting frames. In the X launch, contract the X coordinate instead, replacing x by $\gamma(x-vt)$ in the envelope and w by its uncontracted value. The phase becomes $F\gamma(t-vx)-B(x+vt)y/2$. The connected commuting model also has its own ordinary trial with B set to zero in the spatial shape and F, keeping the same nonzero internal harmonic.

## Short and long tests

On a $30\times30\times31$ base, the 150-tick W test at ε = 0.01 gave 98.05% in the reference core with the carrier and 95.85% without it. The short interval is a weak discriminator. Repeating the carrier test at ε = 0.0001 and 0.04 gave 98.04% in both. In the corresponding X tests the fraction stayed below 0.5%. The commuting graph with its ordinary preparation gave about 87.1% in both directions.

The longer W test used a $20\times20\times121$ base, ε = 0.01, and 600 ticks. The packet did not cross the axial half-period. We also projected the final first internal harmonic and its centered time difference separately onto the unit-normalized spatial template above, translated to the reference center. The sum of squared projection magnitudes divided by total internal weight allows arbitrary overall phase and relative weights of the two quadratures. This tests spatial shape retention without requiring exact phase timing. The same template scores all comparisons.

* The matched launch on the arithmetic graph retained at least 96.34% in the tracked core over 121 samples. Its final total internal weight was 1.00686 times the initial weight. The tangent prediction gave 96.91% in the core and 93.07% in the template at arrival. The full nonlinear test gave 96.99% and 93.24%.
* Removing the scalar carrier but keeping the exact same added field moved the internal center only 38.180 sites. The terminal core and template fractions were 21.42% and 6.52%. Giving a stationary initial magnetic perturbation to the moving carrier yielded 49.73% and 8.05%. A simple proportional modulation $d=U$ gave 40.02% and 8.63%.
* On the connected commuting graph the identical magnetic preparation with the carrier gave 78.23% in the tracked core and 7.76% in the magnetic template. Total internal weight grew by a factor of 10.66. With a preparation adapted to the commuting graph, 84.04% reached the core and weight grew by a factor of 42.81. A poor projection on a magnetic template alone is not a failure to carry other kinds of information.
* Extending both transverse sides to 30 gave 97.09% in the core and 93.19% in the template. The internal center reached 44.706 and the reference 44.771. The arrival fraction in a separate radius-five region centered at the nominal launch-speed prediction, 48 sites, was 74.66%. The pulse and tag travel together more accurately than their launch speed predicts.

Run python3 run.py with a C++17 compiler. The results contain 31 experiments including tangent and finite-amplitude tests. In the output, axis 0 means X and 2 means W. Twist indicates the arithmetic graph. Preparation 0 is proportional, 1 adapts the spatial profile to the graph, 2 keeps the magnetic profile fixed, and 3 is initially stationary. Epsilon zero denotes a tangent calculation. Projection −1 denotes an unmeasured sample. The domain, detector and launch are supplied. The time horizon cannot establish indefinite attachment or nonlinear stability against arbitrary perturbations.
