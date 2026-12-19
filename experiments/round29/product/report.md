# Can two fixed wave ports multiply unknown labels in one launch?

**One fixed pair of signed phase orders cannot multiply the full table. Fixed spatial tags can, with a designed mechanism that selects among several phase orders.** A local network constructed below recovers all 25 products modulo five and all 36 modulo six. It explicitly encodes the routing rule. No such routing has been shown in the earlier logarithmic medium.

## Two meanings of a tag

On $\mathbb Z_M\times\mathbb Z_p$, write $E_{s,r}(x,z)=\exp[2\pi i(sx/M+rz/p)]$. Launch two fields $A=e^{i\alpha}E_{1,a}$ and $Z=e^{i\beta}E_{B,b}$ with fixed spatial tags 1 and B and unknown residues a,b. Other initial data are uniform. We ask for the product as an actual output harmonic $(w,ab)$ at one fixed spatial tag w, without decoding the operands first in an external processor.

At any fixed observation time take the Fourier series of the output in the two launch phases. Its signed order $(m,n)$ counts phase turns, with conjugates contributing negatively. Translating by one site on each cycle shifts the initial phases by the corresponding character angles. For any deterministic translation-equivariant evolution with continuous phase dependence, changing variables in the phase Fourier integral shows that order $(m,n)$ carries exactly the spatial and internal characters
$$
(m+Bn\bmod M,\;ma+nb\bmod p).
$$
This holds for arbitrary observation time, including all paths and repeated interactions. The phase Fourier analysis is a proof device. A spatial filter generally receives several orders in one launch.

### Sharp obstruction at fixed phase order

Even allowing a constant output offset c, agreement requires $(a-n)(b-m)=c+mn$ modulo p. For each a the number of b solving this equation is at most $\gcd(a-n,p)$, with equality for every a if $c=-mn$. Hence the sharp maximum number of correct entries is
$$
H(p)=\sum_{j=0}^{p-1}\gcd(j,p).
$$
The offset-free choice $m=1,n=0$ attains the maximum. For a prime p this is $2p-1$. Examples include 3 of 4 modulo two, 9 of 25 modulo five, 15 of 36 modulo six and 240 of 2,304 modulo 48.

In fact at least p distinct affine orders are needed to cover a full prime table. Otherwise the product of factors $ab-m_i a-n_i b-c_i$ over k orders would vanish on the entire prime field grid. Its degree in each variable is $k<p$. Interpolating in each variable would force the polynomial to vanish identically, contradicting its leading coefficient one at $a^kb^k$. Thus a finite menu independent of p cannot cover arbitrarily large prime tables. This lower bound concerns support, not signal strength.

## When does a fixed spatial tag rule out products even with arbitrary orders?

The target is allowed by the translation rule for every pair exactly when
$$
\gcd(M,p/\gcd(a,p))\ \mid\ w-Ba\qquad\text{for every residue }a.
$$
For necessity set $b=Ba\bmod p$. The spatial rule gives $m+Bn=w+M\ell$, and the internal rule requires $a(w+M\ell-Ba)=0\bmod p$. This congruence has a solution precisely under the displayed condition. For sufficiency use any such $\ell$, set $n=a$ and $m=w+M\ell-Ba$. Then $ma=0\bmod p$ and $nb=ab$ for all b. This proves availability of orders. A field law could still assign them zero amplitude.

Equivalently for $d=\gcd(M,p)$ require $d\mid w-B$ and additionally $d\mid B$ if $p/d$ is even, or $d\mid2B$ otherwise. To see this, first take $a=1,2$ in the congruence, interpreted periodically. At two the divisor is d if $p/d$ is even and otherwise $d/\gcd(d,2)$. Conversely odd a give an even $a-1$, while for even a in the latter case the divisor loses at least one factor of two when d is even. At $M=2,p=4,B=w=1$, the pair $(2,2)$ is forbidden. At $M=p=6,B=w=3$ every pair is allowed. The coprime cycles in round 28 permit all products at the level of symmetry alone.

## Constructive exception with fixed spatial tags

For coprime M,p choose one signed exponent $m_j$ for each j by $m_j=j\bmod p$ and $m_j=w\bmod M$. Fix these before any launch. Add a uniform reference R. Let all three input arrays be unit oscillators with initial velocity i times their initial value, so they rotate together as $e^{it}$. At each site form
$$
d=Z(x,z+1)\overline{Z(x,z)},\qquad
P_j(d)=\frac1p\sum_{t=0}^{p-1}(d\,e^{-2\pi i j/p})^t,\qquad
F=R\sum_j P_j(d)(A\bar R)^{[m_j]}.
$$
Negative bracketed powers mean positive powers of the conjugate. This is a fixed polynomial in local fields and one neighbor. For clean inputs d equals $e^{2\pi i b/p}$, so the geometric sum selects j = b. The source then has label $m_b a=ab\bmod p$ and spatial tag w. Its signed order in the two input phases is $(m_b,0)$, changing with b. The phases need no external synchronization beyond the stated input law.

Start the output Y and its velocity at zero. Evolve
$$
Y_{tt}=(\Delta_M+\Delta_p-I)Y+F
$$
with unit nearest-neighbor second differences. For a pure output harmonic of squared frequency $\omega^2=1+4\sin^2(\pi w/M)+4\sin^2(\pi ab/p)$ its factor at time t is
$$
\frac{e^{it}-\cos(\omega t)-i\sin(\omega t)/\omega}{\omega^2-1}
$$
times the initial forcing, with the continuous limit at $\omega=1$. At $t=0.5$ the response cannot vanish since the real part of the Duhamel integrand $\sin(\omega(t-s))\cos(s)/\omega$ is positive for $0\le s<t$ and $\omega\le3$. This fixed one-way driven wave network has no reset or relaunch. The force already performs the multiplication through a built-in phase measurement and exponent selection. The output wave transports that answer. Backreaction and conservation of energy in a closed network are not assumed.

### Numerical tests

Use random global phases, integrate the output in physical space to time 0.5 and scan all p internal bins at the fixed spatial tag. With $(M,p,B,w)=(3,5,2,1)$ the exponent list is $(-5,1,7,-2,4)$. The decoder recovers 25 of 25. Replacing every exponent by one gives 9 of 25, saturating the bound. On doubling the step count from 16 to 32 and 64, the maximum clean magnitude errors against the analytic response are $5.32\times10^{-5}$, $1.33\times10^{-5}$ and $3.32\times10^{-6}$ or less. At $(5,6,2,3)$ the result is 36 of 36. The largest unwanted clean coefficient is below $8\times10^{-16}$ in both active designs.

With independent initial site phase errors on A and Z of Gaussian standard deviation 0.03, 0.10 and 0.25 radians the modulo-five totals are 500, 500 and 350 correct in 500 seeded trials per setting. At $(23,48,4,5)$ we verify the exponent identities for all 2,304 pairs without running the wave solver. The largest absolute exponent there is 547. High powers and a bank of p filters have substantial cost and phase sensitivity. The construction does not establish an efficient universal physical multiplier.

## Comparison with the noncommuting graph

On the earlier central extension let X increment x, and Y increment y while adding x to a central residue. The chronological composition $X^aY^bX^{-a}Y^{-b}$ adds $ab$ to that residue. The inputs here are repeated transformations. Generating them from unit moves takes $2(a+b)$ steps for nonnegative representatives. This operational encoding differs from preparing two unknown plane waves on an abelian translation group. Pairing a transformation with another through a commutator supplies a bilinear map, while multiplying two characters in one space adds their labels. An autonomous transducer between these input formats would itself require an implementation.

Run python3 run.py. The exact support enumeration checks 3,456 tag settings on cycle lengths 2 through 10, the fixed-order bounds are checked directly through p of 12, and 2,538 graph commutators are verified by stepwise composition. The synthetic wave tests and their controls use the same script.
