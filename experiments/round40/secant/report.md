# Product readout at first contact with exact energy balance

**The conservative update recovers all 25 products modulo five at the meeting tick.** Its first-contact contrast follows from the curved response of a previously silent site. With the original explicit rule the first contact has zero contrast and the result becomes measurable one tick later. Waiting that extra tick also improves the conservative detector's noise tolerance in this experiment.

## Geometry and external protocol

Use the same 4,500-site graph with coordinates $(X,Y,Z,W)$ of periods $(10,10,5,9)$. Each vertex has six neighbors from changing X or W by one in either direction or shifting $(Y,Z)$ by $\pm(1,X)$. The edge definition and the source and detector coordinates are given. Only the product label is unknown to the readout. The measured scalar is the sum of the field over all five Z values at $(a,b,Z,0)$.

For $a,b\in\{0,1,2,3,4\}$ put $w=0$ if both are positive, and $w=1$ otherwise. A separate test sets $w=1$ uniformly. Start from zero. Set $T=\max(a,b)+w$. At tick $T-b-w$ add a unit displacement to the current slice at $(a,0,0,-w)$. At tick $T-a-w$ add a displacement at $(0,b,k,+w)$. For a five-query readout repeat with unit displacement for each candidate k. Choose the largest summed signal, abstaining at total range below $10^{-14}$. For a single-query readout launch all five candidate displacements simultaneously at distinct calibrated levels. In each case earlier pulses continue to evolve.

The optional opposite W offsets make both paths positive length even with a zero input. They also keep injected sources distinct. Their projected separation in $(X,Y,W)$ equals $a+b+2w$. Before T the two forward cones cannot intersect. At the detector the first pulse must use b positive Y steps at fixed $X=a$ and w positive W steps, in any order. Every shortest route ends at $Z=ab\bmod5$. The candidate pulse uses a positive X steps and w negative W steps and preserves k. Wraparound cannot shorten these legs. The two families can also meet at other sites at T, with no effect on this first-contact measurement.

## Why the conservative rule works

Let K equal seven times the identity minus adjacency, $V(t)=0.05t^2(1-\log t^2)$ with continuous zero value, and $D(y,z)=[V(y)-V(z)]/(y-z)$ with derivative at equality. For old, present and new slices z,x,y, the conservative rule is
$$
y_i+0.04D(y_i,z_i)=2x_i-z_i-0.04(Kx)_i .
$$
At a previously silent site its positive first response to neighbor input s is $F(s)$, given by
$$
s=u[1+0.002(1-2\log u)],\qquad u=F(s),\qquad F(0)=0 .
$$
For $0<u\le1$ the right hand side has derivative $0.998-0.004\log u>0$ and second derivative $-0.004/u<0$. Thus F is strictly increasing and strictly convex in the tested range. Here s is 0.04 times a sum of predecessor amplitudes. All first arrivals in the protocol remain at most one by induction.

For an initial level c define $f_{00}(c)=c$. For a straight leg with n horizontal steps and w auxiliary steps let
$$
s_{nw}(c)=0.04\left(\mathbf{1}_{n>0}f_{n-1,w}(c)+\mathbf{1}_{w>0}f_{n,w-1}(c)\right),
\qquad f_{nw}(c)=F(s_{nw}(c)).
$$
The two predecessor terms account for different orders of the same steps. For a unit candidate put $A=s_{bw}(1)$ and $B=s_{aw}(1)$. Distinct Z outputs give $F(A)+F(B)$ after summing. Coincidence gives $F(A+B)$, strictly larger since $F(0)=0$ and F is strictly convex. This supplies the decision without a lookup of products. The largest discrepancy of predicted and simulated contrast was below $1.5\times10^{-17}$. The simulation iterates the implicit onsite equation on the full graph while the prediction independently bisects a scalar front equation.

For simultaneous levels $c_j$ let $B_j=s_{aw}(c_j)$. The five calibrated possibilities are
$$
S_k=\sum_j F(B_j)+F(A+B_k)-F(A)-F(B_k).
$$
Because $F(A+B)-F(B)$ increases strictly with B, increasing levels give strictly ordered predictions. Levels (0.1,0.3,0.5,0.7,0.9) decoded all 25 outputs by nearest prediction. The smallest adjacent separation was $4.444\times10^{-10}$ at $(0,4)$. Equal levels of 0.4 led to 25 abstentions. The coded detector assumes amplitude calibration and knowledge of the two path lengths. It uses a single scalar measurement but requires more input preparation.

## Energy with timed launches

At an autonomous step the symmetric two-slice energy is
$$
E(x,z)=\tfrac12[25\|x-z\|^2+x^TKz+\sum_i(V(x_i)+V(z_i))].
$$
Multiplying the update by $y-z$ and summing cancels the onsite differences by the secant identity and gives $E(y,x)=E(x,z)$. The timed displacements add energy. A displacement c at an untouched site with silent old neighbors adds $[25c^2+V(c)]/2$. The gap between launches is $|a-b|<a+b+2w$, so the later sources satisfy these conditions. Simultaneous injections add independently as well. Thus the energy target increases by known amounts at the launches. The five-query design injects 25.05 per trial. The calibrated single query injects 33.21948915.

For completeness, the conservative branch remains unique for the entire calibrated test, which exceeds the earlier sufficient energy cutoff of 30. On the box of entry magnitudes at most 100, $V''\ge-0.1(2+\log10000)$ in the weak sense. The onsite left side has lower slope above 0.977 by convexifying V with a quadratic. From $I\le K\le13I$,
$$
2E\ge0.5-0.05(\log10000-1) (`\|x\|^2+\|z\|^2`)+21.5\|x-z\|^2.
$$
If $E\le40$ both slices have entries below 30 in magnitude. The scalar right side is then bounded by $2.96\cdot30=88.8$. The secant correction on the box has magnitude below 3.69, giving a unique root inside it. Energy balance propagates the bound, and injections affect silent sites by at most one. Without a branch condition the implicit equation can have distant extra roots.

Over both readout ticks and all earlier steps, the maximal absolute difference from cumulative injected energy for the product graph was below $1.8\times10^{-14}$ for both protocols. In the explicit five-query runs the same diagnostic differed by up to 0.08395. Exact conservation holds between drives. The experiment supplies timed outside inputs and an outside decoder.

## Controls and noise

|Update and geometry|Hits at T|Minimum contrast at T|Hits at T+1|Minimum contrast at T+1|
|---|---:|---:|---:|---:|
|Secant with W offsets for zeros|25|1.1842e−8|25|1.2159e−7|
|Secant with W offsets for all|25|2.2363e−9|25|2.6849e−8|
|Original explicit with offsets for zeros|0|0|25|2.8391e−8|
|Linear with offsets for zeros|0|0|0|0|

All zero-contrast rows or entries represent abstention. In the original explicit rule the nonlinear term depends on the current site, which is still silent immediately before T. For the secant and explicit rules the late entries are measured directly. The analytic front argument addresses T only.

Changing the Y-edge shift per step to $-X$, zero, or $X\bmod 2$ changed the winning label to the corresponding shift at a times b, modulo five. Each control matched its own predicted labels on all inputs, but agreed with the original product only 9, 9 and 13 times respectively. Geometry supplies the label. Local nonlinearity makes the summed collision detectable.

Independent Gaussian noise was added to the scalar observations in 1,000 repetitions per ordered pair, seed 2059. Five-query trials compare five noisy observations. Single-query trials use one noisy observation with noiseless templates. The scores below are correct decisions out of 25,000 per column.

|Noise standard deviation|Coded secant at T|Five secant at T|Five explicit at T+1|Five secant at T+1|
|---:|---:|---:|---:|---:|
|1e−10|25000|25000|25000|25000|
|1e−9|24192|25000|25000|25000|
|1e−8|19539|24140|24926|25000|
|1e−7|15464|18994|20748|24246|
|1e−6|11546|14211|15892|18888|

Run Python 3 on run.py. The script requires only the standard library. Results include all five raw values for each two-tick comparison, coded predictions, energy checks and noise scores. The protocol demonstrates a finite, externally configured modular multiplication detector. It leaves autonomous scheduling, readout and reuse open.
