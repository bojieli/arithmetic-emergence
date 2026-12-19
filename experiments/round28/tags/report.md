# Can one launch report a sum without a menu of answers?

**A fixed spatial filter recovered every ordered triple from −3 through 3 in a simulation.** The earlier two-choice detector needed two candidate answers. This one searches all 48 internal harmonics. Giving the three input ports distinct spatial momenta lets the detector select the interaction among the ports independently of the integers carried on them.

## What enters and what is read

The square has two opposite left vertices and two opposite right vertices. Each left vertex connects to both right vertices. Give every vertex a spatial cycle of M sites and an internal cycle of p sites. A single complex field evolves by

$$\ddot u=(0.5G+0.25D_M+(p/12)^2D_p)u-(1.3-0.1\log|u|^2)u.$$

G sums neighbor differences on the square, and each D is a periodic second difference with unit coefficient. This is the previous logarithmic model with an added spatial factor. Spatial momenta affect propagation, even though their labels are fixed independently of the input numbers. A wave with spatial tag s and internal label r is

$$E_{s,r}(d,j)=\exp[2πi(sd/M+rj/p)].$$

Use M of 23 and p of 48. Start the left vertices at $1±A(xE_{1,a}+yE_{4,b})$ and the right vertices at $1±AzE_{2,c}$. The phases x, y and z have unit magnitude. Set $\dot u=i\sqrt{1.3}u$. The integers a, b and c can vary freely. Set A to 0.45 and read at time 16. These choices followed an exploratory scan of three amplitudes and several observation times on nine examples. The subsequent grid includes some of the pilot labels.

Take the right half-difference and project it onto spatial tag 7. Then find the largest absolute Fourier coefficient over **all** p internal labels. This decoder receives no a, b or c. Tag 7 is a fixed design choice, the sum of the three port tags, independent of the answer. There is no relaunch, feedback or intervention in this measurement. A p-periodic answer represents a residue. Ordinary signed addition requires a range without wraparound.

## Why the filter works

For a term in a weak-field expansion about the uniform oscillating reference, let $u,v,w$ now denote the net powers of x, y, z, counting conjugates negatively. Each term has spatial momentum $u+4v+2w$ modulo 23 and internal momentum $ua+vb+wc$ modulo p. Translation symmetry enforces this relation even when the input labels coincide.

Swapping left vertices changes both left input signs without changing the right readout. Swapping right vertices changes the right input sign and reverses the readout. Therefore $u+v$ must be even and w odd. Enumerating integers satisfying

$$|u|+|v|+|w|≤5,\qquad u+4v+2w=7\pmod{23}$$

with those parities leaves only $(1,1,1)$. Every contribution through fifth degree in this channel carries the desired internal sum. Ordinary inputs, self-products and the left intermediate cannot masquerade as the output at these orders. At degree seven other triples can enter, including $(5,1,-1)$. This expansion establishes selection near the uniform solution. It gives no lower bound on signal strength at a chosen time or guarantee at A of 0.45.

The cubic path itself is special. The signs on opposite vertices make the linear left and right disturbances stay on separate pairs. The local cubic product vanishes and a left-right pair cannot mix at second order. The even left pair with tag 5 can cross to the right and mix with tag 2. This forces the desired cubic response through spatial tag 5. Higher-order contributions can carry the correct sum by other paths. For a diagnostic intervention project out both signs of tag 5 at every acceleration step for **every** internal label. That intervention requires no knowledge of the sum.

## Results and controls

At one independently drawn phase triple per ordered input in $\{-3,\ldots,3\}^3$, all 343 sums won the full Fourier search. The median target magnitude was 0.000318 and the smallest 0.0000239. The strongest unwanted coefficient divided by the target had median 0.0147 and maximum 0.293. Blocking reduced the target more than tenfold in 342 cases. Without added readout noise, even a small residual can win a ranking. With the path blocked the strongest bin still gave the right answer in 229 cases.

Every tenth grid entry in lexicographic order gave a matched 35-case control set.

* Blocking tag 6 instead of 5 retained 94.8% to 102.1% of the target amplitude. Equal left tags gave only 17 correct because two copies of either left operand can enter the same channel. Removing all tags gave 5 correct.
* Increasing one square edge by 10% gave 31 correct. Without the reflection constraint the cubic phase order $(-1,2,0)$ also passes the spatial filter. Turning off hopping along the spatial cycle retained all 35 answers. In that limit the sites implement parallel phase samples. The added dimension supplies simultaneous phase diversity. These tests do not establish that propagation along it is necessary.
* Doubling the number of centered time steps from 16 to 32 per unit time retained all 35 answers. Seven of these cases were repeated at p of 192 with 64 steps per unit time. All seven retained correct readout and tenfold attenuation when blocked.

## Wider operands

With 80 triples sampled uniformly from the entire cyclic label set and fresh phases, only 68 gave the correct residue. The median target fell to 0.00000315. A follow-up test reused these same cases with M of 47, port tags 1, 10 and 3, output tag 14 and intervention tag 11. The same enumeration excludes every competing phase order through degree seven. The median largest competitor relative to the target fell from 0.103 to 0.0136 and 76 of 80 answers were correct. The median target stayed near 0.00000313. Spatial dispersion also changed in this test. The result is exploratory and four errors remain even without detector noise.

## Measurement limits

Assume independent Gaussian errors with standard deviation σ in each real or imaginary component at each right site. Normalized Fourier coefficients of the half-difference then have component standard deviation $σ/\sqrt{2Mp}$. Impose a detection threshold five times that value, counting abstentions as failures. Ten noise draws per grid case share the same underlying fields. At σ of 0.0005, 96.1% of live trials were correct and 0.26% of blocked trials passed threshold. At σ of 0.001, correct detection fell to 86.9%. Reducing noise also lowers this threshold, which can expose physically present residuals in blocked trials.

The detector assumes coherent sampling of both right arrays, 2,208 complex site readings at the default dimensions, plus external Fourier processing. The spatial copies cost resources even in one launch. There is no autonomous output amplifier or new source of arithmetic assumed beyond the encoded cyclic waves and the supplied interaction.

Run `python3 run.py` with a C++17 compiler. The embedded solver uses centered time stepping, a second-order start and a floor of $10^{-200}$ on squared magnitude inside the logarithm. The file `results.json` reproduced byte for byte across two runs.
