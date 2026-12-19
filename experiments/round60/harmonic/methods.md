# What changes in the second-harmonic test?

The [earlier experiment](../../round58/dispersion/report.md) initialized a tag with one oscillation around five internal residues. In this test the same real-valued wave starts with **two** oscillations around the residue cycle. The second harmonic exists at launch. We project it into the neutral packet on two time slices at laboratory time 60 and detect it by the corresponding complex coefficient. No rule changes during evolution. A separately generated moving pilot still supplies the input.

## Prior knowledge and the exact five-site calculation

Moving one step in Y adds the current X coordinate to the internal residue modulo five. For the nth harmonic a residue shift multiplies its complex coefficient by a phase. On the Y-invariant linear subproblem, the ordinary transverse links then give the five-site operator
$$
(H_nq)_j=(4-2\cos(2\pi n j/5))q_j-q_{j+1}-q_{j-1}
$$
where j is X modulo five. The local pulse is not Y invariant. This calculation describes the prescribed microscopic profile inside its slowly varying envelope.

For $n=2$, set $t=(\sqrt 5-1)/4$. Substitution gives the eigenvector $(1,t,t,t,t)$ and eigenvalue $\lambda_2=(5-\sqrt 5)/2$. The eigenvalue at site zero is $2-2t$. The two independent remaining equations follow from $4t^2+2t=1$. All entries are positive, so the extremal eigenvector theorem for the connected shifted nonnegative matrix gives the lowest eigenvalue of H. The normalized cyclic neighbor overlap is
$$
\chi_2=\frac{2t+3t^2}{1+4t^2}=\frac{3+\sqrt 5}{8}=0.654508497\ldots.
$$
The first-harmonic values known beforehand were $\lambda_1=1.03355201$ and $\chi_1=0.74161200$. The temporal frequency used in preparing the new pilot is $\sqrt{1.3+0.25\lambda_2}$. The observed frequencies evolve under the nonlinear field equation.

These eigenvalues and profiles are supplied mathematical inputs. They could be derived without any target trajectories. Previous knowledge of the graph and the choice of a harmonic-specific receiver are part of the experimental design.

## What is transferred?

The [projected dispersion formula](../../round58/dispersion/methods.md) uses the measured prewrite speed, the known tilted Gaussian shape and a rest frequency. It solves a group-velocity condition and predicts the phase slope $\omega-kv$ at the moving center. As in the earlier study, ordinary X hops in the tag equation receive the neighbor overlap factor. No parameter was fitted to the second-harmonic moving records. The primary projected calculation still uses the stationary record of the second harmonic to supply its rest frequency.

The prior_overlap alternative keeps the first harmonic's overlap while using the second rest measurement. Scalar sets the factor to one. Band permits the linear transverse eigenvector to vary with wave number. Kinematic uses a common $\sqrt{1-v^2/1.01}$ multiplying each rest rate. Static uses the rest rate directly. These controls distinguish success of the broader dispersion procedure from evidence for a particular overlap coefficient.

Two stricter predictions use prior first-harmonic stationary records and no second-harmonic clock readings. The shift alternative adds $0.25(\lambda_2-\lambda_1)$ to the squared first frequency. The tangent alternative uses the previously recorded neutral central field f. It propagates two complex perturbations with temporal step $\tau=0.2$,
$$
\frac{z_{i+1}-2z_i+z_{i-1}}{\tau^2}=
\left[-1.1-0.25\lambda_n+0.1\log f_i^2\right]z_i .
$$
The coefficient comes from differentiating the logarithmic term in the Gaussian reduction. The isolated neutral amplitude has linear coefficient −1.3. Differentiation adds +0.2. We use the same logarithm floor as the field solver. The initial perturbation phase increment is $\tau\sqrt{1.3+0.25\lambda_n}$. Take the ratio of their phase slopes from times 60 to 180, and multiply the previously measured first-harmonic rest frequency by that ratio. Both stricter variants then apply the same projected dispersion model for the new mode. The small oscillator approximation ignores the boundary of the spatial write and any phase slips.

The stricter forecast values do not require second-harmonic rest data. Evaluation still checks the actual rest and moving signal amplitudes, phase steps and improvement over ordinary rest. This distinction matters if the rest clock is too weak to score.
