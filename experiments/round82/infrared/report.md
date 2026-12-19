# A large growth factor with exactly zero spatial mean

Suppressing the spatial average improved the driven gradient in two small boxes. Does this rule out growth of large-scale perturbations? To isolate a different mechanism we set the drive to zero. We use the tuned law with time step h = 0.19671567867310397, nearest weight 0.25, fifth-hop weight one and identical counters. Both initial slices are the checkerboard with peak 84.7944954564049 times 1+ε, plus a small spatial sine with one full period along x.

## Exact reduction

In the transverse directions let the amplitudes depend only on the parity of y+w. Write the two amplitudes as a(x), b(x). The map b(x) = −a(−x) holds initially. Reflection of x and translation by one transverse site preserve the counter-neutral Laplacian, and the onsite force is odd, so the relation persists. The mean vanishes identically. The transverse acceleration on a is 5(b−a). The two x differences have the original weights. In direct.cpp we store only a. In parity.cpp we store both and compute the original differences independently. Both are exact restrictions to particular initial data on a three-dimensional periodic grid. They do not sample unrestricted three-dimensional noise.

## Linear prediction

Let U denote the alternating amplitude and x the coefficient of the added sine. Its spatial eigenvalue λ at period N is sin²(π/N)+4 sin²(5π/N). The centered recurrences are

    U_next = 2U − U_prev + h² U (0.2 log |U| − 16)
    x_next = 2x − x_prev + h² x (0.2 log |U| − 0.8 − λ).

Initial x is one on both slices. For ε = ±0.001, 24,576 ticks give peak linear gain below 1.05 at period 600 and above 10¹¹ at 6000. The latter cannot be used as a finite-amplitude prediction after nonlinear terms become large. At exact tuning the tested sine gains stay below 1.004. The spectrum survey preceded the nonlinear forecast.

## Nonlinear test

We froze a 12,288-tick interval at two sine amplitudes, 10⁻⁷ and 10⁻⁸. All 18 peak projections agreed with the linear calculation to better than 0.036% relative. The 600-site gain remained below 1.05. At 3000 it was about 11,819 and 4,848 at negative and positive detuning. At 6000 it was about 256,500 and 328,000. The tuned and tenfold smaller offsets remained below 1.25 at 6000. The second implementation matched the linear predictions within 0.010% across nine cases. Its maximum observed spatial mean was below 6 × 10⁻¹⁷.

The longer records show a departure from proportionality to seed amplitude. For example, at N = 6000 and positive detuning the two peaks by tick 24,576 were both of order 11 in physical units. These are finite-time observations. They imply that removing the mean alone does not ensure robust propagation. A mode available in a longer period can amplify even without any source. No statement about typical initial conditions follows.

Run spectrum.py, run.py and check.py in that order with Python 3 and a C++17 compiler. The initial [survey](protocol.md) and [nonlinear criteria](nonlinear.md) are retained.
