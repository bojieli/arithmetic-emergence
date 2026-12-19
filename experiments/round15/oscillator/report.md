# Can a topological soliton carry a clock?

The lowest radial oscillation of the massless hedgehog spread into the surrounding volume as the boundary receded. After adding a potential that gives small vacuum disturbances a frequency threshold of 2, the lowest radial mode settled at about 1.85117 and stayed concentrated on the soliton. Small nonlinear oscillations sustained a readable phase over the simulated interval. Larger oscillations transferred measurable energy to the exterior.

## Model and extra assumption

Use the same continuum unit four-vector $n=(\cos f,\hat x\sin f)$ and Lorentz-invariant Skyrme gradient term at unit coefficient as in round 14. Add a potential $\mu^2(1-n_0)$. The radial Lagrangian divided by $4\pi$ is
$$
\int_0^R \left[\tfrac12(r^2+2\sin^2 f)(f_t^2-f_r^2)-\sin^2 f-
\frac{\sin^4 f}{2r^2}-\mu^2 r^2(1-\cos f)\right]dr .
$$
The endpoints f(0) = π and f(R) = 0 impose one unit of degree. The new potential preserves Lorentz symmetry and selects a preferred direction in the target sphere. Neither this potential nor its coefficient follows from the graph. Far from the core the linearized radial equation is
$$
f_{tt}=f_{rr}+2f_r/r-2f/r^2-\mu^2f .
$$
The infinite-volume continuum starts at angular frequency μ. A positive mode below that edge can have an exponentially decaying radial tail. A reflecting box can make even a freely propagating wave look periodic.

## Static solution and oscillations

Use damped Newton minimization of the piecewise linear midpoint energy, then the exact tridiagonal energy Hessian H and diagonal kinetic weights $M_i=h(r_i^2+2\sin^2 f_i)$. Solve $Hv=\omega^2 Mv$ by bisection of the first loss of positive definiteness of $H-\lambda M$, followed by inverse iteration. The norm fraction uses the sum of $M_i v_i^2$. The tests concern radial modes only. Translational modes and nonradial fluctuations are outside this basis.

| μ | ω at R = 8 | ω at R = 16 | ω at R = 32 | Norm inside r = 2 at R = 32 |
|---|---|---|---|---|
| 0 | 0.50982 | 0.27690 | 0.14016 | 0.012% |
| 1 | 1.11634 | 1.03770 | 1.00978 | 0.017% |
| 1.5 | 1.52664 | 1.51897 | 1.50644 | 0.483% |
| 2 | 1.85111 | 1.85111 | 1.85111 | 93.73% |
| 3 | 2.36699 | 2.36699 | 2.36699 | 99.70% |
| 4 | 2.79342 | 2.79342 | 2.79342 | 99.99% |

At spacing 1/40, μ = 1.5 appears localized in a small box with 66 percent of the norm inside radius two at R = 8. The larger box exposes the ambiguity. At μ = 2 and R = 16, spacings 1/40, 1/80 and 1/160 yield frequencies 1.851108, 1.851154 and 1.851165. At the finest spacing the rest energy is 97.26363 in model units, the mode RMS radius is 1.196 and 93.61 percent of its norm lies inside r = 2. These results support a radial bound mode without locating the precise threshold in μ.

## Nonlinear clock test

At μ = 2 launch the static solution plus A times the mode normalized to unit maximum, with zero initial time derivative. Evolve to time 32 with fourth-order Runge–Kutta using the full radial equations derived from the discrete Lagrangian. The kinetic coefficient depends on f. The update includes the corresponding $\tfrac12 M_i'(f_i)\dot f_i^2$ term on the left of the equation of motion. Project onto the equilibrium mode with the static kinetic weights and estimate frequency from interpolated downward zero crossings.

For A = 0.01 and R = 32, spacing 1/80 and step 1/160 give 1.85115387, compared with 1.85115389 from the same mesh's eigenproblem. The last complete cycle retains 99.98 percent of the first cycle's half peak-to-trough amplitude. At time 32 the excess energy beyond radius eight relative to equilibrium is 0.0292 percent of the initial excitation energy. With spacing 1/40 and step 1/80 the corresponding fraction is 0.0292 percent. Doubling the time resolution or enlarging the box from 32 to 40 changes this coarse fraction by less than 0.000001 in absolute units.

At A = 0.1 and 0.3 on the coarser grid, the fractions outside radius eight rise to 2.77 and 20.03 percent. The largest launch retains 87.82 percent of its first cycle's amplitude by the same measure. Maximum sampled relative drift of excitation energy is below 0.000001 across the six runs. A subthreshold fundamental does not prevent nonlinear harmonics above threshold. These observations do not establish indefinite timekeeping.

## What a moving observer would read

For an exact continuum radial solution a Lorentz boost yields a moving solution. To test readout, sample the numerical radial trace at rest radius 0.75 across the corresponding contracted shell at fixed lab time. At rest-frame polar cosine u along the motion, the sampled rest time is $t/\gamma-v(0.75)u$. Average the angle f over 64 equally spaced midpoint values of u, subtract the static angle, and recover the frequency from downward zero crossings. Use time reversal at negative rest times, allowed by the zero launch velocity. At A = 0.01 on the finer mesh, rates relative to the stationary shell are 0.80000008 at speed 0.6 and 0.59999981 at 0.8. This tests readability after averaging different phases. The boost supplies the time transformation. An independent evolution of a freely moving three-dimensional clock remains untested.

Run python3 run.py with a C++17 compiler. All 30 spectral cases and six dynamical trajectories reproduced byte-for-byte.
