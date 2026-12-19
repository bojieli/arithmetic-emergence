# Additional diagnostic for the uniform response

This diagnostic was designed after the first eleven localized cases and after the derivative pilot. It uses the recorded derivative histories and a separate single-mode calculation. It does not change the main tests. R107 reports a close low-band correspondence between uniform clock shifts and monochromatic frequency. We ask which part of that correspondence is exact, and whether assigning the same energy to a spread of wave numbers changes the result.

Let $G_n$ be the uniform ordinary zero-mode shape normalized to average one. For a single exact vacuum angular mode with two-slice action $A$ and forward frequency $\Omega$, apply the matched phase identity for four ticks to the ordinary perturbation $\Phi G_n$. Starting each wave with the unperturbed two slices gives

$$
 \chi=\frac{\partial\Omega}{\partial\Phi}\bigg|_{\gamma}
       -\frac{\partial\Omega}{\partial\Phi}\bigg|_{0}
 =-\frac{\gamma}{4A}\sum_{n=0}^3 G_n H_n.
$$

The change of the eigenvector at launch introduces a bounded endpoint term. In the overlap projected on the forward mode, the two endpoint contributions cancel over a period, since the period transfer preserves the symplectic form and the unperturbed mode returns up to a unit complex factor. This formula can also be obtained by differentiating the Floquet eigenvalue equation and projecting with the left eigenvector. The $\gamma=0$ derivative vanishes for this isolated branch. It reverses checkerboard parity and has zero projection on the original mode.

Independently compare the density formula with the monodromy derivative in lapse.py for each of the actual launch wave numbers. Compare the normalized ratio $-\chi/(\gamma\Omega)$ on the low branch with two larger wave numbers $q=0.25,0.55$ radians per site in each harmonic. Use the same full integer stencil. A difference over 5% from one on the larger wave numbers would rule out exact proportionality outside the low band. It would not determine whether the deviations are measurable with a given detector.

For a localized wave, average $G_n H_n/(A\Omega)$ over every tick of each measured linear vacuum trajectory excluding the terminal sample, with $\Omega$ fixed to the launch carrier. Compare to the homogeneous single-mode ratio and to the externally driven phase factor inferred from the action-weighted field. Finally compare the nonlinear undriven aggregate $2\sum_n G_n b_n$ to the corresponding sum of the linear $H$ values. These comparisons test the error in using one carrier frequency to represent a packet. The product $A\Omega$ is a mode normalization, with no assumption that it is an exact conserved physical energy of a general packet.
