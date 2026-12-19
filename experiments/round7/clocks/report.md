# Can measured light and clock data predict a massive probe's transit?

**Result.** A smooth reconstruction gives a coordinate transit time of 50.439187, close to the independent trajectory calculation of 50.439169. Yet another static metric reproduces all 25 ideal sampled clock rates and 24 light delays exactly and turns the particle back before the second clock. Even an exact fit at the instruments is not a guarantee of transit. A quantitative bound on interstation variation resolves this particular ambiguity.

## Synthetic measurements and held-out dynamics

Use a static diagonal chart in 1+1 dimensions with calibrated rods, $c=1$ and $ds^2=-N^2 dt^2+dx^2$. The data generator sets $N(x)=1-0.25\,\mathrm{sech}^2(x/6)$. The inverse algorithm never receives this profile or any trajectory data. A stationary clock at $x_i$ reads $R_i=d\tau_i/dt=N(x_i)$ against a common calibrated coordinate reference. A light pulse between neighboring stations gives $L_i=\int_{x_i}^{x_{i+1}}dx/N(x)$ in coordinate time, obtainable from half a round trip in this reciprocal static background. With an unknown spatial scale, these would measure its ratio to N. Here proper spacing is supplied.

Set $q=1/N$. From the measured clocks use $Q_i=1/R_i$. Fit a cubic Hermite interpolant H per link using centered slopes and second-order one-sided endpoint slopes. For fractional position $u$ on a link of width h set

$$
\widehat q(u)=H(u)+30\left(L_i/h-\int_0^1 H(v)dv\right)u^2(1-u)^2.
$$

The added function preserves both endpoint values and slopes. Its coefficient enforces the measured link mean because $\int_0^1 u^2(1-u)^2du=1/30$. This is one explicit $C^1$ reconstruction in a space of possibilities. No least-squares fit to the answer is performed.

Launch a unit-rest-mass probe at $x=-12$ with rightward local speed 0.4, observed by a stationary clock and rod. Assume it follows the timelike geodesic of the same metric. The Killing energy is $E=N(-12)/\sqrt{1-0.4^2}$, estimated via the measured launch clock. Normalization then gives

$$
T=\int_{-12}^{12}\frac{q(x)\,dx}{\sqrt{1-1/(E q(x))^2}}.
$$

A forward crossing requires $Eq>1$ along the path. The estimator uses the minimum of the five degree-four Bernstein coefficients of each cell as a lower bound on its polynomial. If any bound fails it abstains. Failure of the bound is not a declaration of reflection. Otherwise integrate by Simpson's rule, 16 subintervals per link.

The independent target is obtained from Hamilton's equations for $\mathcal H=N(x)\sqrt{1+p^2}$ with $p_0=0.4/\sqrt{1-0.4^2}$. Fourth-order Runge–Kutta with linear interpolation of the endpoint crossing gives 50.439168891 at step 0.0025, versus 50.439168884 by direct quadrature on 8,192 subintervals. The one-way light time is 27.518711117 and the true launch energy is 1.071817859. These are coordinate times.

## Sensitivity to measurement quality

Each launch uses independent zero-mean Gaussian fractional errors on the sampled clock rates and the link delays. This assumes separately calibrated delay measurements. Converting raw half-round-trip times with the same noisy local clocks could introduce correlations. Each cell count uses 600 seeded trials, with shared standardized draws across noise levels. Errors and empirical quantiles condition on certified predictions.

| Links | Clean prediction | RMSE at 0.1% noise | RMSE at 0.5% noise | Abstentions at 0.5% |
|---:|---:|---:|---:|---:|
|6|50.456594|0.1469|0.7366|0/600|
|12|50.439688|0.1377|0.6918|2/600|
|24|50.439187|0.1504|0.7595|6/600|
|48|50.439170|0.1410|0.7090|13/600|

No trial abstained at 0.1%. For 24 links at 0.1%, the central 95% of sampled errors ran from −0.2683 to +0.2837. This is a simulation distribution, not a confidence interval from physical data. A systematic fractional shift $0.01\exp[-((x+12)/2)^2]$ in the clock rates, leaving light measurements unchanged, shifted the mean error to −1.2964. More stations do not remove a calibration error at the origin of the energy estimate. The inversion does not enforce a known closed-form background.

## Exact observational counterexample at unit spacing

Perturb the **inverse** lapse only within the first open link:

$$
q_a(x)=q(x)-a\sin^5(2\pi(x+12)),\qquad -12<x<-11.
$$

Outside use the original q. This positive profile is $C^4$ for the two amplitudes tested. The added term vanishes at all integer clock locations and integrates to zero over the link by half-period antisymmetry. Hence all measured rates and times, including any sums of adjacent link times, are identical even without noise. Launch energy is unchanged. At $a=0.05$ the probe still transits but takes 50.521329. At $a=0.15$ the lapse at −11.75 rises to 1.150071, above E, forcing a forbidden region. The first turning point is near −11.823652. An additional clock at −11.75 or a split-link delay would reveal the perturbation. This example preserves the measured rods and light data while violating a smoothness bound, not the geodesic postulate.

A quantitative prior changes the answer. If $|q''|\le M$, the linear interpolation error per link is bounded by $Mh^2/8$. For clean clocks the condition $E(\min_i Q_i-Mh^2/8)>1$ guarantees transit for every interpolant obeying that bound. For the generating profile $N\ge3/4$, $|N'|\le1/12$, $|N''|\le1/72$ give $M=0.057614$ rounded up. At unit spacing the lower bound on q is 1.01078, safely above $1/E$. This prior is additional information, not deduced from the clock readings. With noisy clocks one must lower-bound both the sampled q and launch energy before applying the certificate. It ensures passage, not a unique duration.

## Scope and reproduction

This tests operational inference in a stipulated static metric family. It does not show that a discrete group constructs rods, that actual matter follows the fitted metric, or that gravity arises dynamically. The withheld trajectory assumes that metric coupling independently of the reconstruction. Run `python3 run.py` in this directory, Python 3.9+ standard library. The output `results.json` includes step studies, errors, quantiles, abstentions and counterexamples.
