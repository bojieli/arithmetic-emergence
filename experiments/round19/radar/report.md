# Can timed echoes recover a three-dimensional arrangement of detectors?

At spacing 0.1, four frequencies on 86 two-way links sufficed to predict the distances on the remaining 190 links with 0.0181% relative RMS error for internal harmonic one. A model ignoring lattice dispersion gave 1.667%. Adding an estimate of the directional dependence allowed predictions of the echo times themselves at a fifth frequency, with 0.01535% RMS error. The experiment assumes a stationary, homogeneous, three-dimensional Euclidean embedding and common clock units. It tests operational reconstruction within those assumptions.

## What the observer gets

Twenty-four labeled sites have hidden coordinates. Four labeled reference sites form a noncoplanar tetrahedron. Supply every link between them and every link from them to the other twenty sites. Withhold all links among the latter twenty. No anchor coordinates, axes, angles, spacing, mass or harmonic labels enter the distance estimator. The observer knows which frequencies belong to a common excitation, the three-dimensional prior and the unit limiting speed. The launch protocol can identify a link and target the correct outgoing and returning branch. This is a timing inference test with ideal instantaneous turnaround. Calibrated clock rates are required, though clock offsets cancel. With no speed unit a common length rescaling is invisible.

Run independent experiments for $r=0,1,3$, angular frequencies $2.3,2.7,3.4,4.7$, and grid spacings 0.2 through 0.0125 by halving, plus the exact continuum. Use the effective rotor with continuum internal mass $M=m_r^2=1+(2\pi r/12)^2$ and lattice discretization only in the three base directions. There is no central finite-difference correction in this test. One seeded array is shared across runs. The base box is infinite.

## Computing and inverting the times

Write u for the unit line of sight, d for distance, ω for frequency and v for the magnitude of the group velocity. Choose the low-momentum branch and let $p=\omega v$. Differentiating the dispersion relation gives $\sin(h k_i)=h p u_i$, where h is the lattice spacing. The forward solver uses bisection on
$$
\omega^2-M=\sum_{i=1}^3 \frac{2p^2u_i^2}{1+\sqrt{1-h^2p^2u_i^2}}.
$$
The measured two-way time is $T=2d/v$. To invert, expand in h with bounded frequency and write $B=h^2\sum_i u_i^4/4$. Then
$$
(2/T)^2=d^{-2}(1-M/\omega^2)[1-B(\omega^2-M)]+O(h^4).
$$
Fit the measured squared speeds separately on each link using the three frequency functions $1,1/\omega^2,\omega^2$ and coefficients a,b,c. At this order $a=(1+2BM)/d^2$, $b=-(M+BM^2)/d^2$, $c=-B/d^2$. Thus $s=\sqrt{a^2-4bc}$ estimates $1/d^2$, $-2b/(a+s)$ estimates M, and $-c/s$ estimates B. The continuum comparison omits the third frequency function. At coarse spacing some of those two-coefficient fits imply a negative mass squared, flagged in the JSON. All noiseless three-coefficient fits have positive mass squared. One frequency alone in the isotropic continuum cannot distinguish unknown mass from distance.

Fix the origin and axes via the four labeled anchors. Form scalar products from squared distances to anchor zero and the other anchors. Triangular factorization with positive diagonal constructs the anchor positions. Solving the three linear equations for every further site gives all positions up to rigid motions and global reflection. The inferred distances through these coordinates predict the held-out links.

Finally fit the fifteen coefficients of a homogeneous quartic in reconstructed directions to the training estimates of B. This avoids assuming alignment of the reconstructed axes with the lattice. Predict the remaining timing observations at angular frequency 4.1 using the inferred directions and distances, fitted B and median training mass squared. These are predictions on new links and a new frequency, with the same dispersion family.

## Error checks

For r = 1 the corrected RMS relative distance errors at h = 0.2, 0.1, 0.05, 0.025 and 0.0125 are 0.003332, 0.0001810, 0.00001094, 0.0000006781 and 0.00000004229. The errors approach fourth order. At 0.1, the fifth-frequency time error using the corrected distances but ignoring the fitted directional term was 1.209%. Including the term reduced it to 0.01535%. For r = 0 and 3, the respective corrected distance errors at this spacing were 0.0192% and 0.0103%.

Across 40 realizations at each level of independent Gaussian relative timing noise, the mean held-out distance RMS errors for r = 1, h = 0.1 were 0.0211%, 0.1177% and 1.1634% for 0.001%, 0.01% and 0.1% timing noise. These simulations fix the geometry. The 190 errors share reference links and are correlated.

As a finite-bandwidth check, form a coherent return from the exact phase $2d\,k(\omega)\cdot u-\omega t$ with a Gaussian spectral amplitude truncated at six standard deviations. For each component the group direction remains u. An ideal reflector preserves frequency and adds no frequency-dependent delay. Over four sample links and four frequencies the maximum relative deviation of the envelope peak from the group time was 0.00119% at bandwidth 0.01 and 0.00974% at 0.03. Doubling frequency resolution changed the fractional timings by less than $5\times10^{-8}$. This checks a subset of ideal spectral packets with no geometrical spreading. The inversion uses group times.

## Exact ambiguity

Put all four reference sites in the plane z = 0. Reflect just one other site from (300,500,600) to (300,500,−600). Every timing to the references is identical even at finite spacing, since the forward equation uses only squared direction components. Yet its separation from (1000,700,800) changes from about 755 to 1,578. A noncoplanar reference or a suitable extra link can distinguish these placements. No amount of frequency diversity on the existing links resolves this ambiguity.

Run python3 run.py using the standard library. The JSON contains the input geometry, seeded noise trials, finite bandwidth checks, summary errors, and ambiguous control.
