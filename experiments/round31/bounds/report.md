# When can one scalar imitate tensor waves?

In an isotropic background a single scalar plane wave has no transverse traceless tidal component at linear order. With preferred spatial axes and derivative couplings, one scalar can reproduce a chosen tensor pattern without disturbing any static metric test. A second independent pattern at the same wavevector and frequency can distinguish these possibilities. It is essential to state which kind of scalar model is being tested.

## What observations already establish

The [LIGO–Virgo GW170814 analysis](https://dcc.ligo.org/public/0145/P170814/015/LIGO-P170814.pdf#page=7) reported a Bayes factor exceeding 1,000 in favor of its pure tensor hypothesis over the pure scalar alternative. That comparison used specified signal and polarization models. It does not test every anisotropic coupling constructed below. The calculations here use synthetic independent noise, idealized known sky position and a deliberately chosen detector network. They do not reanalyze that event.

## Two distinct restrictions

Consider the electric tidal matrix $E_{ij}=R_{0i0j}$ of a weak traveling disturbance. A plane wave with unit propagation direction n is unchanged by rotations about n if its sole amplitude is a scalar and the background and response are rotationally invariant. A symmetric matrix invariant under those rotations must have the form
$$
E_{ij}=(a\delta_{ij}+b n_i n_j)y.
$$
The two transverse diagonal components agree, the cross component vanishes and there are no transverse-longitudinal mixed components. The transverse traceless projection is zero. Frequency dependence, dispersion, and derivatives acting only on the plane wave can change a and b. They cannot supply a second independent spatial direction. The scalar metric of round 30 has a particular longitudinal-to-transverse ratio of two for a unit-speed wave.

The second restriction needs no rotational symmetry. Suppose there is one independent incident Fourier amplitude y and a fixed linear transfer from that amplitude to all detectors. The complex detector data for two separate inputs satisfy
$$
D=[d_1\ d_2]=h[y_1\ y_2].
$$
Thus D has rank at most one for the same frequency, direction, propagation channel and background. Even an arbitrary complex response h cannot give two independent columns. A tensor field with two independent amplitudes can, provided the detectors resolve them and the sources actually excite different combinations. A single coherent waveform can fail this test even if it contains both plus and cross with fixed relative phase.

## A counterexample with unchanged static predictions

In an anisotropic environment let P and X be fixed tensor patterns transverse to one chosen direction. They can be built from two preferred orthogonal unit axes p and q as $P=pp^T-qq^T$, $X=pq^T+qp^T$. Let S be the round 30 scalar detector vector, and use P and X also for the corresponding detector vectors. Consider a response to a scalar with temporal Fourier convention $e^{i\omega t}$. Write $D_t=\partial_t/\omega_0$. The transfer
$$
h=(1+D_t^2)S-D_t^2P-D_t^3X
$$
leaves the static response unchanged and gives $P+iX$ at $\omega=\omega_0$. One can implement this at linear order by adding only time derivatives of y to the original metric perturbation. For a unit-speed plane wave, choose the derivative terms on the original metric to cancel its wave response at the selected frequency and add spatial metric terms with the stated transverse patterns. All static fields annihilate the added derivatives. The detector vectors use the usual common conversion from tidal amplitude to strain at nonzero frequency.

This is a kinematic response example. It supplies preferred axes and a frequency scale, and establishes no stable reciprocal action. A static background gradient or Hessian can also provide preferred directions. Background variation in time, nonlinear frequency conversion, multiple paths with independently variable amplitudes, independent incident directions and multiple propagating branches at one frequency all require separate analysis. The code explicitly checks that comparing two frequencies of this one scalar can incorrectly produce rank two.

## Synthetic detector experiment

Use five ideal long-wavelength equal-arm differential detectors with response $D=(uu^T-vv^T)/2$ for orthogonal arm unit vectors u and v. The pairs are x and y, their 45-degree rotation, x and z, their 45-degree rotation, and a 45-degree rotation of y and z. Let $n=(2,3,6)/7$, $p$ parallel to $n\times z$ and $q=n\times p$. Contract each detector with P, X and $nn^T$. A differential detector has zero trace so the breathing and longitudinal responses are proportional. A pure trace wave gives no signal. The measured nonzero isotropic scalar direction is S from $nn^T$, whose normalized projection onto the tensor subspace has length 0.2164.

Generate two complex inputs at exactly the same frequency and sky position. The per-input signal-to-noise parameter is the Euclidean norm of the noiseless detector column divided by the single real-quadrature noise standard deviation. Add independent unit Gaussian noise to each real and imaginary component of each detector. This definition is specific to the synthetic study.

* For the isotropic scalar test, fit a separate complex amplitude along S to each column. The residual norm squared is chi-squared with 16 degrees of freedom under the hypothesis. The corresponding tensor fit uses two complex amplitudes per column and leaves 12 degrees of freedom. Each test uses its own one-percent rejection threshold.
* For the arbitrary single-response test, project both columns onto a fixed orthonormal pair U,V spanning the network's tensor response and compute the smaller singular value of the resulting complex two-by-two matrix. Under rank one there is a fixed unit input combination that annihilates the signal. Its projected noise has four independent unit real Gaussian components. The smallest singular value is bounded above by the norm of this combination. A threshold of 3.64372 therefore gives at most one percent false rejection for any fixed rank-one response. Projection is applied before this threshold. Full five-channel noise would require a different threshold.
* To allow imperfect repeatability, suppose noiseless rank-one D is perturbed by an unknown matrix F with Frobenius norm at most $\epsilon\|D\|_F$, where $\epsilon=0.05$. Let Y be the noisy five-by-two observation. A conservative cutoff for the same projected singular value is
$$
3.85490+\frac{\epsilon}{1-\epsilon}(\|Y\|_F+6.32431).
$$
The constants are the 99.5 percent quantiles of the four- and twenty-dimensional Gaussian noise norms. Combining the two bounds by a union bound keeps false rejection below one percent up to rounding. The code uses unrounded quantiles. This is a robustness allowance. We did not randomly inject a five-percent calibration drift.

## Results

With orthogonal tensor columns U and V at a signal-to-noise parameter of 8 each, the rank test allowing five percent uncertainty rejected single-response explanations in 3,980 of 4,000 trials. At a parameter of 5 this fell to 1,028 of 4,000. Without the uncertainty allowance those counts were 4,000 and 2,797, respectively.

At the same level of 8, replacing the second column by the normalized $U+0.2V$ gave only one rejection in 4,000 trials with the allowance. Its angular separation is about 11.3 degrees in response space. The smaller noiseless singular value dropped from 8 to 1.115. The isotropic scalar fit still failed in all 4,000 of those cases. Rejecting isotropy is far easier here than establishing two independent response directions.

For two repetitions of the same $P+iX$ pattern at level 12, the isotropic scalar hypothesis failed in 4,000 trials. The rank-one hypothesis failed only five times without the allowance and zero times with it. A tensor fit failed in 39 trials, consistent with its nominal one-percent rejection rate. A true isotropic scalar at level 12 produced 31 false rejections of the isotropic fit. The true rank-one rejection bound is conservative. These frequencies are simulation estimates and depend strongly on network geometry, modeled noise and input diversity.

Run python3 run.py. The code uses 4,000 trials per configuration and 25 configurations, reusing the same seeded noise across configurations for paired comparisons. The results reproduced byte-for-byte. The test requires a fixed response across the two inputs. A collection of unrelated astrophysical events from different sky positions cannot simply be substituted for those two columns.
