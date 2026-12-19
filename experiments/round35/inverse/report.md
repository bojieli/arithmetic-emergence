# Can a turn reveal the signed counter phase?

The finest simulation recovered all 11 tested signed labels from −5 to 5 using the centers of energy and charge and one total energy to charge ratio. The same estimator recovered seven with the center of intensity substituted for the center of energy. These are model-based inverse tests with synthetic measurements.

## Derivation without initial velocity

Use the transverse reduction in round 33, with an internal spring. Let C and U be the charge and energy centroids as complex coordinates. Local energy conservation in the static magnetic background gives $H\dot U=P_x+iP_y$. The transverse force gives $\dot P=-iBQ\dot C$. Thus $H\dot U=P(0)-iBQ(C-C(0))$. Subtract the integrated equations on [0,3] and [3,6] to eliminate the unknown initial momentum and origin. With $D=-i(\int_3^6 C\,dt-\int_0^3 C\,dt)$,

$$
\widehat B=\frac{H}{Q}\operatorname{Re}\left[\frac{U(6)-2U(3)+U(0)}{D}\right].
$$

The estimator receives only the two center traces and initial H/Q. It uses Simpson integration every half unit, abstains at $|D|<0.05$, and rounds $6\widehat B/\pi$ to the nearest integer under the known period scaling. A unit-area loop would read this inferred B modulo a full turn. Recovering the label assumes the winding range and a single sector. The energy sensor here is idealized. Its values are computed from the actual covariant bond energy, which uses the simulated connection. An image of intensity alone does not supply these measurements.

## Controls

Reusing the orbit integrator with energy moments added, launch each label at 0.4. At spacings 1/2, 1/4 and 1/8 the largest absolute errors in label units were 0.909, 0.265 and 0.070. Correct counts were 7, 11 and 11 of 11. Intensity substitution yielded 3, 5 and 7. On the finest grid reversing the launch recovered +0.9966 for label +1. Keeping its prepared width and internal mass but switching off the magnetic connection gave −0.000021. A stationary packet triggered abstention.

With independent Gaussian coordinate errors on both traces and exact H/Q, 500 replicates per label at spacing 1/8 recovered 5500 of 5500 labels at standard deviation 0.01 and 5120 at 0.05. These are repeated noisy readings of 11 deterministic launches. They do not estimate performance on other packet families. Run python3 run.py with C++17. The three scores use deviations 0.001, 0.01 and 0.05 in that order and random seed 643.
