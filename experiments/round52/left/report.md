# Left translations preserve the low space. Can the wave rule perform them?

**The left generators give an exact multiplication action in the low space. They cannot be generated on arbitrary inputs by autonomous evolution of this homogeneous equation.** With external position-dependent control the answer changes. A radius-two stencil suffices for many composite periods on a known real harmonic, even where the full permutation would have to move information much farther. Its coefficients can become large. We distinguish permutation distance, synthesis on a restricted signal space and autonomous dynamics.

## The setting and the sign

Use coordinates modulo $(m,m,p)$ with p dividing m and group law
$$
(x,y,z)(u,v,t)=(x+u,y+v,z+t+xv).
$$
A commuting axial coordinate can be included without changing the distances below. Right X adds one to x. Right Y adds one to y and x to z. Left X adds one to x and y to z. Left Y adds one to y. Let S add one to z. A vertex permutation T acts on a field by $(T f)(v)=f(T^{-1}v)$. Paths below are written in execution order.

Use a stride q such that $p\mid q^2$ but $p\nmid q$. This condition is absent at prime p. In particular the $p=q=5$ transport study has no such obstruction to its short moves. The low space here is the **exact fixed space** of right $X^q,Y^q$ at zero large-scale momentum, in the first nontrivial central harmonic or its real sine/cosine pair. It is not a general band of moving envelopes. The two long moves commute. Their fixed space exists since the rectangle area $q^2$ vanishes modulo p.

Left moves commute with every right move and preserve this fixed space. The left path $X^a Y^b X^{-a}Y^{-b}$ gives $S^{-ab}$. The right path gives $S^{ab}$. A single right X or Y unit step changes the eigenphase of the opposite long step by a nontrivial $e^{\pm2\pi i q/p}$ and leaves zero projected power. In all nine tests, explicit projection after each prefix of the positive unit rectangle gave powers $(1,1,1,1)$ for the left path and $(0,0,0,1)$ for the right path. The code averages all distinct long translates of a normalized orbit signal on $m=p$. It also checks the signs of the final phases.

Let $g=\gcd(p,q)$ and $c=p/g$. A uniform right displacement preserves this harmonic fixed space exactly when both horizontal exponents are multiples of c. Rectangles made from such **composite** generators therefore produce only multiples of $\gcd(c^2,p)$ as central shifts. For $p=q^2$ these rectangles are trivial. For $(p,q)=(12,6)$ they can produce 4 modulo 12. In every case considered they miss the unit central shift. If a rectangle can be applied externally as a whole, it can supply S directly even though some internal stages leave the low space.

## Symmetry forbids autonomous left gates

Let F denote a fixed-time wave evolution on a pair of field frames. Because the graph uses right moves with uniform coefficients and one common sitewise force, F commutes with every left translation. This holds for the real nonlinear rule as well as for any composition of spatially uniform right translations, their sums, or time-dependent uniform rules. The low space need not be preserved by F for the argument to apply.

Take a unit-norm low input u in the real first-harmonic pair. If F approximates the left X gate on every input $L_Y^j u$, conjugating back by $L_Y^{-j}$ compares the **same** $F(u)$ to the p unit vectors $S^{\pm j}L_Xu$. Their mean is zero. The mean squared error is exactly
$$
\frac1p\sum_{j=0}^{p-1}\|F(L_Y^j u)-L_XL_Y^j u\|^2=\|F(u)\|^2+1.
$$
Consequently the worst relative error is at least one, even for a nonlinear synthesis. The Y gate has the same obstruction after exchanging X and Y. The result assumes a common readout time and no fixed noninvariant reference. A spatially encoded controller, a selective observation or a prepared gate apparatus changes those assumptions.

The completed central word commutes with the left action. The symmetric autonomous equation also respects $(x,y,z)\mapsto(x,-y,-z)$, which conjugates S to its inverse and preserves the real pair. Hence it cannot generate a prescribed non-self-inverse $S^k$ on the entire pair at one fixed time. This last obstruction does not apply to an externally oriented sequence of right moves. A preloaded product being preserved by evolution remains a different test.

## How far does a left gate move data?

Translation invariance of the right-edge metric reduces the distances to
$$
d(v,L_X v)=d(1,(1,0,y)),\qquad d(v,L_Y v)=d(1,(0,1,-x)).
$$
Using only long moves, neither endpoint is reachable since $g>1$. On the mixed graph assign one tick per edge, short or long. Separately assign lengths h to short moves and $H=qh$ to long moves. The latter shortest paths have exactly the short-only metric in h units since every long edge is replaceable by q unit steps. The breadth-first checks use $m=p$, with a second $m=4p$ check for $p\le16$.

|p|q|Maximum left X hops|Mean hops|Maximum central hops over shifts|Maximum left X path length / h|Controlled row circuit layers|Restricted stencil radius|
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|2|3|2.50|4|5|9|3|
|8|4|5|3.75|6|7|15|3|
|9|3|5|3.67|6|7|21|2|
|12|6|7|4.83|8|9|19|3|
|16|4|7|4.75|8|11|21|2|
|25|5|7|5.48|8|13|29|2|
|36|6|9|6.39|10|17|29|2|
|49|7|9|6.96|10|19|33|2|
|64|8|11|7.53|12|23|33|2|

A unit central shift costs four mixed hops in all these cases. The maximum left X hop counts in the second box agree with the first. These metrics describe how far a sample must be available to implement the full permutation. They do not give a dynamical transition probability.

For $p=q^2$ a mixed path of n steps has horizontal coordinates and increments decomposable into short and q times long terms. In the signed area $\sum x\,\Delta y$ the long-long contribution vanishes modulo $q^2$. The remaining contributions have magnitude at most $(2q+1)n^2$. Reaching a residue near half the period therefore needs $\Omega(\sqrt q)$ hops. For the physical-length metric the analogous short-only bound is $\Omega(qh)$. Upper bounds follow from the circuits below, using short-only rectangular areas with sides at most q for the physical-length bound. The worst hop count is thus $\Theta(\sqrt q)$ and the worst physical length is $\Theta(H)$. For fixed p,q and shrinking H the latter vanishes.

### A controlled parallel circuit

Set $t=\lceil\sqrt q\rceil$. A desired shift $0\le z<p\le q^2$ decomposes as $a_0+t a_1+q a_2+qt a_3$, with each $0\le a_i<t$. Use this for $z=y\bmod p$. For a fixed vertical side b in $(1,t,q,qt)$, apply a horizontal row-dependent right shift $a_i(y)$, a vertical right shift b, the opposite horizontal shift evaluated on the original row $y_{\rm current}-b$, and the opposite vertical shift. The net effect is $a_i(y)b$ on z. Each stage is a permutation. A row-dependent shift by up to $t-1$ is a sequence of parallel cyclic shifts on selected rows. The vertical legs use unit or stride-q shifts. Four such rectangles and a final right X give left X. The column version with exchanged axes gives a central shift $-x$ followed by right Y, yielding left Y. The implementation checks every coordinate on the p-cell including seams. The counted depth is an upper bound with externally selected whole-row or whole-column permutations and synchronous updates. A cyclic shift layer is not a layer of independent pairwise swaps. No claim is made that these intermediate stages preserve the low space.

## A shorter construction on a known real harmonic

For a fixed fiber write $f(z)=A\cos(Bz)+C\sin(Bz)$, $B=2\pi/p$. Whenever $\sin(Bs)\ne0$,
$$
f(z-d)=\cos(Bd) f(z)+\frac{\sin(Bd)}{2\sin(Bs)}[f(z-s)-f(z+s)].
$$
A left X output at $(x,y,z)$ needs $f(x-1,y,z-y)$. The unshifted tap is the ordinary negative X neighbor. For the two other taps follow right $Y^{\pm q}X^{-1}$ from the output. Long Y invariance converts those observations into $f(x-1,y,z\pm q)$. This gives radius two for $c>2$. For left Y the corresponding paths are $X^{\pm q}Y^{-1}$ and the interpolation starts from $f(x,y-1,z-x)$. The needed target is $f(x,y-1,z)$. For $c=2$ the sine denominator vanishes. The three-edge paths $Y^{\pm1}X^{-1}Y^{\mp1}$ supply offsets $\pm1$ instead. Exchanging axes works for left Y.

The radius is optimal for a single-frame local read of this signal class. At $(0,1,0)$ take the low sine signal supported on $x=-1\bmod g$, $y=1\bmod g$ with value $\sin[B(z+y-1)]$ there and zero elsewhere. It is long-invariant since $p\mid gq$. It vanishes on the entire one-hop ball. When $c=2$ it also vanishes on the two-hop ball, since a long Y offset changes phase only by a multiple of π and a single short Y offset cannot reach the required y class. Yet left X must return $\sin(-B)\ne0$. The code exhausts each smaller ball and tests both reconstructions on nonconstant low fields, with maximum error below $2.4\times10^{-15}$.

The bounded-radius formula has a price. At $p=q^2$ the worst absolute coefficient sum grows as $\Theta(q)$ from $1/\sin(2\pi/q)$. More generally take the preceding witness centered at $y_0$ nearest $p/4$ instead of 1, replacing $y-1$ by $y-y_0$. The desired signal at $(0,y_0,0)$ has magnitude near one. On an n-hop ball its magnitude is bounded by
$$
\frac{2\pi}{q^2}\big[(2q+1)n^2+qn\big]
$$
from the same area estimate and $|y-y_0|\le qn$ on a lift. Any exact local read with an input-independent sup-norm Lipschitz bound must distinguish this signal from zero. Its gain must therefore be at least of order $q/n^2$. With bounded gain, $\Omega(\sqrt q)$ hops remain necessary. The row circuit achieves this order with permutations.

The interpolation requires known position, phase, harmonic content and tunable signed coefficients. It need not act correctly on other harmonics created by a real logarithmic nonlinearity. These constructions show what local control could implement. They do not supply that control from passive homogeneous propagation.

Run Python 3 on run.py. It uses only the standard library. Results include all distances per residue, low-space projections, reconstruction errors, layer counts and larger-box controls. W is suppressed because it commutes with every move and cannot shorten one of these transverse routes.
