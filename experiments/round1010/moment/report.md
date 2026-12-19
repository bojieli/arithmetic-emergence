# Three launch moments predict the directional change

Retrospective on R996 and R1003. Take the difference in the label-mean displacement and velocity of the incident waves at launch, denoted by U and V. Origin at the receiving clock. For the effective one-dimensional wave at speed C, integrate d'Alembert's formula at the origin. After the support has passed, the age increment is exactly

    ∫ U dx/(2C) + t ∫ V dx/(2C) − ∫ |x| V dx/(2C²).

This identity is exact for the effective wave. For the full system we use the measured static cell speed .718650126 and substitute the three discrete launch moments with no fit. The original series corrector has zero label mean. The screened cell has nonzero mean at individual sites even though its global mean vanishes.

At t=920, also the time average over 880–960, the terms are +482.391, −389.377 and +1035.332 microtime. They predict +1128.346 for the change in the odd component of the rest-site integrated scalar field. The full nonlinear paired simulation gives +1127.979. Over four late windows the maximum mean error is 1.052 microtime. Scores (`latest.log`)

A trial correction replacing x in the first absolute moment by a label-dependent static coordinate is also shown in the log. Applied to the common initial velocity it would introduce about −478 microtime even in the original case, which the actual calculation does not support. It nearly cancels for the paired difference. The successful moment formula addresses only the change caused by the new launch. It does not predict either individual history, a velocity of a composite body, or the common nonlinear age shift.

R1011 removes the mean at every site, testing the predicted loss of this additional directional signal.
