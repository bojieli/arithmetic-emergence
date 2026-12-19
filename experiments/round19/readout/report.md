# Can a paired rotor reveal multiplication?

**A relative clock can reveal its own period while hiding which rectangles multiply.** With a perfectly tied pair, even complete relative field histories leave some non-isomorphic graphs indistinguishable. A finite-binding contact measurement can recover an unsigned flux under specific assumptions. A single calibrated joint harmonic outside the relative sector can recover the signed product using common paths alone.

## Indistinguishable connected graphs

Use integer coordinates x,y,w and two residues a,b modulo $p\ge3$. The unit base moves X,Y,W advance their respective coordinates. Y also adds x to both residues and W adds $g(x)$ to both. S increments a alone, furnishing the central spring from round 18. Include the inverses. Take either $g(x)=cx$ or $g(x)=x\bmod 2$. No individual spatial path is allowed.

The observer can prepare and read arbitrary fields of $(x,y,w,a-b)$ and apply common moves. S appears through the symmetric spring in the dynamics. On this subspace, X,Y,W act by ordinary translations and S acts by one relative step. Thus the wave operator
$$
I+h^{-2}\sum_{A=X,Y,W}(2I-A-A^{-1})+h^{-4}(2I-S-S^{-1})
$$
is identical for all g. Any pointwise nonlinearity preserving this subspace gives the same conclusion for unique evolutions. A hidden coordinate cannot be inferred by varying the initial relative waveform. Even if the observer knows that the XY loop shifts both labels by one, the data contain no information on XW.

These graphs are connected. XY followed by the inverse X and inverse Y generates the common unit shift, while S supplies the other independent label. For $p=12$ the graphs with $c=0$ and $c=1$ have respectively 20 and 16 simple four-cycles through **each** vertex. Indeed, returning the base coordinates requires balanced letters, and a nonzero S imbalance cannot return the relative label in four steps. A simple square therefore uses two commuting directions and their inverses. Each commuting pair supplies four unoriented cycles through a vertex. Five of six pairs commute for zero c and four for unit c. This invariant excludes even an unlabelled graph isomorphism. Both examples have nontrivial XY arithmetic.

A signed XW rectangle of sides m,n shifts both residues by
$$
z=n[g(x+m)-g(x)]\pmod p .
$$
The linear model gives $cmn$. The parity model from $x=0$ gives $n(m\bmod2)$. One unit square agrees with $c=1$ and a two-by-one rectangle separates them. This is a test of a proposed family. No fixed finite set of local probes certifies global linearity for arbitrary g, since g can be changed at an unvisited argument.

## Finite binding changes the answer

Consider separately the round 18 two-body Hamiltonian, with only an XY twist c and opposite characters $r,-r$. Write $B=2\pi rc/p$ and use relative position d, contact attraction U and fixed center momentum K. The nearest-neighbor coefficients along x,y,w are
$$
-2\cos((K_x-Bd_y)/2),\quad -2\cos((K_y+Bd_x)/2),\quad -2\cos(K_w/2).
$$
The potential is $-U$ at the origin. Reflection $d\mapsto-d$ intertwines B with $-B$ at the same K and fixes the contact vector. All contact-to-contact amplitudes agree for the two signs, including the propagator with the symmetric rotor spring added. This argument concerns probes initiated and detected at contact.

At zero K, the fourth contact moment $M_4(B)=\langle 0|H_B^4|0\rangle$ satisfies
$$
M_4(B)-M_4(0)=-128(1-\cos B).
$$
In $H_B^2|0\rangle$ only the four xy diagonal sites change, each from 8 to $8\cos(B/2)$. Taking the squared norm proves the identity independently of U. For the first harmonic, the inverse is $|c|_p=p\arccos(1+[M_4(B)-M_4(0)]/128)/(2\pi)$ in the range $[0,p/2]$. This assumes a known neutral reference and calibrated time evolution. For a wave with stiffness $A=\alpha H+\beta I$ and known coefficients, the contact cosine history gives $\langle A^j\rangle$ by derivatives of orders $2j$ at zero with alternating signs. Binomial inversion through order eight gives $M_4$ if $\alpha\ne0$. This can be ill-conditioned. The change for one unit is only $256\sin^2(\pi/p)$. The finite-binding result rules out extending the tied-pair blindness to all contact data.

## A minimal extra measurement

Allow preparation of a joint character $\exp(2\pi i(ua+vb)/p)$ and comparison of two common paths, X then W blocks and the reverse ordering. Compare their complex amplitudes at equal time, with a common reference and calibrated orientation. The relative phase is $\exp(2\pi i (u+v)z/p)$. This requires a new preparation and a phase-sensitive readout. Neither path separates the constituents. If S is read only through its spring, the spring contributes the same energy on both paths.

For multiple harmonics let $q_j=u_j+v_j$. A shift is invisible iff $q_j z=0\bmod p$ for each j. By the integer gcd identity the kernel has size $\gcd(p,q_1,\ldots,q_s)$. Opposite characters always fail. Equal characters cannot distinguish a half-turn for even p. One extra joint character $(2,-1)$ is sufficient for all p and is minimal in the number of added characters. A real cosine alone retains the sign ambiguity. An absolute sign requires fixing the phase reference against conjugation. These statements concern measurements of an unknown shift, without assuming its value from a known model.

For charge one round the measured angle in units $2\pi/p$ to the nearest residue. Errors strictly below $\pi/p$ are correctable and the midpoint is ambiguous. At fixed phase noise, increasing p worsens resolution. The clean checks recover all 11,132 signed rectangle outputs for the linear family at five periods. The simulator uses individual common steps, and the decoder takes only the phase and p.

## Noise experiment

Draw the coefficient uniformly modulo p and use a unit XW square, so each possible shift is equally represented in the sampling law. Independently conjugate each phase with probability 0.15 and add Gaussian angle error with standard deviation 0.03 radians. For repeated observations, fold each unit phasor into the upper half-plane, take the direction of the sum and restore the sign by majority of original imaginary signs. This estimator can be biased near 0 and $\pi$. Results give exact signed recoveries in 6,000 synthetic trials per row.

|p|Single|Plurality of 11 rounded answers|Folded estimate from 11|
|---:|---:|---:|---:|
|12|5,283|5,990|5,990|
|48|4,986|5,984|5,986|
|192|2,156|3,695|5,534|

At 50% conjugation, the likelihoods for z and $-z$ coincide even after infinitely many repeats. Under the uniform prior any signed decoder succeeds with probability at most $(p+\gcd(2,p))/(2p)$, by counting inversion orbits. The folded estimator gives 2,779 of 6,000 at period 192 with the same Gaussian noise. A fixed unknown reversal of the apparatus likewise needs an external orientation standard. These are simulated data and the reported frequencies refer to the specified noise law.

Run python3 run.py to reproduce results.json. Besides inversion and noise, it checks 51,840 projected edges and enumerates four-cycles directly. A sparse recurrence computes contact moments through order ten at U = 16 for all harmonics of periods 11, 12 and 48 at three momenta. The maximum relative discrepancy on sign reversal, with unit denominator floor, is $4.2\times10^{-16}$ or less. The unsigned inverse recovers all 71 residues up to sign. The fourth moment identity holds within $2.8\times10^{-11}$ absolute error.
