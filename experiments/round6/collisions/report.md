# Moving field particles and a collision with a measurable shift

**Positive control.** A nonlinear field can carry a localized moving object with a rest mass, momentum and an elastic collision. Here the continuum equation already assumes Minkowski space in one spatial dimension and a specified periodic potential. Its integrable dynamics give unusually clean scattering. This is a benchmark for testing other models. It establishes no derivation of spacetime, electromagnetism or a particle spectrum from arithmetic.

## Model and independent predictions

Choose units with limiting speed one, potential coefficient one and unit overall action normalization. Take the classical sine-Gordon equation and measure

$$
u_{tt}-u_{xx}+\sin u=0,\qquad
E=\int[\tfrac12(u_t^2+u_x^2)+1-\cos u]dx,\qquad
P=-\int u_t u_x\,dx .
$$

For smooth localized derivatives approaching vacua at spatial infinity, differentiating and integrating by parts gives zero time derivatives of both integrals. A moving kink is

$$
u=4\arctan e^{\gamma(x-vt)},\qquad \gamma=(1-v^2)^{-1/2}.
$$

Its endpoints differ by $2\pi$, giving topological charge one. With $s=\gamma(x-vt)$, $du/ds=2\operatorname{sech}s$ and $1-\cos u=2\operatorname{sech}^2s$. Substitution gives $E=8\gamma$, $P=8\gamma v$, and $E^2-P^2=64$. The scale 8 depends on the chosen action normalization.

Use the exact kink–antikink solution with $v=0.6$, $\gamma=1.25$,

$$
u(x,t)=4\arctan\frac{\sinh(\gamma vt)}{v\cosh(\gamma x)} .
$$

One check on either solution is to write $u=4\arctan f$. The equation reduces to $(1+f^2)(f_{tt}-f_{xx})-2f(f_t^2-f_x^2)+f(1-f^2)=0$, satisfied by both displayed arguments. At $t=0$ the pair has $u=0$ but $u_t=4\gamma\operatorname{sech}(\gamma x)$. Hence $E=16\gamma=20$ and $P=0$. All the energy is kinetic at this instant. The charge of the pair is zero throughout.

Define centers by $|u|=\pi$. When distinct their positions are

$$
x_\pm=\pm\gamma^{-1}\operatorname{arcosh}(|\sinh(\gamma vt)|/v).
$$

Near the collision neither center is defined. The right-moving antikink changes from the left crossing to the right crossing, tracking its negative spatial slope. Expanding at large $|t|$ gives a spatial advance over free passage of $-2\log(v)/\gamma=0.817321$. For a second trial apply a Lorentz boost $w=0.3$ by replacing $(x,t)$ with $\gamma_w(x-wt,t-wx)$. The outgoing velocities should be $(w\pm v)/(1\pm wv)$, and total $(E,P)=20\gamma_w(1,w)$ by summing the asymptotically separated kinks. This test has nonzero total momentum.

## Numerical experiment

Run `python3 run.py` with a C++17 compiler. The script compiles its embedded solver in a temporary directory and writes `results.json`. It initializes two exact frames at $-16-\Delta t$ and $-16$, then evolves only by

$$
u^{j+1}_i=2u^j_i-u^{j-1}_i+(\Delta t/h)^2(u^j_{i+1}-2u^j_i+u^j_{i-1})-\Delta t^2\sin u^j_i .
$$

Use $\Delta t=h/2$ on $[-56,56]$ with fixed vacuum endpoints until $t=16$. The finite domain is an approximation to exponentially decaying tails. At integer times the code uses centered spatial and temporal differences for the integrals and linear interpolation for the crossings. Incoming and outgoing velocities are secants over the first and last four time units. The predicted solutions are used for errors, never to reset the interior. The reported drifts are maxima over 33 samples. They measure variation of a numerical estimate and do not imply exact discrete conservation.

### Moving one kink

At $h=0.025$ the six speeds were $-0.8,-0.4,0,0.4,0.8,0.95$. The final inferred masses $\sqrt{E^2-P^2}$ ranged from 7.99718 to 7.99972. The largest outgoing speed error was 0.000205. At the most contracted speed 0.95 the final pointwise field error reached 0.0421 or less, illustrating that a stable integrated energy is insufficient to establish exact trajectory accuracy.

### Crossing and reappearance

| Mesh $h$ | Measured advance | Final maximum field error, rest frame of pair | Final maximum field error, boosted pair |
|---:|---:|---:|---:|
| 0.2000 | 0.768412 | 0.122518 | 0.294486 |
| 0.1000 | 0.805348 | 0.030103 | 0.071060 |
| 0.0500 | 0.814344 | 0.007490 | 0.017629 |
| 0.0250 | 0.816577 | 0.001870 | 0.004397 |
| 0.0125 | 0.817135 | 0.000467 | 0.001099 |

The advance uses the outgoing right position minus the incoming left position minus $32v$. The final two refinement orders in the sense of comparing the finest mesh with the preceding mesh are 2.0005 and 2.0009 for the two frames. On the finest mesh the unboosted pair has no crossings at $t=0$, maximum field magnitude 0.000775 and peak energy density 12.50019, compared with the exact 12.5. Two crossings return with speeds $\pm0.599994$.

For the boosted pair the outgoing speeds were $-0.365850$ and $0.762700$, against $-0.365854$ and $0.762712$ predicted. The final integrals were $E=20.965332$ and $P=6.289517$ versus $20.965697$ and $6.289709$. The largest sampled changes from initial values divided by predicted energy were below $2.8\times10^{-6}$ and $6.8\times10^{-6}$ respectively. These checks distinguish transport, a nonzero interaction shift and energy accounting from a stationary concentration of field amplitude.
