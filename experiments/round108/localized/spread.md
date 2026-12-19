# Can a conserved spectral energy improve the prediction?

This extension follows the first derivative pilot and all primary phase and trajectory measurements. The pilot shows a 5–7% excess of the uniform source over one carrier frequency times initial action. We test whether the extra response arises from the frequency spread of a finite packet. Define the energy before computing spectra. Keep the original primary metric forecast fixed.

Use the precise two initial slices of the vacuum linear problem. Block diagonalize the spatial operator by Fourier transformation in $y,w$ and Bloch transformation over length-five $x$ cells. For each spatial eigenvalue $\lambda$ of harmonic $r$ take the unit forward solution $p_0=1$ with $p_{n+4}=e^{-i\alpha}p_n$, $0<\alpha<\pi$, and $\Omega=\alpha/(4\tau)$. Decompose that launch component as $c_+p_n+c_-\bar p_n$. With $A=\mathrm{Im}(p_{-1})/\tau$ define two mode sums

$$
 A_{\mathrm{net}}=\sum A(|c_+|^2-|c_-|^2),
 \qquad E=\sum\Omega A(|c_+|^2+|c_-|^2).
$$

The second sum is the positive quadratic invariant in the selected Floquet branch of the linear problem. It is a convention-dependent quasienergy, with no assertion of equality to a unique nonlinear energy. It weights both directions positively. It needs the full initial packet spectrum. Use every transverse band and longitudinal Fourier indices within 12 of the carrier, with transverse indices within 12 of zero. Repeat with radius 9 and compare. Check spectral action against the actual derivative run. Compute the finite-time weighted density $\sum_{n,i}G_n H_{n,i}/N$ retaining interference of both frequency signs. Compare to the independently measured result. Target $10^{-6}$ maximum relative errors for net action and weighted density.

Compare the predicted spatial source against $E$ instead of $\Omega_{\mathrm{carrier}} A_{\mathrm{net}}$ with no other change, and test whether all 24 primary ratios fall within 1%. In the previously measured external fields, also replace the carrier frequency by $E/A_{\mathrm{net}}$ in the matched phase and translation impulse predictions using the action-weighted field from the linear simulation. Target 5% maximum error on the terminal signed $\gamma$ contrasts before making any claim of improved transfer. For the broad phase apply the same frequency replacement without altering the detector or the field integral. Keep failures. The first small case informs the hypothesis, so this is an exploratory correction with other cases available as checks.
