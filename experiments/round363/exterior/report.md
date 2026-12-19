# A localized source in the shared scalar rule

The primary test partially failed. At radii 75, 100 and 125 the spherically averaged radial gradient divided by E/(4πr²) was 0.999914, 1.003166 and 1.102331. The third result misses the predeclared 10% tolerance. The potential relative to −E/(4πr) was 1.000744, 1.000648 and 0.994204. The potential can look static while its gradient still changes appreciably.

## What was imposed?

A three-dimensional periodic lattice, five labels, the R362 three-term stiffness L with a gapless label mean and a displacement-dependent kinetic term exp(2 tanh q)p²/2. We launched a localized Gaussian superposition of gapped waves entirely in initial velocity. E is its initial kinetic energy summed over positions and averaged over labels. The predicted coefficient uses long-wave speed one. There was no fitted mass, prescribed radial potential or external forcing in the original law.

## What was computed?

Eliminating p from Hamilton's equations gives the following expansion for displacement q = εu + ε²v + …

    u″ + Lu = 0
    v″ + Lv = (u′)² − 2u Lu,    v(0) = v′(0) = 0.

The kinetic interaction supplies the quadratic source. Its spatial integral averaged over many free cycles is −E by equipartition of each harmonic mode. Thus the sign is predictable from the rule. The finite-time profile still depends on propagation and the packet spectrum.

We projected v onto the label mean and central spatial harmonic. For momenta i,j differing by K, let U = ωᵢ/ωⱼ + ωⱼ/ωᵢ. The real Fourier coefficient of the force divided by E is a sum weighted by the real Bloch overlaps and Gaussian amplitudes. Each pair contributes

    (1−U) cos[(ωᵢ−ωⱼ)t] + (1+U) cos[(ωᵢ+ωⱼ)t].

For each cosine of frequency s and neutral frequency k the response is (cos st − cos kt)/(k² − s²), with continuous limits. We averaged over the time window analytically. The sphere average multiplies each coefficient by sin(|K|r)/(|K|r). Opposite K are paired, so only real parts enter the sphere and the averages of opposite axes. The columns labelled axes use opposite-axis averages. The zero mode is retained. Direct time quadrature of the unsymmetrized forcing and retarded kernel agreed for five real coefficients to within 1.2 × 10⁻¹³ relative. This checks the response calculation using the same initial modes.

## Follow-up after seeing the miss

Increasing the period from 600 to 800 changed the outer gradient ratio by less than 0.000001. Increasing the spectral cutoff from 4.5 to 5 changed it by less than 0.000001. Moving the window center from 7 to 8 and 9 packet widths in time changed the ratio to 1.004125 and 1.000843. A transient near the outgoing wave is a better explanation than box size in this comparison. These later windows were exploratory. They do not replace the original score.

The test addresses the weak field of a prepared packet. It does not follow a second object, prove stability, derive three dimensions or measure electromagnetic bending. The uniform background response is chosen in the Hamiltonian. Reproduction uses bash remote.sh from a machine with SSH access to cloudml, g++, OpenMP, NumPy and SciPy.
