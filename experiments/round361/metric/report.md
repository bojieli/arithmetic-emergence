# R361. Rest clocks agree. Falling probes disagree.

**Every infinitesimal rest clock in this Hamiltonian has the same fractional frequency shift on a uniform background. That agreement fails to predict how different probes fall.** On the unit-edge graph, two lowest charged bands accelerated transversely at about 19% and 48% of their respective axial rates. Two excited bands moved in the opposite direction. The effect persists in the slow, broad-packet regime.

## What the clocks and rulers measure

The graph has three directions X,Y,W. An XY loop advances a five-state counter. A neutral disturbance has equal values at all five labels. A charged disturbance is a Fourier mode in that label. The Hamiltonian changes both the local inverse inertia and the stiffness of every edge according to a scalar field q.

On a uniform background Q the entire linear frequency spectrum is multiplied by

    C(Q) = exp[(a+b) tanh Q].

Here a and b control inertia and edge stiffness. An observer using a local charged rest frequency as a clock sees this shift. A low-frequency neutral signal also travels C times faster in graph coordinates. The graph distance it covers during one local clock period is unchanged. Thus the clock and this radar ruler suggest a candidate metric, in units with reference signal speed one,

    ds² = −C(Q)² dt² + dX² + dY² + dW².

This ruler is a signal measurement. The calculation does not establish the length of a material rod. Nor does a neutral signal alone fix the overall scale of a metric.

## How to test the candidate metric

Near zero momentum a charged band obeys

    ω² = C² [m² + A(p_X²+p_Y²) + p_W² + higher powers].

The candidate metric requires A=1. The same A controls both slow transverse motion and acceleration from rest in a weak gradient. We obtained A from the five-component eigenproblem before evolving the packets.

In a static gradient along X or W, we released a standing packet with zero displacement and a Gaussian envelope of initial velocity. No boost or particle trajectory entered the preparation. The energy center was read at times 80, 160 and 320. For a=1, b=0, the linear background Q=gX or gW is itself an exact interior equilibrium.

At width 160, gradient 0.000005 and time 320, dividing the measured acceleration by the predicted slow axial result gave

* **Lowest band, counter harmonic 1.** X gave 0.18616, compared with the prediction 0.18505. W gave 0.99997.
* **Lowest band, counter harmonic 2.** X gave 0.47778, compared with 0.47746. W gave 0.99998.
* **First excited bands.** X gave −2.71956 and −1.14002, compared with −2.71946 and −1.14197. Both W results were within 0.00002 of one.

The reversal in the excited bands comes from negative transverse curvature of frequency versus momentum. The field energy remains positive. The discrepancy between the two lowest bands already rules out one metric for these probes, without relying on the excited states.

A separate moving-phase check gives the same diagnosis. In the lowest harmonic-1 band at momentum .02, the phase slowdown along the packet's path was 1.00003 times the candidate prediction along W and 5.408 times that prediction along X. This measures a wave phase, without assuming that every physical clock is constructed from it.

Changing the parameters to a=0, b=1 preserved the discrepancy. With a=1, b=−1 the leading frequency shift cancels, and the largest residual acceleration divided by the imposed gradient was 0.0000184.

## What would light bending show?

Consider an assumed weak exterior C≈1−μ/r. Calibrate μ by the slow axial fall. A neutral ray passing at distance B bends through 2μ/B to leading order. The corresponding weak general-relativistic metric predicts 4μ/B. The difference is the spatial part of the metric. Here the local signal speed and the clock frequency scale together, leaving a constant radar length.

We integrated the lattice ray equations separately from the field release. A ray entering along W and bending toward X has predicted deflection 2Aμ/(Bv²), with v its incoming group speed. At the weakest tested field the normalized neutral result was 1.00000016. The lowest charged branches gave 0.185048 and 0.477455. The assumed exterior is a continuum boundary condition. This ray test does not generate the central object or solve its backreaction.

## What changes the conclusion?

Adding independent fifth-step links of weight n² changes the ratio of transverse to axial acceleration to (25n²+A)/(25n²+1). That tends to one in all the tested bands. Such links are additional couplings. Even when they restore common leading kinematics, all linear frequencies still scale by C. The flat spatial radar metric and its light-bending prediction remain.

The most restrictive result is therefore about the unit-edge law. Universal clock redshift is insufficient evidence for universal free fall. Restoring a common limiting speed would address one failure. Recovering spatial curvature relative to clocks would require another change.

[Protocol](protocol.md) · [Independent propagation follow-up](followup.md) · [Derivation](methods.md) · Field results (`score.txt`) · Rays (`rays.txt`) · [Cloud replay](replay.sh)
