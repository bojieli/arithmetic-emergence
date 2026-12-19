# When is the multiplication law visible to a detector?

Let k multiply the hidden shift on Y links. For k=0 the visible graph consists of five disconnected copies. In the original graph k=1. With both initial time slices constant across hidden positions at each visible location, every hidden permutation acts trivially. Induction gives identical visible dynamics for every k, at all amplitudes, for any sitewise force shared by all copies. This is a precise failure of causal necessity on that restricted set of preparations.

## Departures from uniformity

Take the shared real update, with both initial frames spatially constant at one. At the origin change the second frame by $e\cos(2\pi m z/5)$ over residues z, for m=1 or 2. Read the mean at (1,1,0) in visible coordinates. The two shortest paths arrive at tick two with perturbations $q\cos(2\pi m z/5)$ and $q\cos(2\pi m(z-k)/5)$, where $q=.04^2e$. Their mean vanishes. Their mean square is $q^2(1+\cos(2\pi mk/5))$. At tick three the terms from neighboring sites cancel in a comparison with k=0 because each earlier site has at most one shortest path from the seed at tick one.

Let U be the unperturbed value at tick two. The second derivative of $.004u\log u^2$ is $.008/u$. The difference of means at tick three relative to k=0 is therefore
$$
.004q^2[\cos(2\pi mk/5)-1]/U+O(q^4).
$$
The cubic moment vanishes for these modes. A first draft of the prediction used one hop instead of two in q. The observed factor .0016 exposed the omission. The formula above corrects it. The real-space simulation uses full neighbor sums. For m=1, k=1 and e from .8 down to .025 the leading estimate agrees within five parts per million. The smallest signals approach floating point precision.

With the background equal to zero the derivative is singular. The term in $q\log q^2$ cancels on averaging, leaving a term proportional to q. At m=1 and k=1 the difference divided by e was $3.54625\times10^{-6}$ across the sweep, with opposite sign to the positive background. Reflection k to −k is invisible in this measurement. These are finite-time signals in calibrated units. No detector noise is assumed.

Run python3 run.py. Every trial uses the full 4,500-site graph. A separate exactly uniform internal launch at a single visible location checks agreement after twelve ticks.
