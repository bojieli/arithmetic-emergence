# Can an observer infer a conserved energy from the graph motion?

Three complete frames of a spatially varied trajectory recover the force coefficients when adjacency and the candidate force law are supplied. A separate experiment recovers the hidden graph using many prepared trajectories. **Neither result fixes an absolute energy scale or establishes exact energy conservation at the nonlinear time step.** The distinction is visible on independent trajectories, and a one-site calculation in the uniform sector gives an exact counterexample to a natural discrete energy.

## What the observer gets

The simulator uses 4,500 sites $(x,y,z,w)$ with periods $(10,10,5,9)$. From each site one can change x by one, change y by one while adding x to z, or change w by one, in either direction. The six-neighbor adjacency matrix A is symmetric. For successive real field vectors $X,q,Y$ separated by $t=0.2$, the search class is

$$
(Y-2q+X)/t^2=c A q-bq+a q\log q^2,
$$

with componentwise products and zero logarithmic force at zero. The simulator uses $(c,b,a)=(1,7,0.1)$. All measurements are noiseless and simultaneous. The field scale and time unit are supplied.

**One trajectory, known adjacency.** Regress the left side on the three columns $Aq,-q,q\log q^2$ across all sites. A rough random launch recovers each coefficient to within $3\times10^{-13}$ from the first three frames. A uniform launch gives a singular system. Even a long uniform trajectory has $Aq=6q$ and can determine at most $b-6c$ and a. These trajectories cannot distinguish any two six-regular graphs of this size.

**Hidden adjacency, multiple preparations.** A separate learner sees only indexed field values at three successive ticks for each of 512 independently prepared launches. In the middle frame a site is active with probability 0.15, taking value 1 or 2 equiprobably when active. The earlier frame has independent values between −0.5 and 0.5. At a zero site with zero second difference, every active site can be excluded as a neighbor since weights are positive. After 64, 128, 256 and 512 preparations the number of candidate directed incidences falls to 886201, 63103, 27064 and 27000. The last set matches all 13500 edges. No generator labels or coordinates enter the decoder.

The minimum observed second difference divided by $t^2q_i$ at each positive level gives $-b$ and $-b+a\log4$ when the neighbors are all inactive. A regression at zero sites using the recovered graph fixes c. The runs realize these isolated values. The decoder uses a zero tolerance of $10^{-10}$ on second differences. It has no demonstrated robustness to measurement noise, and multiple preparations are stronger information than passive monitoring of one trajectory.

## Energy implied by a continuous-time interpretation

Set $K=bI-cA$, $U(q)=\tfrac a2\sum_i q_i^2(1-\log q_i^2)$ with zero contribution at zero, and $V(q)=q^TKq/2+U(q)$. The force is $-\nabla V$. With unit inertia the associated continuous-time equation conserves $H=\|p\|^2/2+V$. The observed discrete rule is the position form of velocity Verlet, with canonical centered velocity $p=(Y-X)/(2t)$.

Changing the inertial coefficient from 1 to M and multiplying V by M leaves the entire position recurrence identical. Canonical momentum becomes $Mp$ and the energy for the same observed velocities becomes $MH$. On the rough launch these choices assign initial energies 2007.64 and 14053.50 for M equal to 1 and 7. An additive constant is also unobservable. Without tick calibration only $t^2(c,b,a)$ are accessible. Without a specified force class, one can further change the potential outside sampled field values without affecting any finite record.

## An exact test on the discrete rule

Consider the symmetric two-frame quantity

$$
L(X,q)=\tfrac12\|(q-X)/t\|^2+\tfrac12 X^TKq+\tfrac12[U(X)+U(q)].
$$

Substituting the observed recurrence and using symmetry of K cancels every quadratic term and gives

$$
L(q,Y)-L(X,q)=\tfrac12[U(Y)-U(X)-\nabla U(q)\cdot(Y-X)].
$$

For $a=0$ this is exactly zero. With the specified logarithmic term take every site at $X_i=0,q_i=1$. Then $Y_i=1.96$. Per site L falls from 12.525 to 12.49178083 in a single update.

Even replacing U in L by another differentiable endpoint potential cannot make this form exact for all launches. Restrict to uniform states and write the replacement per site as W. The necessary identity is $W(m+h)-W(m-h)=2h U'(q)$ in scalar notation, where $m=(X+Y)/2=q(0.98+0.002\log q^2)$ and h is arbitrary. Every positive m occurs by continuity. For three-times differentiable W the third derivative in h at zero forces $W'''(m)=0$ for every positive m. The first derivative then requires the nonlinear $-0.1q\log q^2$ to be affine in m, impossible by comparing the q and $q\log q^2$ coefficients. This excludes the specified family of local endpoint corrections. It leaves other possible invariants open.

## How accurate is an approximate conserved quantity?

For the centered velocity convention the leading modified Hamiltonian is

$$
H_2=H+t^2\left[\frac{p^T\nabla^2 V(q)p}{12}
-\frac{\|\nabla V(q)\|^2}{24}\right].
$$

Away from zero, expanding one velocity-Verlet step gives an order-$t^3$ change of H equal to $t^3[p^T\nabla^2V\nabla V/4-\nabla^3V[p,p,p]/12]$. The derivative of the correction along the continuous flow cancels this term. This is a truncated shadow energy. The logarithmic Hessian $K-a\operatorname{diag}(2+\log q_i^2)$ is singular at zero, so smooth long-time error guarantees cannot be applied across zero crossings. The reported H₂ evaluations have no sampled zeros.

Use the coefficients from the sparse training experiment on independent launches through time 40. Each diagnostic is the maximum absolute change divided by its own initial magnitude over every tick. For rough initial fields uniform in $[-0.6,0.6]$ and velocities in $[-0.3,0.3]$, the specified step 0.2 gives deviations of **6.795% for H, 0.412% for H₂ and 0.459% for L**. Reducing the step to 0.1 and 0.05 changes the H₂ deviations to 0.0265% and 0.00160%. These finer steps are separate rules used to check convergence. Only 0.2 belongs to the original experiment.

The same step 0.2 gives H₂ deviations of 0.242% for a uniform oscillation, 0.0815% for a modulated launch around one and 0.329% for a near-zero initial field. For the linear control with a deliberately set to zero, L stays constant within $6\times10^{-15}$ while H changes by 6.62%. Across all trials the measured one-step defect of L agrees with the analytic expression within $2.2\times10^{-13}$ of its initial magnitude. The recovered force has relative RMS error below $4\times10^{-14}$ on the nonlinear trajectories. Accurate prediction of force plainly can coexist with measurable energy variation.

## Reproduction

Run `python3 run.py` with C++17. The program uses a seeded Mersenne Twister, stores the learned coefficients, support counts, scale comparison and all 15 validation trials. The uniform launch uses field 1.1 and velocity 0.12. Modulated values are independent uniform draws in $[0.93,1.07]$ and the near-zero field uses the rough distribution scaled by 0.005. Nonuniform launches use independent random velocities. For each step the simulator initializes the previous frame by $X=q-tp-t^2\nabla V(q)/2$, giving the same initial centered velocity. JSON snapshot entries list time, H, H₂ and L. The two-frame quantity is naturally centered half a tick later. No ground-truth energy labels are used by either decoder.
