# First return from periodic boundaries and its effect on the probe

**The original 10 by 10 by 9 base receives a return of $5.24288\times10^{-13}$ at tick 9 from a unit point pulse.** The localized background used in the gravity diagnostic already changes at tick 5 because its initial profile depends on the ring distance. In a larger domain the tick-28 response contrast remains 23.54%, close to 23.63% in the small domain. The discrepancy between those global contrasts is small even though an individual detector can be more sensitive.

## Exact first correction

Let the three base periods be $m,m,W$, with $m$ a multiple of five. Keep the hidden period five throughout. X and W increment their coordinate. Y increments y and adds x to the hidden residue. Include inverses. Use the real update
$$
u_{t+1}(i)=f(u_t(i))-u_{t-1}(i)+c\sum_{j\sim i}u_t(j),\quad
c=0.04,\quad f(u)=1.72u+0.004u\log u^2,\quad f(0)=0.
$$
Start with the same constant background on both initial slices, adding a unit pulse only at the origin at tick zero. Compare to the graph with X,Y,W unwrapped and five residues retained.

Lifting the finite data repeats the pulse at every $(am,bm,0,dW)$ in $(x,y,z,w)$ order. The lifts preserve the connection because m vanishes modulo five. Put $L=\min(m,W)$ and $N_j=4\mathbf{1}_{m=j}+2\mathbf{1}_{W=j}$. The closest distinct images are exactly the $N_L$ points on single axes at distance L. The projected Manhattan distance bounds the graph distance below, and each straight path attains it with final residue zero. Rectangles returning through the central cycle already exist on the unwrapped base. They do not contribute an additional correction.

Through tick $L-1$ the origin is identical in both evolutions. At tick L the finite-minus-unwrapped difference is exactly
$$
\Delta_L=N_L c^L .
$$
Only propagation along a shortest path contributes. No onsite action or previous-slice term can transmit a difference at the same speed. This argument uses no linearization or superposition and also applies if the background is zero.

### One tick later

For each nearest image a, let $P^a_t$ be the vertex reached after t steps along the unique shortest path from a to the origin. Write $U_t$ for the single-pulse unwrapped solution. For the periods tested,
$$
\begin{aligned}
\Delta_{L+1}={}&N_{L+1} c^{L+1}\\
&+\sum_a\sum_{t=0}^{L-1}c^{L-t}
 \left[f(U_t(P^a_t)+c^t)-f(U_t(P^a_t))\right]\\
&+ f(U_L(0)+N_Lc^L)-f(U_L(0)).
\end{aligned}
$$
A purely spatial walk to a nearest image cannot use one extra edge because each move changes base parity. The next images at distance $L+1$ contribute straight walks. The remaining terms insert one onsite action, at which the incoming difference is still exactly its first arrival. Before the last site the nearest-image paths are distinct. At the origin their increments must be combined inside f. The delayed slice costs two ticks and is unavailable at this order. The formula captures nonlinear interaction with the pulse already spreading from the origin.

Full 52-digit decimal updates through tick 11 used a 15 by 15 by 15 base for the unwrapped reference. Even the other reference images are too far away to affect these calculations. The maximum relative discrepancy at either predicted tick was below $10^{-32}$ in all ten cases.

|m|W|Straight returns at L|$\Delta_L$|$\Delta_{L+1}$, zero background|$\Delta_{L+1}$, background 0.5|
|---:|---:|---:|---:|---:|---:|
|10|9|2 axial|5.24288e−13|8.84937e−12|9.04862e−12|
|10|10|6 tied|6.291456e−14|1.16021e−12|1.18759e−12|
|10|11|4 transverse|4.194304e−14|7.74325e−13|7.92601e−13|
|10|13|4 transverse|4.194304e−14|7.73486e−13|7.91762e−13|
|15|9|2 axial|5.24288e−13|8.80743e−12|9.00667e−12|

For example the difference between the first and last rows at tick 10 is exactly $4c^{10}$ from transverse windings.

## Finite detectors

A detector restricted to a ball of radius R around the origin sees no image before tick $L-R$ for $R<L/2$. The triangle inequality gives the lower bound. A detector at the point R steps toward a closest image attains it. For the radius-three ball there are 99 sites including the center, matched across sizes by breadth-first traversal in a common generator order. For the unit pulse on zero background the following ticks first exceeded fixed absolute tolerances in the 10 by 10 by 9 base relative to a 65 by 65 by 65 base.

|Detector|Exact support|$10^{-10}$|$10^{-6}$|$10^{-3}$|
|---|---:|---:|---:|---:|
|Origin|9|12|19|No crossing through 29|
|Maximum in radius three|6|6|9|25|

These thresholds measure departure from the reference history. They presume a calibrated comparator and give no statistical detection guarantee. At longer periods the first exact signal can vanish in double-precision subtraction. For example at $m=W=15$ the first exact origin return occurs at tick 15 but the first measured nonzero double-precision difference appears at tick 19.

## The localized source has an earlier horizon

Repeat the round 38 differential experiment on both time slices of $U=0.5+1.5\exp(-d^2/6)$, with graph distance d to the source. Its control starts at uniform 0.5. For either evolving background use a unit tangent impulse v with zero previous slice. Replace f by multiplication by $1.728+0.004\log U_t^2$ in the tangent equation.

On the lifted small domain the profile depends on the nearest image distance. Through radius $\lfloor L/2\rfloor$ this distance equals distance to the central copy. For $m=10,W=9$ the first differences at distance five are exactly the two axial points $w=\pm5$, where the finite distance is four. Their excess is $D=1.5(e^{-16/6}-e^{-25/6})$. Thus the origin's background correction at tick five is $2c^5D=1.65825324\times10^{-8}$. Equal initial changes on the old slice enter a tick later.

The first tangent correction at the origin is one tick later, at tick six. At axial displacement $j=0,1,2$ along either sign, the source difference reaches that point at $t=5-j$ with increment $d_j=c^t D$ for $j>0$ and $d_0=2c^5D$. More distant sites have no probe present at the required time. The induced change is
$$
\delta v_6(0)=\sum_{j=0}^2 (2-\mathbf{1}_{j=0}) c^j v_{5-j}(j)\,0.008
  \log\left|1+\frac{d_j}{U_{5-j}(j)}\right|.
$$
The unwrapped histories give $3.91620037\times10^{-10}$, compared with the simulated difference $3.91620070\times10^{-10}$. The uniform-background tangent first differs at tick nine. On the radius-three detector ball, first differences in the localized source and its tangent occur at ticks two and four. The point-pulse horizon must not be applied to a changed initial background.

### Global contrast and a timestamp correction

Report $\|v_{\rm localized}-v_{\rm uniform}\|_2/\|v_{\rm uniform}\|_2$ over every vertex of each graph, with one common sample time.

|m|W|Tick 28|Tick 29|
|---:|---:|---:|---:|
|10|9|0.236300778|0.229614482|
|10|10|0.235460174|0.228330791|
|10|13|0.235503163|0.228269292|
|15|15|0.235411254|0.228445442|
|20|19|0.235411221|0.228445161|
|65|65|0.235411221|0.228445162|

The original round 38 script recorded the origin at tick 28 but returned the complete tangent array after one further update. The corrected script retains both timestamps. The separate uniform-amplitude-2 control yields 0.346020646 and 0.363860103 respectively. All four small-domain ratios agree between the two solvers within $4\times10^{-15}$. The local detector is more sensitive to returns in this example. At tick 28 the localized tangent at the origin is 0.02450305 on the small domain and 0.02546784 on the large one.

The 65-period reference excludes point-image effects through tick 29 and excludes source-image effects for the radius-three detectors through this interval. For the global norm the distance profile has infinite tails in exact arithmetic. Far enough away it rounds to 0.5 in double precision. The agreement across larger grids is a numerical convergence check for that global statistic. The result concerns background-dependent onsite restoring forces and cannot establish a gravitational interpretation.

Run Python 3 on run.py with a C++17 compiler. The decimal pulse calculation and the double-precision field and tangent solver in check.cpp run on CPU. In results.json the trace columns give tick, global contrast, the four central values (pulse, localized background, localized tangent, low uniform tangent), their signed differences from the large reference, and the four maximum absolute differences on the detector ball. Threshold crossings follow the same ordering with central channels first. Zero-threshold entries in this array use floating-point comparisons.
