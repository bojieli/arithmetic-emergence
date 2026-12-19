# Can the same torus support other resonant sums?

**One exact internal triple survives the search. Several other triples nearly match for a finite time.** With the geometry of round 27 held fixed, replacing input (2,3) by (11,11) produces the new output (15,11). Its amplitude reaches $7.2801\times10^{-6}$ at time 1280. Suppressing the shared intermediate (4,0) and its opposite leaves 7.95% of that amplitude.

## What is held fixed

An ordered pair gives the internal and axial Fourier indices. Use the positive lower branch of the rotating neutral background of the logarithmic wave equation on two circles. The internal fundamental is $h=0.6295882304218697$ and the axial fundamental is $q=0.8651534144943511$. For any index pair X = (r,j),
$$
D_X=r^2h^2+j^2q^2,\qquad
\nu_X=\sqrt{D_X+2.3-\sqrt{5.29+4.8D_X}} .
$$
Addition is ordinary index addition on the continuum torus. There is no wrapping of output labels in the search. All nonzero D exceed 0.2.

For $A=(a,i), B=(b,j), C=(c,k)$ score the chain through $I=A+B$ to $F=I+C$ by
$$
\delta_1=\nu_A+\nu_B-\nu_I,\qquad
\delta_2=\nu_I+\nu_C-\nu_F,\qquad
s=\max(|\delta_1|,|\delta_2|).
$$
For each bound R, allow distinct internal labels from 1 through R with $a<b$, and all three axial indices from $-R$ through R. Ordering the initial pair removes duplicate permutations while allowing each input to serve as the third. An internal label may be shared between the intermediate and an input. There are $\binom R2(R-2)(2R+1)^3$ possibilities. These are nested domains. The larger rows include the smaller ones.

|R|Chains covered|Exact|$s\le1/1280$|$s\le1/640$|$s\le1/320$|Smallest nonzero s|
|---:|---:|---:|---:|---:|---:|---:|
|6|131,820|4|4|4|4|0.00882779|
|12|10,312,500|4|8|10|22|0.00064504|
|18|123,998,544|4|18|42|134|0.00033102|

The four exact settings are $(1,\pm1),(3,\mp1),(2,\pm3)$. The sign on the third input is free because the first two produce zero axial momentum. The two mirror choices for the initial pair are indistinguishable from the output index alone. These are degeneracies of one internal sum. The fixed assignment $(i,j,k)=(1,-1,3)$ gives just one exact choice. Across all three domains its closest other internal triple is $(1,4,2)$ with score 0.07081952. The conclusion concerns the stated positive distinct labels, lower branch and ordered two-stage channel.

The one-radian cutoffs are diagnostics for phase slip at each stage. They are neither necessary nor sufficient for an efficient response. At time 1280 the enlarged R = 18 search admits final internal labels 6, 15, 26, 27, 28, 31 and 35 within the cutoff. The closest nonexact chain uses $(1,-2),(16,-2),(9,-9)$ and ends at $(26,-13)$, with stage detunings 0.000331016 and 0.000302961. More possible launches also mean more external tuning of the momenta.

## How the exclusions are certified

The code brackets the exact round 27 simultaneous root with
$$
0.6295882304218\le h\le0.6295882304221,\qquad
0.86515341448\le q\le0.86515341451 .
$$
The first equation for the original triple is strictly increasing in q. It has opposite endpoint signs uniformly over this h range. At its unique q root, interval bounds for the second equation give negative sign at the left h endpoint and positive at the right. Hence an exact root lies inside. The script uses integer square roots with frequency scale $10^{20}$ and conservative rounding at both nested radicals.

Monotonicity of ν for $D>0.2$ encloses every frequency by evaluating the low and high corners of the rectangle. Interval subtraction then bounds both detunings. A first mismatch certainly above 0.02 discards all its continuations for the main search. The fixed assignment is evaluated separately without pruning. The minimum upper bound and the next lower bounds establish the nearest cases up to tied sign symmetries. No interval straddles a reported finite-time cutoff. Only the four chains above have both intervals containing zero, and their exactness follows from the original resonance and sign symmetries. This proves uniqueness within the finite search without deciding any infinite-domain claim.

## A new output at fixed geometry

Take the nearest other path in the R = 12 search, specifically $(1,1),(3,-1),(11,11)$. The first stage remains exact and the second misses by 0.00064503844. This choice was made after the frequency search. The numerical field test assesses whether the small mismatch permits actual transfer. It does not estimate a success rate for arbitrary inputs.

Evolve $u_{tt}=\Delta u-(1.2-0.1\log|u|^2)u$ on the same torus. With $\Omega=\sqrt{1.2}$ initialize both field and velocity by evaluating and differentiating
$$
e^{i\Omega t}\left[1+0.005\sum_X
\left(e^{i(rhz+jqx+\nu_X t)}+v_X e^{-i(rhz+jqx+\nu_X t)}\right)\right],\qquad
v_X=\frac{0.1}{D_X-\nu_X^2+2\Omega\nu_X-0.1}
$$
at zero, summing over the three chosen inputs. Use a Fourier collocation solver with exact free oscillations at $\sqrt{D+1.2}$ and logarithmic kicks in a fourth-order symmetric composition. Exact free motion avoids large high-frequency phase errors from discretizing the linear acceleration by ordinary finite time differences. In the intervention, project both signs of (4,0) out of every nonlinear kick. They start absent and remain absent to rounding error. The intervention changes the field law.

|Grid|Step|Intermediate blocked|Output at 640|Output at 1280|
|---|---:|---|---:|---:|
|64 by 64|1/16|No|0.00000187023|0.00000728013|
|64 by 64|1/32|No|0.00000187018|0.00000727992|
|128 by 128|1/16|No|0.00000187023|0.00000728013|
|64 by 64|1/16|Yes|0.00000029579|0.00000057870|

The intermediate amplitude is 0.00061742 at 1280 in the first run. The new output is about 0.146% of the input amplitude. A measurable alternative sum is possible under a sufficiently sensitive readout. The blocked control leaves other routes and direct contributions, so the data do not establish exclusive mediation.

Doubling spatial resolution changes the final output by less than $10^{-16}$ at fixed time step. The maximum sampled displacement intensity in the outer two Fourier bands was below $7.5\times10^{-19}$ on the 64 grid and below $2\times10^{-34}$ on the 128 grid. These are aliasing checks for the selected launch. The unfiltered logarithm can generate arbitrarily high harmonics. Halving the time step changes the final amplitude by about 0.00285%. Across all runs the sampled relative energy and phase charge drifts are below $9\times10^{-12}$, using the same normalizations as round 27.

Run python3 run.py with a C++17 compiler. In results.json a candidate contains the lower and upper score bounds in scaled integers, internal inputs, axial inputs, midpoint detunings in ordinary units and final indices. The field traces give time, intermediate amplitude, output amplitude, energy, charge and outer-band intensity.
