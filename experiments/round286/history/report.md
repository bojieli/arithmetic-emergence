# No fixed number of visible time slices closes the projected dynamics

For the R250 interaction, observing every spatial location at a single counter label can leave two different future signals compatible with an arbitrarily long observed history. The construction uses a family of growing periodic boxes. It also works in a commuting control. The mechanism is a relative phase that only affects the visible signal when two disturbances interact.

## Statement and assumptions

Let the measured field be q(x,y,w,0) over all positions at each integer tick. The five-counter rule takes two full field slices as initial data, with no restriction beyond finite values and periodicity. For each positive integer N there are two admissible inputs whose measured fields agree identically at ticks −1 through N, and disagree at N+1. The construction uses the exact real-valued update and the short charged interaction of R250 at d=1, γ=.032. Thus there is no deterministic update of a fixed number of recent observed slices that works for every such input and every box. The statement allows an algorithm to know the rule, time and box size, and to use arbitrary spatially nonlocal observations of that one slice.

The theorem does not exclude recovery on a restricted set of preparations, a different observation map, a memory growing with box size or an approximation within a specified error. It says nothing about the number of microscopic variables in nature.

## Invariant subspace

Choose Y-independent fields, periodic in X with period five. Write

    q(x,y,w,z) = n(x,w) + u(x,w) sin(2πz/5).

The measured value at z=0 is n. The other part has zero counter mean. The full rule filters n to S=(I−L/C)n and uses b(S)=S/√(1+S²). The charged equation is linear in u at given b. Along Y the two opposite magnetic translations rotate the sine in opposite directions. Their sum multiplies the sine by a real factor. Across both first and fourth steps their positive Laplacian on the charged mode is 2K[1−cos(2πx/5)], with K=.20890894205034952. The fifth step is the identity on the counter. In the commuting case the Y term vanishes. In either case this subspace is invariant.

The neutral equation receives the counter average of squared charged differences. At a W link of weight a this contributes a(uᵢ−uⱼ)²/4 to the local source at each endpoint. The factor 1/4 combines the average of the sine squared and the 1/2 from varying the interaction energy. Charged links in the interaction span one or four sites, with weights .8K and .2K. The free charged update also has a fifth step with weight H=1.

## Two preparations and their first contact

Use a periodic W circumference 25N+15. Put a plane of u=A at W=0 and a second plane of u=σA at W=10N+4. Choose A=.05 in the tests. Use these same amplitudes at both initial ticks and n=0 everywhere. The signs σ=+1 and −1 give identical visible inputs, local squared fields and counter-averaged initial bond energies.

1. At tick t the charged support of each seed can extend at most 5t sites to either side. The charged equation contains no term independent of u or its predecessor. Even if the neutral signals overlap much earlier, they can only change coefficients of the charged equation.
2. Before tick N every charged interaction bond encounters at most one of the two supports. Reversing the sign of the second packet changes no squared difference on any such bond. Induction therefore gives identical neutral histories through tick N and identical charged histories up to that one sign. The other periodic route between seeds is longer.
3. At tick N the closest charged sites are exactly four steps apart. Only one fourth link per transverse site can join the two fronts. At either leading edge the amplitude in magnitude is A(.04H)ᴺ. Reaching it requires a fifth free step at every update. No fourth or nearer interaction can contribute there.
4. At this contact the squared difference of equal front amplitudes is zero in one preparation and four times the squared amplitude in the other. The endpoint response is proportional to b′(S)=(1+S²)^(−3/2)>0. The outer neutral filter preserves the spatial sum. Consequently the next observed values differ.

For the minus preparation minus the plus preparation, the summed visible difference over one X cell and the W circle, per Y site, is exactly

    .04 γ (.2K) A² (.04H)^(2N)
       × Σₓ [ b′(S(x,5N)) + b′(S(x,5N+4)) ] > 0.

Using a fixed A is convenient for the tested N. The mathematical construction also permits arbitrarily small nonzero A for each finite N.

## Precision and delayed observation

The first attempted spacing was 10N+1. Its nearest-link prediction passed a 10⁻¹⁵ tolerance but left a relative residual around 10⁻³¹ for N≥4 in high-precision calculations. Fourth links also span the gap there. The exact sum includes products of charged amplitudes up to three cells behind the leading fronts. These additional terms disappear in the 10N+4 construction. Both geometries and the original incomplete formula are retained in protocol.md, refine.md, exact.py and isolate.py.

With 132 decimal digits of arithmetic, the corrected identities agreed to better than 10⁻⁸⁰ relative in all 20 checks at N=1,4,8,16,32 across both models and both separations. A separate one-step calculation updating every real counter value on generic inputs in this subspace agreed with the reduced recurrence within 1.67×10⁻¹⁶ over both rules and all four temporal phases.

At N=32 the first summed difference for the isolated contact is only 4.55×10⁻⁹⁶. A finite-precision receiver would miss it. In the R250 double-precision run the maximum absolute visible difference across sites exceeded 10⁻¹² at tick 154 and 10⁻⁹ at tick 184. Both times remained unchanged when the circumference doubled from 815 to 1630. The peaks through tick 680 were 2.76×10⁻⁷ and 2.61×10⁻⁷. Neither crossed 10⁻⁶. The commuting case first crossed the two lower thresholds at ticks 142 and 164. Identical-sign and zero-coupling controls remained exactly coincident. These thresholds are descriptive absolute field tolerances. They do not represent an instrument noise model or prove a nonvanishing large-N detection probability.

Run sh replay.sh for the archived sums, direct five-counter check and threshold scoring. FULL=1 sh replay.sh also regenerates both high-precision experiments and all later-time double-precision trajectories with Clang C++17.
