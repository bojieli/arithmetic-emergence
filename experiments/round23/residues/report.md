# Can repeated phase readings reveal an integer despite clock drift?

This is a synthetic readout test. The separate circuit and decode experiments propagate nonlinear fields. Here we grant access to a matched untwisted control and assume the clock drift is common to both settings in a measurement sequence.

## The protocol

Use three rings with length $L=24(1+1/q)$ for q of 3, 4 and 5. Adopt the sign giving positive accumulated phase and coupling 1/2. For spacing $h=1/n$ the ring phase for internal winding r is

$$P_q=Ln\arctan[(n/2)\sin(2πr/(12n^2))].$$

At fixed r it tends modulo a full turn to $2πr/q$. The three residues specify r modulo 60 by the Chinese remainder theorem. We restrict the candidates to 0 through 59. A label beyond this set can alias. The test does not require dynamically stable higher-mode clocks because it only evaluates the phase formula.

At integer t record the wrapped angle $A+Bt+Ct^2+Dt^3+b_tP_q+ε_t$. Each ring and trial has new unknown coefficients. Choose $b_0=1$ and all other settings zero. Weight the readings by $(-1)^{s(t)}$ where s counts ones in the binary expansion. For eight readings the weights are + − − + − + + −. Their generating polynomial is $(1-x)(1-x^2)(1-x^4)$, whose triple root at one cancels constant, linear and quadratic drift. Integer weights make this valid even after wrapping. Sixteen readings add a factor $1-x^8$ to cancel the cubic. Independent phase noise increases by the square root of the number of readings. We minimize the sum of squared wrapped angular discrepancies over the three rings.

## When reconstruction fails

With independent Gaussian noise of 0.03 radians per reading, 25 trials per label and no cubic drift, the continuum decoder recovers 531 of 1,500 labels at n of 40. Accounting for the actual mesh gives 1,500. At n of 640 both give 1,500. These counts describe one seeded sample. The code uses n zero to denote the exact continuum.

If every setting is identical the signal cancels with the unknown intercept, giving chance accuracy. Reversing the loop instead of using an untwisted reference doubles the phase. In the continuum all labels separated by 30 become indistinguishable. The trial correctly recovers the label modulo 30 every time while selecting the exact label in 728 cases. At finite spacing the degeneracy can split. It is not a robust source of extra information.

At n of 640 with the cubic coefficient drawn from a centered Gaussian of standard deviation 0.015, eight readings recover 574 of 1,500 using exact calibration. Sixteen recover all 1,500. Additional unmodeled drift or changes in travel time across settings need separate controls.
