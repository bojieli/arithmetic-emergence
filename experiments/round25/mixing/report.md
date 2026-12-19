# Can two incoming harmonics generate their sum?

Two pulses with internal windings 1 and 4 could not generate winding 5 by themselves. Their exact symmetry forbids it. Adding a third, stationary pulse with winding zero allowed winding 5 to appear. At its peak this channel carried 0.00449 percent of total intensity and 6.58 percent of the intensity outside the three launched harmonics. The same field law also generates other frequencies. This is a selective response, with no demonstration of a clean arithmetic gate.

## An exact obstruction

Keep a periodic internal coordinate with p samples. Let $z_j=\exp(2\pi i j/p)$. Two incident patterns $z^r$ and $z^s$ are multiplied by the same phase under a translation by p/d sites, where $d=\gcd(p,r-s)$. Each spatial difference commutes with this translation. The logarithmic acceleration $\alpha u\log|u|^2$ transforms under multiplication by a phase just as u does. If both the field and its velocity have that symmetry initially, the evolution preserves it. Every generated label must equal r modulo d. A sum r+s is therefore forbidden unless d divides s. This criterion restricts the allowed modes. It does not specify their amplitudes.

With p = 192, inputs 1 and 4 have d = 3. Both are 1 modulo 3, while 5 is 2 modulo 3. For 1 and 2 the common divisor is one. Label 3 can occur via two copies of 2 and a conjugated 1. Seeing a sum in that experiment alone would not establish a general addition rule.

## Where the seeded response comes from

Let a nonzero coherent seed S occupy harmonic zero. For small $q=(b z^r+c z^s)/S$, substitute $u=S(1+q)$ into the actual logarithmic force. Its nonlinear terms start with
$$
\alpha S\left(\tfrac12 q^2+q\bar q-\tfrac12\bar q^2\right).
$$
The first term contains a contribution $\alpha bc/S$ at r+s, including the phase of b plus the phase of c minus the phase of S. Other terms produce differences, a negative sum and doubled labels. Coinciding labels modulo p can add contributions. This expression concerns an instantaneous acceleration about a dominant seed. It is not a formula for the full amplitude after a collision.

To test the coefficient, take a unit seed of phase 0 or 0.73. Set $b=Ae^{0.4i}, c=0.8Ae^{-0.7i}$ with A from 0.2 down to 0.025. Fourier project the nonlinear acceleration and subtract its two single-input responses, adding back the seed-only value. For harmonic pairs (2,5), (1,4) and (−2,−5) the isolated coefficient at p = 192 agreed with the quadratic prediction to relative error below $10^{-9}$. For (−1,3) higher terms remain. The maximum discrepancy fell from 3.31 percent to 0.0501 percent as A fell eightfold. The script also checks periods 48 and 768. These 96 tests impose no extra product interaction.

## Let the pulses interact

Use the diagonal hopping model of the earlier phase-addition experiment. Axial spacing is h = 1/n. The circle has spacing $h^2$, period $p=12n^2$ and length 12. With a continuous Gaussian in two transverse directions removed exactly, the field obeys
$$
u_{tt}=\Delta_{\mathrm{diag}}u+\tfrac34\Delta_{s}u-(1+2\alpha-\alpha\log|u|^2)u,
\qquad \alpha=0.1 .
$$
A forward axial step shifts the internal sample by n/2. The backward step reverses both shifts. For a separate straight-step control there is no internal shift on the axial edges, and the internal Laplacian weight is one.

For the diagonal step, the initial phase pattern for label r at axial integer i and internal point j is $\exp[2\pi i r(j-in/2)/p]$. This compensates the fixed diagonal shift. Both incident packets have peak field 0.3 and axial centers −8 and +8, moving at nominal speeds +0.5 and −0.5. The optional seed has unit peak and remains initially at rest at zero. For peak a and label r use the rest frequency
$$
\omega^2=1+3\alpha-2\alpha\log a+4k\sin^2(\pi r/p)/h^4
$$
with k the internal Laplacian weight. Use the boosted Gaussian of the earlier collision study for each packet. Add initial data before time evolution. The solver evolves all p components, with log intensity floored at $10^{-100}$, fixed zero endpoints at ±30 and leapfrog step $h^2/4$. Measure every half unit through time 32. The diagnostic is squared Fourier amplitude integrated along the axial line, divided by the total integrated intensity. It is not an energy fraction.

| Incident labels | Sum | Peak fraction without seed | Peak fraction with seed |
|---|---|---|---|
| 1, 4 | 5 | Below 3 × 10⁻³⁰ | 0.00004488 |
| −1, −4 | −5 | Below 3 × 10⁻³⁰ | 0.00004488 |
| −1, 3 | 2 | Below 6 × 10⁻³⁰ | 0.00000661 |
| 1, 2 | 3 | 0.00041077 | 0.00006939 |

At h = 1/4 the seeded (1,4) response peaked at time 20. At that time the neutral mode carried 86.50 percent of intensity, and all unlaunched labels together held 0.06823 percent. Seed plus 1 alone reached a maximum 5 fraction of $8.11\times10^{-8}$ because higher-order self mixing is possible. Seed plus 4 and seed alone both remained below $10^{-30}$ in that channel. Some other tested maxima occurred at the final observation, so they are window-limited.

## Checks

At h = 1/2 the seeded (1,4) peak was 0.00004538. At h = 1/4, halving the time step changed the peak from 0.000044876 to 0.000044859. Enlarging the domain to ±36 left it unchanged at recorded precision. Changing the seed phase by 1.2 radians gave 0.000044833. The straight-step control yielded 0.00004744. The selection mechanism follows from translation and phase symmetry and is compatible with either hopping model. In the principal h = 1/4 run relative energy drift stayed below $5.5\times10^{-7}$. All runs had relative total charge drift below $3\times10^{-13}$.

Run python3 run.py with pulses.cpp using a C++17 compiler. The configuration entries are n, inverse time-step factor, half-length, r, s, diagonal flag, seed amplitude, input amplitude, seed phase, nominal meeting time and input mask. Bit one selects r and bit two selects s. All 18 evolutions and 96 projections reproduced byte-for-byte.
