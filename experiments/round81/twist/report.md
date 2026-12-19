# Twisting the arithmetic changes the phase and weakly changes the driven neutral response

**Changing the nearest-link twist from 1 to 2 sent the measured product from ab to 3ab modulo five on every scheduled trial.** The normalized late axial response changed by about 3.22 parts per million in RMS. The B input alone reproduced almost the entire change. Removing both single-input effects left a joint difference around $4×10^{-11}$, below the prespecified $10^{-8}$ effect cutoff. The neutral axis is exactly blind to the sign of the product.

## Fixed geometry and decisions

The [primary protocol](protocol.md) keeps the [R75 transfer](../../round75/transfer/report.md) checker background, forcing, initial data, timestep and detector unchanged. For visible coordinates $x,y,w$ modulo 500 and counter z modulo five, the nearest positive Y link adds one to y and $qx$ to z. Its inverse reverses both changes. The nearest X and W links have no counter increment. All fifth powers are pure visible shifts. W reflection is an exact storage reduction because the source, both initial writes and every rule preserve it.

Use nearest weight $κ=.20890894205034952$, unit weight at stride five and spacetime increments .2. With L the weighted sum of paired differences, the update is

$$u_{t+1}=2u_t-u_{t-1}+.2^2[Lu_t+F(u_t)+s f_t ρ],\qquad F(u)=u(.1\log\max(u^2,10^{-100})-1).$$

The drive amplitude s is +2 or −2. The spatial Gaussian ρ is centered at the origin, width 1.6, truncated at radius eight and normalized to unit volume integral. A raised cosine ramp reaches full amplitude at tick 32. Start both slices at $84.79318771573914(-1)^{x+y+w}$. B adds $.01\cos(2π(z-by)/5)$ to the current slice. Before the third update A adds $.01(-1)^{x+y+w}\cos(2π(5ax+y)/25)$. A missing input adds nothing, distinct from supplying label zero. Each q in 0,1,2,4 receives all 36 input combinations and two drive signs. These are deterministic repeated observations, not independent samples.

### Product detector

At each axial position w from 30 to 90, the detector projects the field onto $\cos(2πz/5)e^{-2πij/5}$ at $x=0,…,9$ and $y=5j$ for $j=-5,…,4$. Divide the sum by 500 to form M. Average $M^2$ over the 61 w values. Threshold the square root of the magnitude of this complex average and multiply the nearest fifth-root exponent by 3 modulo five, undoing phase doubling. The detector uses the same geometry, temporal sample and instructions for every twist. The threshold is $10^{-9}$ with $2×10^{-10}$ as a comparison. The scheduled reading is the twentieth update after A enters, the 22nd update overall.

For nonzero q, the **forecast** was $q^{-1}ab$ modulo five in the original label convention. On each drive sign all three nonzero twists gave 25/25 predicted classes, with every omission rejected. With q=2 or 4 only 9/25 correspond to the original unscaled product, precisely the zero products. For q=0 all 20 cases with nonzero a abstained, and the five with a=0 gave class zero. The largest angular error of any scheduled predicted complex second moment was below $1.84×10^{-7}$ radians. The cutoff tests are separate from the phase calculation.

Twist | Scheduled class | Correct eligible readings over 254 ticks per sign | Abstentions | False omission readings
---|---|---:|---:|---:
1 | ab | 6,240 / 6,350 | 110 | 0
2 | 3ab | 6,217 / 6,350 | 133 | 0
4 | −ab | 6,240 / 6,350 | 110 | 0
0 | 0 when a=0 | 1,268 / 1,270 | 2 | 185

At q=0, 740 of the 5,080 readings for a≠0 also exceeded threshold at other times for each sign. At the weaker cutoff the q=1 positive and negative series respectively have 83 and 86 false omission readings, with four misclassifications on each sign. The scheduled classification is not continuous write detection. The full breakdown is in results.json (`results.json`).

### Why the phase rule is exact without the source

This [additional control](nodrive.md) followed inspection of the q=1 and 2 driven trials. With the drive removed the initial data and graph have exact periods 10,50,2 in x,y,w. The [CPU calculation](nodrive.cpp) evolves only that periodic quotient. In particular an undriven neutral axial profile takes at most two values by W parity. It cannot produce the observed nonconstant inverse-distance profile.

Let $s_0=q^{-1}b$ modulo five. The coordinate change

$$(x,y,w,z)\mapsto (x-s_0, y+5as_0,w+s_0-5as_0,z-by)$$

pulls the b=0 reference problem back to the b problem. The Y increment becomes $qx-b=q(x-s_0)$ modulo five. Both inputs and checker signs transform as required. On the detector comb z is unchanged modulo five, j shifts by $as_0$ and x traverses a complete period. W parity does not affect the projection because $y\mapsto y+25,w\mapsto w+1$ preserves both inputs and the graph, and $j\mapsto j+5$ preserves the detector weights. Inverting x and y at b=0 makes its average real. Hence at each time

$$M_{ab}=e^{2πias_0/5}M_{a0}.$$

For q=0 the analogous translation without changing z is a symmetry for arbitrary $s_0$ at the same b, forcing zero projection if a≠0. With a=0 reflection in y and z makes the projection real. Missing B means a counter-uniform field. Missing A restores the five-site transverse translation with W parity compensation. Both give zero projection. The undriven results (`nodrive.json`) confirm all 36 scheduled decisions per twist and the identities to within $4×10^{-14}$ over all 256 ticks. The localized drive breaks the translations. The accuracy of the corresponding driven prediction is a separate measurement.

## Neutral response

Write $\bar u$ for the mean over the counter at x=y=0. At physical radius $r=.2w$ define

$$R_q(a,b;r)=4π(1+.04κ)r\,\operatorname{mean}_{217…256}\frac{\bar u_{+2}-\bar u_{-2}}4.$$

R=1 is the fixed inverse-distance benchmark. This uses two externally driven trajectories, whereas a product prediction needs one. The scheduled product tick is far earlier. At that tick the no-write ratio ranges from .01193 at radius six down to zero at 18 to numerical precision. At that same tick the q=2 and q=0 pooled differences from q=1 are $9.64×10^{-11}$ and $1.24×10^{-10}$, both below cutoff. The late and early diagnostics cannot be interpreted as simultaneous observations of an established inverse-distance field.

Twist | Passing late profiles | Worst RMS deviation | Worst pointwise deviation
---|---:|---:|---:
1 | 25/25 | .1998% | .3579%
2 | 25/25 | .2000% | .3581%
4 | 25/25 | .1998% | .3579%
0 | 20/25 | 1.1783% | 1.4658%

The q=0 failures all have **b=0**, the spatially uniform but counter-dependent B write. Even with A missing the profile there fails the 1% RMS criterion. This refutes the forecast of universal profile retention. The pointwise errors remain within 2%.

### Which part depends on both inputs?

With ∅ denoting omission, define

$$J_q(a,b)=R_q(a,b)-R_q(a,∅)-R_q(∅,b)+R_q(∅,∅).$$

The table gives RMS differences against q=1 over the indicated input pairs and all 61 radii. The B-alone column uses the five b values. The q=4 twin with b reversed gave an active RMS of $6.15×10^{-14}$ and a joint RMS of $8.65×10^{-14}$. Every case missing B was unchanged across twists. The larger floor $10^{-8}$ therefore controls the registered test.

Twist | All 25 | B alone | Joint all 25 | Nonzero 16 | Joint nonzero 16
---|---:|---:|---:|---:|---:
2 | 3.21630e−6 | 3.21629e−6 | 3.92329e−11 | 3.20482e−6 | 3.65338e−11
0 | 5.96375e−3 | 5.96375e−3 | 7.68037e−8 | 8.93298e−6 | 1.12851e−10

Both raw changes exceed threshold. Only the pooled flat-graph joint contrast crosses it, and that detection disappears for nonzero labels. Matching the decoded label by replacing b with 2b at q=2 still leaves raw RMS $3.20504×10^{-6}$. A fixed output class alone does not prescribe the response. The absolute raw profile change at q=2 is far below the original approximately .2% profile error. Comparing the same visible geometry cancels much of this common error.

### Exact obstruction to signed inference

The reflection $(y,z)\mapsto(-y,-z)$ preserves q, the source and the B write and sends a to −a. The reflection $(x,z)\mapsto(-x,-z)$ sends $(a,b)$ to $(−a,−b)$. Hence either sign change separately preserves the neutral reading on the axis. Inverting x,y,z simultaneously changes q to −q while preserving both labels and the source. These transformations preserve every time step. Thus the neutral profile cannot distinguish opposite signed products or twist chirality even with perfect precision. This argument leaves open measurements away from the axis or with a symmetry-breaking source.

After the independent sign identifications, nonzero labels reduce to a 2×2 table. Removing arbitrary row and column effects leaves exactly one contrast $(R_{11}-R_{12}-R_{21}+R_{22})/4$. It partitions the table in the same way as the classes ±1 versus ±2. Any non-additive response on that table shares this single direction. A nonzero contrast by itself cannot establish a multiplication mechanism.

## Counter nonuniformity and the flat anomaly

Over the 40 late ticks and 61 axial sites, the positive-drive B-alone variance at b=0 is about .005588 for q=1, .005769 for q=2 and 2.772 for q=0. Define a positive sector diagnostic as counter variance plus variance of backward velocity plus half the sum of weighted squared nearest and stride-five gradients after subtracting each endpoint's counter mean. Dividing by that diagnostic plus squared neutral position and velocity gives approximately $1.04×10^{-7}$, $1.13×10^{-7}$ and $4.21×10^{-5}$ respectively. This ratio omits the neutral gradients and the nonlinear potential. There is no separately conserved counter energy. The RMS local source $\overline{F(u)}-F(\bar u)$ at these same sites rises from $1.63×10^{-5}$ on q=1 to .00604 on q=0.

An additional [undriven first variation](modes.py) explains the large flat b=0 response. Let U denote the spatially alternating background amplitude. The derivative $F'(U)=.1\log U^2-.8$ is spatially uniform. The first-order disturbance is $\epsilon B_x\cos(2π(z-by)/5)$ with B periodic modulo five in x, seeded by $B_{-1}=0,B_0=1$. Its paired spatial operator is

$$κ[B_{x+1}+B_{x-1}+(2\cos(2π(qx-b)/5)-4)B_x].$$

For q=b=0 this operator annihilates the constant input. The four-tick transfer of the remaining oscillator is numerically $I+3.985974865\,[(1,-1),(1,-1)]$, where the brackets denote the two equal rows. Its trace is 2 to roundoff, its determinant one, and the increment squares to zero at the ideal tuning. Repeated periods produce secular growth. The predicted variance $\epsilon^2\langle B_0(t)^2\rangle/2$ averaged over late times is 2.81705 versus 2.77195 in the mean of the two driven B-only cases. For q=1,2 and b=0,1,2, and for q=0 with b=1,2, relative discrepancies are below $4.1×10^{-6}$. The mode check (`modes.json`) is a first-order explanation of variance. A separate [mixed derivative study](../../round84/mixed/protocol.md) predicts the source response itself.


## Paired numerical and amplitude checks

The [secondary design](secondary.md) evolves midpoint m and half-difference d of the two drive signs directly. Put $r=d/m$, $H=.1[\log m^2+\log(1-r^2)]-1$ and $L=.1\log[(1+r)/(1-r)]$. The paired onsite terms are $mH+dL$ and $dH+mL$. The [implementation](paired.cu) uses log1p for the small logarithms. This avoids subtracting two large observer fields to resolve a weak drive response. The guard for small m or large r never fired. The detector is unchanged in the primary experiment. Only the neutral response uses this independent integration.

The paired and primary normalized profiles agree within $4.46×10^{-12}$ over the active cases. The paired q=4 reflection twin has RMS discrepancy $1.06×10^{-16}$. The q=2 joint contrast over nonzero labels is $3.64×10^{-11}$ and the doubly centered magnitude contrast is $3.20×10^{-12}$. The latter rose from $4.61×10^{-12}$ over ticks 217–232 to $1.91×10^{-11}$ over 241–256. For q=0 these same two full-window quantities are $1.13×10^{-10}$ and $7.88×10^{-11}$. They are numerically resolved in the paired implementation but fail the frozen effect-size criterion.

The scale checks use both nonzero representatives of each label, with every single-write control. Project each changed profile difference onto its own baseline, reporting the signed coefficient. For the q=2 versus q=1 joint contrast, reversing A gives −1.00568 and doubling A gives 1.99437. Reversing B gives 1.00000, doubling B gives 3.99997, halving B gives .25002. The q=0 versus q=1 coefficients are −.99516, 2.00488, 1.00000, 3.99992 and .25001 respectively. These results are consistent with a leading A B² term. They do not mean the residual is a pure product of labels. These multipliers refer to write amplitudes. B alone already gives a quadratic response. paired.json (`paired.json`) includes the scaling residuals and subwindow scores. The later [fourth-order test](../../round85/angular/protocol.md) checks the joint coefficient directly.

## Reproduction

Use Python 3 with its standard library and a C++17 compiler for the reduced undriven test. From this folder run

```sh
python3 run.py
python3 paired_score.py
python3 modes.py
python3 nodrive.py
shasum -a 256 -c checksums.txt
```

The q files contain raw little-endian doubles for the chosen twist and drive sign. Cases run from −1 through 4 in a then b order. Each contains 256 times, 61 W sites, and seven values consisting of real and imaginary detector projections, axis mean, field and velocity variances, gradient term and mean-force correction. The p files contain paired simulation midpoint mean and normalized response with no detector, using labels −1,0,1,2 for the baseline or −1,1,2 for amplitude controls. The suffix indexes the [amplitude list](paired_launch.py).

[launch.py](launch.py) and [paired_launch.py](paired_launch.py) replay the two GPU studies on the authorized SSH alias cloudml, GPU index 3, with more than 24,000 MiB free and a CUDA toolchain. They use private temporary directories and replace their respective local archives after success. CPU-only replay computes the recorded summaries without rerunning the full dynamics. These are finite-time, finite-volume tests of a prescribed source, observer and input representation.
