# How much clock agreement forces area scaling?

A bounded nonzero frequency permits irregular refinement. At base period 12 a magnetic gap whose asymptotic upper and lower limits differ by a factor **strictly below $\sqrt5$** forces exact quadratic scaling. Equality admits a counterexample. Even without a uniform bound, convergence to one finite frequency on a set of resolutions of natural density one suffices.

## Classifying all coherent refinements

Use the marked group with integer base coordinates $x,y,w$, central residue $z$ modulo $p\ge2$, and central product term $xy'$. A block replaces every generator by $r$ parallel steps. Write $P(n)$ for the period at spacing $h_0/n$, with $P(1)=p$. Assume a single period at every positive integer n and faithful substitutions for every $n\to nr$. The block scales the central commutator by $r^2$, so the order test from round 14 is
$$
P(nr)/\gcd(P(nr),r^2)=P(n).
$$
The base scales injectively. This order test suffices, and compositions agree.

**Classification.** Choose for each prime $\ell$ absent from p an exponent $d_\ell\in\{0,1,2,\ldots,\infty\}$. Set all other exponents to zero. Write D for this formal prime product and interpret its gcd with a finite integer using minimum exponents. Then all solutions, uniquely, are
$$
T(n)=\gcd(n^2,D),\qquad P(n)=pn^2/T(n).
$$

Indeed the valuation of $P(n)$ at $\ell$ cannot change when refining by a factor prime to $\ell$, so it depends only on $e=v_\ell(n)$. Consecutive valuations satisfy $a_e=\max(0,a_{e+1}-2)$. A positive term forces increments of two thereafter. An initially zero sequence can stay zero forever or first turn positive at step j with value 1 or 2. Thus $a_e=v_\ell(p)+2e-\min(2e,d_\ell)$ with $d_\ell=2j-a_j$ in the delayed case and $\infty$ for permanent omission. Conversely these sequences satisfy the order test prime by prime. D records every freedom in this marked model.

## Which gap is being measured?

Take the lowest nonzero internal-sector frequency of the round 11 linearized wave with $\omega^2=\lambda(\lambda+2)$. Use fixed acoustic units, so $\Omega(n)=n\omega(P(n))/h_0$. Its neutral long-wave speed is $\sqrt2$. Put $C=\sqrt{4\pi/p}/h_0$. With $q=P(n)$ and $a=22/(7q)$, the round 11 spectral bounds give
$$
T(n)\frac{1-a^2/6}{1+2a}\ \le\ \Omega(n)^2/C^2\ \le\ T(n)(1+a).
$$
In detail, the commutator lower bound and Gaussian trial upper bound give $s/(1+s)\le\lambda\le 2\pi/q$ where $s=2\sin(\pi/q)$. Use $\sin x\ge x-x^3/6$ for the lower estimate and $\pi<22/7$ on the correction factors. The lower estimate is positive for every $q\ge2$. Thus there is a uniform positive floor, and $\Omega(n)^2/C^2$ approaches T in relative error whenever $q\to\infty$. No separate normalization of each clock is allowed.

The relative clock of round 15 gives a second application. Under its imposed stiffness, $m_1=2(n/h_0)^2\sin(\pi/q)$, so $m_1/[2\pi/(p h_0^2)]=T(n)\operatorname{sinc}(\pi/q)$ with $\operatorname{sinc}(x)=\sin(x)/x$. The same classification applies with frequency ratios D in place of $\sqrt D$. These conclusions are conditional on the dynamics and units. A gap alone establishes no transport or time dilation law.

## Sharp distinctions

* **Uniformly bounded gap.** This holds exactly when D is an ordinary finite integer. Indeed any finite divisor of D is realized as a divisor of T by taking n a multiple of it. For finite D the limiting values of $\Omega/C$ are exactly $\sqrt{\gcd(b^2,D)}$ over residues b modulo D, by periodicity and the bound above. The extreme values are 1 and $\sqrt D$. For infinite D the limsup is infinite and the liminf remains 1, by the bound and the sequence of powers of any prime dividing p.
* **Sharp threshold.** Let L be the least prime absent from p. Any asymptotic upper-to-lower gap ratio strictly below $\sqrt L$ forces $D=1$. The choice $D=L$ attains the boundary. At $p=12$, $D=5$ gives periods $12n^2$ off multiples of five and $12n^2/5$ on them. The squared normalized frequency lies in $[0.999968,1.000016]$ at 128 and $[4.999968,5.000016]$ at 640. A single nested sequence may see only one branch.
* **Finite limits along powers.** For fixed $b\ge2$, $\Omega(b^j)$ has a finite limit iff all primes dividing b have finite exponents in D. In that case T stabilizes at $\prod_{\ell\mid b}\ell^{d_\ell}$, and the normalized gap tends to its square root. Otherwise T diverges. Thus finite limits separately on every power sequence allow infinitely many anomalous primes. For example at $p=12$ take exponent one at every prime above three. Then T is the product of distinct primes above three dividing n, fixed on each power sequence but unbounded on squarefree integers. Requiring a *common* limit on prime powers forces $D=1$, since primes in p already give ratio one. A finite list of tested bases can miss an anomalous prime outside the list.
* **Agreement almost everywhere.** Suppose the gap tends to a finite value along a subset of natural density one. For any fixed prime $\ell$, arbitrarily large n coprime to $\ell$ have both n and $\ell n$ in the subset, since each exclusion removes density zero. Bounded gaps there force bounded T and hence diverging periods. Therefore $\Omega(\ell n)^2/\Omega(n)^2$ tends to one there, while the exact T ratio is $\ell^{\min(2,d_\ell)}$. Every exponent must vanish. This allows arbitrary exceptional resolutions of density zero.

All implications use the full family of arithmetic embeddings even if the gap is observed only on a subset. A single chain has less information. For example on successive powers of five alone one may take $P(1)=12$ and $P(5^j)=12\cdot25^j/5$ for $j\ge1$, giving a single finite limit different from C.

## Verification

Run python3 run.py. The code enumerates assignments on all divisibility edges through resolution 20 directly from the order test. For base periods 2, 5, 12 and 35 it finds respectively 3,645, 10,935, 729 and 3,645 assignments. Each matches a unique truncated D dividing $\mathrm{lcm}(1,\ldots,20)^2$ and all admissible truncated choices occur. It also checks 100,000 embeddings across five families, including $D=125$ with successive defects 25 and 125 at powers of five, and $D=5^\infty$ with permanent omission. The saved bounds are exact rational enclosures rounded outward to millionths for the squared normalized magnetic gap. They use the analytic spectral bounds rather than a new eigenvalue computation.
