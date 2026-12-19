# Can measurements away from the source distinguish two matched spectra?

At the origin, three late-scale measurements with 1% log noise distinguish these two graphs with optimal accuracy of only 50.13%. Six spatial readings with unknown effective width and noise of standard deviation 0.03 distinguished all 2,000 simulated cases at sufficiently large offsets. At smaller offsets the same protocol succeeded in 50.45% of trials. This discriminates between the two stated hypotheses. A measurement of spreading along one direction cannot determine dimension without assumptions about the dynamics.

## Two hypotheses

Use the same XY arithmetic factor with central period 12 in both graphs. Let W and U denote the two remaining reversible instructions, with $L_G=2I-G-G^{-1}$. Define the positive spatial operator H as $L_X+L_Y$ plus an additional part.

* Graph 3 has a single additional integer coordinate. W adds one and U adds N = 65. Take $H_{\mathrm{extra}}=L_W+L_U$.
* Graph 4 has two independent additional integer coordinates. W and U add one on their respective axes. Take $H_{\mathrm{extra}}=\kappa(L_W^2+L_U^2)$.

As in round28/dimension, choose $\kappa=\Gamma(1/4)^4(1+N^2)/(64\pi^3)=367.97999\ldots$. The two hypotheses have different growth dimensions. Both local heat traces have the same leading coefficient times $t^{-3/2}$ at large t. The local agreement comes from a single quadratic direction in the first model and two quartic directions in the second, in addition to the shared XY factor.

## Observable and ideal measurement limits

For a displacement reached by $W^m U^n$ from the origin define
$$
C_t(m,n)=\frac{\langle W^m U^n o|e^{-tH}|o\rangle}{\langle o|e^{-tH}|o\rangle}.
$$
This is a normalized correlation after filtering spatial power by $e^{-tH}$. Equivalently one can start from spatial white fluctuations, apply the smoothing operator $e^{-tH/2}$ and measure a normalized covariance. Here t is a filter scale. This is not an assumption that the fourth-order operator generates random walks or that real-time wave intensities are heat kernels. We model independent errors on estimated correlations, assuming enough raw samples or repeated preparations to support the chosen precision. The cost of estimating such correlations from a physical device is outside this test.

The XY contribution cancels exactly. Write $\ell(q)=4\sin^2(q/2)$ and let $F_t(j;f)$ be the average of $\cos(jq)$ on $[0,\pi]$ weighted by $\exp[-t f(q)]$, normalized to one at j = 0. The two exact lattice predictions are

$$
C_3=F_t(m+Nn;\ell(q)+\ell(Nq)),\qquad
C_4=F_t(m;\kappa\ell(q)^2)F_t(n;\kappa\ell(q)^2).
$$

At scales 4,096, 16,384 and 65,536 we first considered the **unnormalized** origin response. Its log vectors differ by Euclidean distance 0.00006381, calculated by cancelling the common log XY factor. With two equally likely models and known means separated by d, independent Gaussian errors of standard deviation σ give optimal binary accuracy $\Phi(d/(2\sigma))$. This follows by projecting onto the difference vector and splitting at its midpoint. At σ = 0.01 the result is 50.13%.

For measurements of the normalized correlation on both axes at one common offset across the same three scales, take σ = 0.03 in absolute correlation units. With known calibration, ideal accuracy at offsets 1, 8, 16 and 32 is 50.12%, 57.84%, 78.34% and 99.88%. These are limits for different data from the origin test. The assumption of independent, equally precise correlations at all offsets is consequential.

## Unknown scale and withheld predictions

Use only the U direction. Generate synthetic records from the full lattice integrals. Fit two continuum profiles with unknown width w at the first scale $t_0=4096$. With $x=n/[w(t/t_0)^\beta]$, the profiles are
$$
C_3^{\mathrm{fit}}=\exp(-x^2/4),\quad\beta=1/2,
\qquad C_4^{\mathrm{fit}}=\frac{\int_0^\infty e^{-z^4}\cos(zx)\,dz}{\int_0^\infty e^{-z^4}\,dz},\quad\beta=1/4.
$$
These follow from the small-q limits after scaling q. Search 141 logarithmically spaced widths from 16 to 256 independently for both profiles. Select the profile and width minimizing squared residual on the training data, then predict the exact correlations at scale 65,536 and offsets 64, 128 and 192. No measured responses at the last scale enter the fit. No direct tests of the coordinate relation enter it either.

For each configuration use 1,000 noise realizations per hypothesis at fixed underlying parameters. At σ = 0.03, train at 4,096 and 16,384 with three offsets per scale.

* Offsets 4, 8 and 12 gave 50.45% correct. The selected fits had withheld RMS errors of 0.310 and 0.341 for graphs 3 and 4 respectively.
* Offsets 16, 32 and 48 gave 78.7% correct. Offsets 32, 64 and 96 gave 98.05%.
* Offsets 64, 128 and 192 gave 2,000 correct decisions in 2,000 trials. The selected fits had withheld RMS errors of 0.00385 and 0.01428. Fitting the wrong model in each case gave 0.1202 and 0.2445. The finite run provides no guarantee of error-free identification.
* For the widest offsets, using the first scale alone gave 94.6% with three samples. Repeating those three measurements with fresh noise at that same scale gave 98.3% with six samples. Raising σ to 0.10 with two scales and six measurements reduced accuracy to 88.45%.

## Testing the geometry separately

Send a marker through 65 W steps and one inverse U step. The marker returns exactly in graph 3, while graph 4 ends at the distinct site (65,−1). With no direct identity readout, its normalized correlations are one on graph 3 and 0.52837, 0.73826 and 0.86206 on graph 4 over the three scales. Access to this particular protocol presupposes knowledge of the proposed long relation. An experimenter who knows neither N nor the available directions would need to search and validate relations. A single successful relation alone also cannot establish that no further compact directions exist.

The distinction matters because one could place a quadratic U dispersion on a graph with two independent hidden translations. The normalized U correlation cancels any separate W factor, making that factor invisible. For instance a graph with an independent additional W axis could reproduce the U profile of graph 3 exactly by implementing its entire U-accessible sector and adjoining an unobserved independent coordinate. The successful two-model inference gains force when the relation test corroborates it.

Run python3 run.py with the standard library. For lattice integrals the exponential tails beyond the sampled intervals are bounded pointwise by $e^{-55}$ using the linear lower bound on the half-angle sine. Doubling integration resolution changed the off-site correlation vectors by less than $10^{-10}$ in Euclidean norm and the local factors by less than $10^{-10}$ relatively. The continuum fit uses midpoint quadrature to 3.5 in steps of 1/32. In results.json the two model columns are ordered 3, 4. Each withheld RMS triple contains the graph-3 fit, graph-4 fit and selected fit. The value 2 in the field both denotes repetition of the first scale.
