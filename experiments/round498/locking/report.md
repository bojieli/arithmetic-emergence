# R498 • How many slices of a wave remember the clock?

**The R349 recurrence admits an asynchronous implementation with no numeric stage tag, and even a version with no phase-specific operators.** It still requires ordered local memory, a consistent initial history and a rule for handshakes. This shifts the assumption about time from a supplied schedule to the contents and ordering of the memory. The experiments concern the linear period-four recurrence of article §7. They do not establish that general interacting dynamics generate causal order.

## Which information is necessary?

Let A be the first graph filter in R349 and D=.04 P(A) the full quartic spatial polynomial. Write B(g)=gI−D and

    X(t+1) = B(g_t) X(t) − X(t−1),   g = (H,L,L,H) repeated.

Here H=2.003521721648241 and L=1.9964906373501745. A site in R349 stores both the period-four tick phase and the spatial polynomial stage in a tag modulo 16. The following bounds apply to exact ordered wave values, without access to those tags.

| Accessible data | Result |
|---|---|
| Two full slices | They admit all four offsets because each step is invertible for a given coefficient. A deterministic implementation working for all offsets with the same generic pair must distinguish at least four possibilities over its whole state. |
| Four consecutive local slices | Generically sufficient at radius four in first-filter hops. Three are insufficient. |
| Full slices on all six R349 finite graphs | Six are necessary and sufficient in the worst case. |
| Patches of fixed finite radius on arbitrarily long scalar convolution chains | Eight are necessary in the worst case. Eight suffice at radius 16 in first-filter hops. |

The last two bounds have different quantifiers. On a fixed small graph the radius may already reach the whole graph.

### Recovering phase directly

For a nonzero value b at a site, read the adjacent slices a,c and calculate (a+c+Db)/b at that site. Two consecutive such readings distinguish HH, HL, LL and LH. R349's polynomial only needs a radius-four patch. The code classifies by closest predicted residual to avoid explicit division. Offsets 0 and 3 agree on the first coefficient and differ on the next, defeating a predictor from three slices. In the four-slice trial the measured residuals recovered both coefficients and forecast all 75,000 withheld site values exactly. We used all offsets of the n=1, zero-phase graph and overlapping times, so observations are correlated. Independent Gaussian measurement noise of standard deviation 10⁻⁴ per real component caused 17 phase errors and 10⁻³ caused 1,965. The forecast uses the clean final pair to isolate phase error. A zero crossing can defeat the four-slice inference even without noise.

### Six global slices

On each tested graph, the row norm bound .04 Σ |cᵢ| ||A||∞ⁱ for D is at most .855, below L. Thus B(H) and B(L) are invertible. Four consecutive interior recurrence centers in a six-slice history include a nonzero vector at each parity unless the field vanishes identically. If two centers two ticks apart vanish, the intervening vector is in the kernel of its B and the trajectory is zero. Nonzero centers determine g by residuals. One coefficient from each parity determines the entire phase since g(t+2) is the opposite of g(t). This argument needs access to a nonzero component somewhere in each required slice.

For necessity place zero at the middle of the three centers of a five-slice history. Take a nonzero vector v. The first two slices are B(H)v,v. Offsets giving the three center coefficients H,L,L and H,H,L both generate 0,−v,−B(L)v. Their next coefficients differ, and B(L)v is nonzero. All six computed cases yield a nonzero withheld difference. See history.txt.

### Why bounded local patches may need eight slices

Consider D a finite scalar convolution with a nonzero outer coefficient at radius d>0. For any radius R, construct a nonzero φ with φ(0)=1 and B(H)φ=0 throughout a patch of radius R+3d. Choose 2d consecutive data and solve the linear difference equation towards each end using the outer coefficients. Extend by zero farther out on a sufficiently large periodic chain. This requires no global eigenvector. The constructed amplitudes may be large, but a common scaling controls them.

Take X₂=0 and X₃=φ. Consider offsets 0 and 1. They agree at odd coefficient indices and differ at even ones. Propagate backward and forward. In the central patch both give

    X₀…X₆ = −B(L)φ, −φ, 0, φ, 0, −φ, −B(L)φ.

The margin absorbs the shrinking valid region under repeated spatial applications. The next values at the center differ by |H−L|². Thus even seven perfectly measured local slices can be insufficient. Exact rational certificates in patch.py use A=2I−U−U⁻¹ and the same four polynomial coefficients at R=1,5,17. Each gives a gap 4.94361×10⁻⁵. The proof also applies to a translation-invariant scalar axial reduction with other nonzero outer weights. This is a worst-case obstruction to exact inference. It says nothing about typical signals.

## Two handshakes

**Keep nearest-stage locality.** Compile the four spatial filters for each of the four tick phases into 16 fixed actors per site. Every actor has a single-slot link from each predecessor in the preceding layer and to each successor in the next layer. A local atomic firing consumes all inputs when present and produces into all outputs when empty. No clock, sequence number, global readiness or attempt count enters the rule. The central port carries the two wave slices and running polynomial sum along with its spatial value. A loader at each site supplies its initial wrap packets once, at any finite time. The site's own input chain prevents its last actor from writing before the loader.

For **any** finite such connection graph without self ports, orient each empty link from producer to consumer, and each full one the other way. The enabled actors are precisely the sources. Firing a source turns it into a sink, preserving acyclicity. On an acyclic orientation a source always exists, and an enabled source stays enabled until it fires since adjacent actors cannot be sources simultaneously. Under fairness the network advances indefinitely. Along an edge the two firing counts differ by at most one, so all actors in a connected component advance indefinitely together. A directed cycle can never fire any of its members. On a connected graph the same count bound eventually blocks everyone. This gives an exact liveness test, separate from payload correctness.

Initially all wrap links are occupied and all others empty, so every precedence edge points forward in the unrolled layers. A delayed load commutes with earlier events because its still-empty links cannot be read and its producer cannot fire. Matching values then follow by induction on firing index through the layers. Independent enabled actors have disjoint ports. Their updates commute. A synchronized slice is a valid reference evaluation, without being required as a runtime barrier.

Across six original graph choices and three schedules, all 360,000 site-tick readings matched R349 bitwise. One schedule made 2,346 successful firings before the final site initialized. Erasing one central wrap token leaves a directed cycle and stalled the graph after 2,970 firings. Replacing the packet by zero preserved liveness but changed the first local reading by .42263. On a smaller three-layer, two-site network, exhaustive enumeration found 426 acyclic markings, 2,608 immediate deadlocks and 1,062 initially active markings with latent blockage. Each acyclic marking alone admitted a full round of every actor. See event.txt and check.txt.

**Remove the phase-specific wiring too.** R349 already derived the four-step trace recurrence. Its two-by-two transfer matrices have determinant one over a commutative polynomial ring, so the trace F of four successive transfers is unchanged under cyclic phase shifts. Cayley–Hamilton gives

    X(t+4) = F X(t) − X(t−4).

F is degree four in D, hence degree at most 16 in A. Store eight slices at each site. At each firing read the fifth oldest from every neighbor in the support of F, subtract the oldest local value from the weighted sum, slide the history forward and distribute the new fifth oldest. Every directed link has a FIFO of capacity two initially containing one value. Each opposite pair has a total of two queued tokens. If all inputs are present, outputs have room. The self port is consumed before writing. By induction, the nth inputs refer to the nth required slice regardless of when each neighbor fired. For the liveness proof only, define a local count of firings. A site of minimum count has every input, since each neighbor queue length is one plus the neighbor's count minus its own. Fairness yields unbounded progress. The proof counts never enter the update.

uniform.py implements the compiled F as dense rows for the small periodic cells, overconnecting zero entries. Every one of the 97,500 **post-initialization** site values agreed within 1.29×10⁻¹¹ with direct arithmetic. Density of this finite implementation effectively synchronizes rounds through all-to-all dependencies. On a large graph zero entries outside radius 16 can be omitted. The eight starting slices here come from the original recurrence. Arbitrary histories would describe a larger solution space, since the blocked equation independently advances four subsequences.

## What changes in the article?

Section 7 can strengthen its result. Ordered wave history can carry the phase information, and fixed local handshakes can determine readiness. A universal numeric time label is unnecessary. The new result does **not** remove all ordering assumptions. The first implementation encodes the period in wiring. The second compiles it into the trace and assumes a consistent preparation, more spatial reach and deeper history. Neither supplies the initial order from an unordered snapshot, chooses a physical clock rate, or proves a thermodynamic arrow.

Run `sh replay.sh` from this folder. The scripts use R349 and R344 directly, with the R408 NumPy environment only for the dense matrix test. All runs are local CPU.
