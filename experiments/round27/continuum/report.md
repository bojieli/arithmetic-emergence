# Two exact resonances on a continuum torus

The inputs **(1,1), (3,−1), (2,3)** admit a periodic continuum geometry with both stages resonant. Each ordered pair gives internal and axial Fourier indices. The path passes through (4,0) and reaches (6,3). A nonlinear Fourier simulation at amplitude 0.03 leaves 9.20% of the final output amplitude when the intermediate pair is suppressed. A one percent increase in the axial fundamental leaves 2.84%. These are conditional responses in a tuned field.

## Parameters for reproduction

Use a continuous internal circle of length 9.979832855149462 and an axial circle of length 7.262509980211852. The internal fundamental wavenumber is $h=0.6295882304218697$ and the axial fundamental is $q=0.8651534144943511$. Here h is a wavenumber, with no lattice spacing in the continuum equations. The two lengths were **chosen** to meet the resonance conditions. In particular the internal circumference differs from the value 12 in earlier runs.

Freeze two transverse Gaussian profiles as in round 26. On these two periodic coordinates evolve
$$
u_{tt}=(\partial_x^2+\partial_z^2)u-(1.2-0.1\log |u|^2)u.
$$
The neutral background rotates as $e^{i\Omega t}$ with $\Omega=\sqrt{1.2}$. Define
$$
D_{rj}=r^2 h^2+j^2q^2,\quad
\nu(D)=\sqrt{D+2.3-\sqrt{5.29+4.8D}},\qquad
v(D)=0.1/(D-\nu^2+2\Omega\nu-0.1).
$$
For the three input modes, set field and velocity at zero from the value and time derivative of
$$
e^{i\Omega t}\left[1+\epsilon\sum_{(r,j)}
\left(X_{rj}+v(D_{rj})\overline{X}_{rj}\right)\right],\qquad
X_{rj}=\exp[i(rhz+jqx+\nu(D_{rj})t)].
$$
No other inputs are imposed. The zero mode is present throughout and allowed to evolve. The smallest nonzero spatial eigenvalue is 0.39638134, above the instability band $0<D<0.2$. This checks the linear nonzero modes of the reduced model. It does not give long-time nonlinear stability.

|Role|Indices|Relative frequency ν|Partner v|
|---|---|---:|---:|
|A|(1,1)|0.4009499421|0.0567360362|
|B|(3,−1)|1.2313702541|0.0185272783|
|C|(2,3)|1.9738843237|0.0115603144|
|Intermediate I|(4,0)|1.6323201961|0.0139784547|
|Output F|(6,3)|3.6062045199|0.0063282210|

## Why an exact solution exists

Let $f(h,q)=\nu_A+\nu_B-\nu_I$ and $g(h,q)=\nu_I+\nu_C-\nu_F$. The function ν is strictly increasing on $D>0.2$ by differentiating its square. Hence f increases strictly with q. On the interval $0.62958823\le h\le0.62958824$ the values of f at q = 0.85 and 0.88 have opposite signs uniformly. This gives a unique continuous first root $q(h)$ in that range.

The script checks these inequalities with rational interval bounds. For each h endpoint it brackets the first root by 52 bisections, then evaluates lower and upper values of g using monotonicity of each frequency separately. Every square root is enclosed by integer square roots on a grid of step $10^{-26}$.

|h|Enclosure of $g(h,q(h))$, rounded outward|
|---|---|
|0.62958823|$[-1.963,-1.962]\times10^{-10}$|
|0.62958824|$[4.454,4.455]\times10^{-9}$|

The intermediate value theorem guarantees a simultaneous root. The stated floating-point parameters approximate one, with both residuals below $10^{-14}$. The alternative initial pairs A+C and B+C miss their respective sum frequencies by −0.60924439 and +0.55869048. The search considers distinct labels a,b,c from 1 through 6 with a less than b and $a+b\ne c$, axial indices $(1,-1,m)$ for m from 1 through 5, and sign-changing brackets in h between 0.46 and 2. It found 30 candidates. This is a search over sampled intervals, with no claim of completeness. Only the selected case receives the rational existence check.

## A prediction before finite-amplitude integration

For two distinct incoming modes with partner ratios a,b and an output with partner ratio c and frequency w, the round 25 resonant amplitude coefficient is
$$
G=\frac{0.1[1+a+b-ab+c(ab+a+b-1)]}{2[w+\Omega+(w-\Omega)c^2]}.
$$
The numerator projects the quadratic logarithmic force onto the output eigenvector. The denominator is the derivative of its dispersion matrix projected onto the same vector, in magnitude. Here $G_{AB}=0.01945291327$ and $G_{IC}=0.01083864041$. Integrating the linearly growing intermediate source gives a leading double-resonant contribution of magnitude
$$
\tfrac12 G_{AB}G_{IC}\epsilon^3t^2
=0.000105421566\,\epsilon^3t^2.
$$
This is the leading secular term for that path, excluding direct cubic terms, other paths and depletion. At $\epsilon=0.005$, time 1280, it predicts 0.0000215903 and the nonlinear simulation gives 0.0000215000.

## Independent Fourier test

Run python3 run.py with a C++17 compiler. The script builds spectral.cpp in a temporary directory. The solver differentiates with the exact continuum Fourier symbol on the retained modes using a radix-two FFT, evaluates the logarithmic force on the grid, and uses a fourth-order symmetric composition of drift-kick-drift steps. The logarithm has a squared-amplitude floor of $10^{-300}$. This is a pseudospectral collocation method. Nonlinear aliasing is possible. We check spatial convergence by doubling both grid sizes at fixed physical lengths. Blocking projects both signs of (4,0) out of every acceleration update and changes the dynamics deliberately.

|Grid per axis|Step|ε|Control|Output at 640|Output at 1280|
|---:|---:|---:|---|---:|---:|
|32|1/32|0.03|Matched|0.00112869|0.00397875|
|64|1/32|0.03|Matched|0.00112869|0.00397875|
|32|1/64|0.03|Matched|0.00113169|0.00399825|
|32|1/32|0.03|Blocked|0.00018441|0.00036591|
|32|1/32|0.03|q raised 1%|0.00003825|0.00011313|
|32|1/32|0.005|Matched|0.00000545|0.00002150|
|32|1/32|0.005|Blocked|0.00000086|0.00000171|

The clean 32-grid intermediate reaches amplitude 0.016711 at time 1280. The output at that time changes by less than $5\times10^{-15}$ on doubling spatial resolution and by about 0.49% on halving the time step. Temporal error thus limits the quoted precision. The largest sampled relative energy and charge drifts are below $1.03\times10^{-8}$ and $3\times10^{-15}$. These diagnostics use the spatial averages of kinetic plus spectral gradient energy plus $(1.3-0.1\log |u|^2)|u|^2$ and of $2\operatorname{Im}(\bar u u_t)$. At 32 points per axis the intensity in the outer two Fourier bands stays below $2.2\times10^{-18}$ at recorded times in the matched 0.03 run.

The JSON stores each run's grid size, steps per unit time, q, h, ε, blocking flag and duration. Each trace stores time, intermediate and final absolute Fourier amplitudes, energy, charge and outer-band intensity. The readout selects the entire index pair. Internal label 3 alone would conflate the input (3,−1) with the possible output (3,4). The experiment establishes a tuned pathway, without establishing a general adder or independent reuse of the result.
