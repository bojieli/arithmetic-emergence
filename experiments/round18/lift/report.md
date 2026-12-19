# Can a finite loop generate a mass term?

Yes, with a squared commutator of two **physical first differences**. Its coefficient can be fixed in physical units. Expanding the square gives the very same inverse fourth power of the spacing as the imposed central spring in round 15. Ordinary positive hops with a bounded total dimensionless rate do not supply that power. There is also a prior obstruction. Common moves of a tied pair cannot sense its relative label at all.

## Which paths are available?

A site is $(x,y,w,z_1,z_2)$ with integer base coordinates and two residues modulo p. Let X increment x, W increment w and Y increment y while adding x to both residues. On the mode
$$
u=e^{i\theta(z_1-z_2)} f(x,y,w),\qquad \theta=2\pi j/p,
$$
every word in these generators and their inverses acts on f exactly as an ordinary translation. This follows step by step from invariance of the difference. No polynomial in those moves can separate the harmonics, at any coefficient or word length. The common graph has disconnected relative labels.

Add access to V, a move that increments y and adds x to the first residue alone. We allow it inside a path comparison without making it an independent kinetic hop. This is additional microscopic structure. Write moves as pullbacks so that XV reads the field after X followed by V. Let Z increment the first residue. Then $XV=ZVX$, while $XY$ and $YX$ differ by a common central increment. All moves are unitary on counting measure.

## Construction with a fixed physical coupling

Measure time in length units with neutral speed one. Put $D_A=(A-I)/h$. Use ordinary kinetic energy in time and the following positive spatial quadratic form, omitting a common factor of one half,
$$
\sum_{A=X,Y,W}\|D_A u\|^2+\ell^2\|[D_X,D_V]u\|^2.
$$
Here $\ell$ is a fixed length. The commutator is $(XV-VX)/h^2=(Z-I)VX/h^2$. Since Z commutes with VX, its squared norm adds precisely the operator
$$
\ell^2(2I-Z-Z^{-1})/h^4 .
$$
This identity holds on arbitrary fields before taking a continuum limit. The same result follows by dividing a unit plaquette difference by its physical area and squaring. Both prescriptions choose a second derivative energy. The normalization and the extra length remain dynamical assumptions. In particular $\ell=h$ gives ordinary loop hopping and loses the finite mass.

Take $ph^2=A_0$ fixed and $B=2\pi j/A_0$ for fixed j. The wave then has
$$
\omega^2=4h^{-2}\sum_i\sin^2(hk_i/2)+4\ell^2 h^{-4}\sin^2(Bh^2/2).
$$
Its squared gap tends to $\ell^2B^2$ with absolute error at most $\ell^2 B^4 h^4/12$, by the fourth-order cosine remainder. The base group speed is at most one since $\sum_i\sin^2(hk_i)/h^2\le\omega^2$. Internal harmonics near half the period have frequencies of order $h^{-2}$, so this base speed bound does not impose a single microscopic time scale across the internal label.

## Sharp bound for ordinary closed paths

Suppose a loop translates only the relative label by $a_s$ units. Allow any positive sum of their graph energies with rates $c_s/h^2$, $\sum_s c_s\le C$. This includes path comparisons whose endpoints differ by this central translation. If $|a_s|\le M$, then
$$
0\le m_h^2=h^{-2}\sum_s c_s (2-2\cos(a_s B h^2))
\le CB^2h^2M^2 .
$$
For closed planar X,V words of length at most R, $M\le\lfloor R^2/16\rfloor$. With u positive horizontal and v positive vertical steps, their negative counts match. The vertical contributions to signed area differ by at most v times the horizontal range, bounded by uv, and $2(u+v)\le R$. Rectangles attain the bound at even lengths. More generally, mixing common and individual moves still gives an $O(R^2)$ bound for **base-independent** residue translations by evaluating them at the origin. A loop that adds a multiple of the starting x is not a uniform central translation.

For fixed R, a nonzero finite squared gap thus requires dimensionless total weight at least of order $h^{-2}$, equivalent to a physical hopping budget of at least order $h^{-4}$. Alternatively fixed total weight needs $R=\Omega(h^{-1/2})$. This is attainable. In units $h=1/m^2$, take a square of side m steps and rate $1/h^2$. Its squared gap is $4h^{-2}\sin^2(Bh/2)\to B^2$. The side has physical size $\sqrt h$ although its word length diverges. The conclusion concerns pure central translations at fixed harmonic. A magnetic Laplacian on an individual constituent has a different mechanism involving spatially varying phases and nonuniform eigenfunctions.

## What actually cancels?

The coherent difference $XV-VX$ cancels the common open displacement **before squaring**. In contrast, independent positive terms $\rho_s\|(U_s-I)u\|^2$ with integer base displacements $d_s$ contribute $h^2\sum_s\rho_s d_s d_s^T$ to the neutral acoustic matrix. A bounded trace forces total rate $O(h^{-2})$ over nonzero displacements. No choice of positive rates cancels that trace. For XV and VX each at rate $h^{-4}$ the squared speed along the diagonal is $4/h^2$. Pure central loops have zero base displacement and escape this constraint. After expansion the commutator square itself is a positive central graph hop with enhanced rate. No negative graph rate is needed.

## Reproduction

Run python3 run.py. Periodic integer-valued fields at periods 3, 5 and 12 give exact agreement of both operators at 21,442 sites and of their quadratic forms. Enumeration of all 68,844 closed X,V words of even lengths through ten attains maximal absolute areas 0, 1, 2, 4 and 6. Replacing V by Y preserves the relative label in every case. With $A_0=12$, $j=\ell=1$, at $h=1/64$ the ordinary unit loop gives squared gap 0.000066933, the commutator 0.2741556774 and the 32-step loop 0.2741541487. The continuum target is 0.2741556778. Frequencies use the exact harmonic formula evaluated in floating point. These tests concern a prescribed tied pair and do not derive its binding.
