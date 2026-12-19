# What can be identified from two launch observables?

## Preparing paired initial states

The experiment uses the same real log-wave recurrence, periodic grid and rotating second internal harmonic as [the spatial forecast](../../round64/tangent/methods.md). The five internal copies are initially equal in the neutral state. We prescribe a Gaussian transverse profile with width multiplier $d$,
$$
G_d(X,Y)=\exp[-0.05(X^2+Y^2)/(1.01d^2)].
$$
A neutral state at launch and the previous tick is $b=G_d a$, where $a$ contains the peak amplitude, axial envelope and oscillator evaluated with the prescribed boost. The independent pilot adds an internal perturbation shaped by $G_d$, with peak scale 0.004 independent of the neutral peak. After 46 time units we write the pilot's second harmonic at half strength, inside radius eight, rotated by one of four angles. We then observe 120 units of freely propagating nonlinear dynamics. Every forecast knows the time of writing and launch phase.

The two proposed inputs are the neutral discrete energy E at launch and the energy-center velocity V over the preceding tick. The diagnostic is evaluated on the same full spatial state used by the simulation. In particular, V is a measured velocity. The nominal boost used in preparing a launch can differ from V.

For two controls we choose a different transverse width and numerically solve for a peak amplitude and nominal boost giving the same E and V. Here is a fast way to do this without evolving a packet. Write $L_{xy}$ for the transverse graph Laplacian restricted to equal internal copies. Define
$$
S=\sum G_d^2,\quad D=(L_{xy}G_d)/G_d+0.2\log G_d,
\quad \mu=\langle D\rangle,\quad \sigma^2=\langle (D-\mu)^2\rangle,
$$
where the normalized weights are $G_d^2/S$. For separable profiles the means and variances of the two transverse contributions add. This identity concerns the two prescribed slices at launch only. The profile need not remain separable.

Let $a_0$ and $a_-$ be the axial factors at launch and one tick earlier. The centered velocity on either slice, divided by $G_d$, equals
$$
(a_0-a_-)/\tau \pm (\tau/2)[L_w a+(D-1+0.1\log a^2)a].
$$
The plus sign uses the launch slice, the minus sign the previous slice. Averaging its square replaces D by $\mu$ and adds $(\tau a/2)^2\sigma^2$. Periodic summation by parts turns the integrated transverse spring term into $-\sum G_d L_{xy}G_d$. Thus the integrated potential plus transverse spring density divided by S is $(1.1-\mu-0.1\log a^2)a^2$. Add the axial spring density and kinetic terms. The resulting sequence determines the circular center. Multiplying its sum by $0.004\times5S$ gives the energy diagnostic. This expression uses the unclipped product identity, with negligible tails. For speed the axial construction omits sites beyond index 165 from the origin at launch. We recompute both observables on the GPU including the complete lattice and actual logarithm regularization, and test the numerical agreement.

## Three forecasts

* **Full spatial perturbation.** Supply both complete initial slices. Propagate the neutral field and the linearized second harmonic on the full graph. Apply the known mask and amplitude at the write. This gives a phase reference without using a nonlinear pilot measurement.
* **Initial profile projection.** With prescribed width and nominal boost, project the transverse shape onto the [stationary profile](../../round65/modesum/methods.md). The coefficient multiplying the neutral axial amplitude is the usual scalar least-squares coefficient. For the tag, weight both profiles by the transverse cell eigenvector. Evolve 96 transverse modes before writing and 192 afterward using the axial recurrence.
* **Energy and initial velocity.** Round E and V to eight significant digits. Find the stationary-profile launch amplitudes and nominal boost reproducing them using the same two-slice formula and Newton iteration. The pilot variation uses the fixed peak and transverse stationary shape. The projected solver then proceeds as before, with identical input for each matched pair. No target trajectories enter this inference.

The two reduced predictors generate their own center estimates. The true angles are scored at the actual neutral center. No true center data after launch enter the reduced forecast. Width, amplitude and nominal boost are explicit inputs to the other two predictions. Conditioning on a measured center trajectory, stress or transverse width would be a different information set.

## A test applying to every two-input estimator

For equal reported E and V a deterministic estimator must make an identical prediction for both launches at a given elapsed time. Let $f_i$ be the observed full mean rate for each of the two targets and $s_i(t)$ their local slopes. By the triangle inequality every common local forecast has worst normalized error at least
$$
\max_t\frac{|s_1(t)-s_2(t)|}{f_1+f_2}.
$$
The same bound applies to mean rates by using the two full slopes in the numerator. Each slope is obtained by least squares on unwrapped phase. The bound tests the measured variation in rate, even if the predictor is allowed to vary arbitrarily with time.

For phase trajectories with identical programmed angle, use half of the maximum shortest circular separation for absolute phase, or half of the maximum difference in unwrapped changes from writing for integrated phase. The bounds concern the two defined rounded numbers. They do not imply mathematical equality of the two unrounded numerical initial states. A lower bound below the error tolerance cannot certify the existence of an estimator that passes every test.

## Supplementary third observable

The neutral record at launch contains the real field interpolated at its circular energy center, which we call B. We use the measured B rounded to eight significant digits. The distinction between B and the nominal peak matters at that precision. We compute B in the product formula by the original four-point interpolation along W at the calculated center. The transverse center is exactly at the origin by symmetry.

Take the three unknowns to be transverse width, neutral peak and nominal boost. Start at width 1, peak B and boost V, then solve the three observation equations by Newton iteration using a forward-difference Jacobian. No launch labels enter this solve. The likelihood of alternate solutions for broadly different initial states is not assessed. Supplied with the recovered parameters, the GPU solver reconstructs the initial neutral and perturbation slices analytically using the same Gaussian and boost conventions. It then makes a new three-dimensional prediction without observing a later phase. This separates the amount of launch information from the cost of simulating the spatial dynamics.
