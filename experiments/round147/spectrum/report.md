# Why equal disturbance amplitudes do not imply equal risks

The strongest result in R146/background was obtained with signs varying from site to site. We held physical displacement RMS at 10⁻¹¹, with zero additional momentum, and changed the pattern instead. Every test here uses 2 × 2 modulo five. An input phase of zero or π/3 for the disturbance is fixed before evolution. These inputs are deliberately narrow in frequency. They are not sampled from a natural noise distribution.

Write the second counter harmonic of the clock as ψR(w). With zero coupling the transverse template ψ is an eigenvector, and a perturbation in the same template with axial factor exp(i jδw) propagates as one scalar coefficient B(t) multiplying that factor. Here δ=2π/5 and j is 0, 1 or 2. The measured intensity is

    |R|² + |B|² + 2 Re[conjugate(R) B exp(i jδw)].

The detector reads the first harmonic. A disturbance with j=1 mixes the clock directly into the very channel that would report a product. With the interaction disabled it gave peak simultaneous relative contrast about 1.39 × 10⁻⁹ from times 26 through 31. The uniform and j=2 disturbances stayed below 2 × 10⁻¹⁵ over this interval. The independent reduced solver in transfer.cpp propagated the one-dimensional projected clock and a separate coefficient. Given measured window positions, it matched all six free clock perturbations across all three windows within 10⁻¹⁵ through time 40.

At γ=.032 and the higher contrast cutoff the two j=1 launches gave 2 and 1, both wrong. Their neutral readings gave 4. A perturbation of the mean directly triggered the neutral detector with the interaction off. The other tests demonstrate that the detector's frequency response matters at least as much as the specified RMS. The Rayleigh quotient of the free spatial stiffness, saved per case in scores.json, differs across shapes. Equal displacement power does not ensure equal energy.

In log.txt the first four fields are perturbation index, phase, coupling and cutoff multiplier. The next fields are peak simultaneous clock contrast in the encounter interval and number of frames with all reference gates open. The two tuples give first label, number of erroneous unanimous readings and joint pass for intensity and neutral detection. Five denotes silence. The comparison of R147/agreement uses the same records with an extra joint channel gate.
