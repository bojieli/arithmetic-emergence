# Can the same two clock readings move along X and W?

**Yes for the prepared slabs at sufficiently fine spacing, over the intervals tested.** At nominal speed 0.4 and coarse spacing H=1 the revised rule missed the transport target in both directions. At H=1/4 and 1/8 both clock rates agreed with measured-motion predictions and one another within 0.1% through time 1200. The initial data already use boosted coordinates. This experiment tests propagation and survival of a prepared clock.

## What changed

The real field has five internal residues r and ordinary X, Y and W links. A step in Y adds x to r. Set h=H/5 and tick $0.2H$. The centered second time difference equals the sum of symmetric ordinary differences with weight 0.25, symmetric five-step differences with weight $1/H^2$, and $-u+0.1u\log u^2$ with a $10^{-100}$ squared-amplitude floor. Five Y moves return r to itself. Five X moves preserve x modulo five. Slow envelopes in any of the three directions therefore share a leading spatial operator from these long steps. This common leading term is built into the new rule.

For X motion the field depends on x and r. For W it depends on w, x modulo five and r. These are exact invariant subspaces with periodic boundaries. We evolve all residues with the nonlinear force. The baseline has unit spacing, tick 0.2, ordinary weight one and no long links. A [direct full graph check](validate.py) on a small grid agreed with the reduced GPU evolution to $1.3\times10^{-15}$ absolute after checks every two ticks through ten. It used the same initial two frames.

Let $c^2=1+0.01H^2$ be the neutral long-wave squared speed, or one for the baseline. Use $B=2\pi/5$ and the positive lowest eigenvector q of
$$
(4-2\cos Bj)q_j-q_{j+1}-q_{j-1}=\lambda q_j,\quad j=x\bmod 5,\quad q_0=1.
$$
With longitudinal coordinate z, prepare frames at zero and minus one tick with $U=\gamma(z-vt)/c$, $J=\gamma(t-vz/c^2)$, $\gamma=(1-v^2/c^2)^{-1/2}$ and
$$
u=e^{-0.05U^2}\left[f(J)+\epsilon q_j\cos(Br+\sqrt{1.1+\kappa\lambda}J)\right].
$$
Here $f''=(-1.1+0.1\log f^2)f$ starts at one with zero velocity and $\kappa$ is the ordinary weight. This sinusoidal tag is an approximate initial preparation.

The primary runs use circumference 120 and $\epsilon=.01$. A circular energy-weighted centroid X tracks the packet. We average squared field and centered temporal velocity deviations from residue means to measure tag weight. Both densities use positive local diagnostics, without any assumption of separate conservation. Read the carrier phase from the residue average of $u-i\partial_t u/\sqrt{1.1}$ at the centroid and the tag from the first Fourier component of u in r. The transverse sample is the peak branch j=0, with cubic interpolation along the motion. At baseline this leaves X samples five units apart, a limitation for phase comparison. Core and centroid diagnostics use every site.

We compare unwrapped phase slopes sampled every 0.4 to the matched rest slopes and to the mean $P$ of $\sqrt{1-(\Delta X/0.4c)^2}$. The [plan](plan.md) specifies transport, localization and rate criteria. Implementation rejects increments above $0.9\pi$ and carrier core below half. All fractions use a longitudinal radius of five. They do not measure three-dimensional localization.

## Resolution and survival

Through time 240 at nominal 0.4 the baseline X tag lost localization, reaching a minimum fraction below $10^{-7}$. The W minimum stayed above 93%. At H=1 both fractions stayed above 96.6%, yet speed was only 0.37595, outside the 0.02 tolerance. By time 1048.4 the X pair had a centroid separation above two, and at 1116.4 a W tag fell below half in the core.

At H=1/2, W passed and X failed the rate test. At H=1/4 the carrier and tag errors relative to P were −0.0205% and −0.0485% for X, and −0.0202% and −0.0324% for W. At H=1/16 the measured speed was 0.39991, carrier errors about −0.0015% and tag errors about −0.012% in both directions. Both tag cores stayed above 97.4%. Halving the tick at fixed H or reducing the seed to 0.00003 preserved the successful 1/4 and 1/8 results. Nominal 0.6 required H=1/8 to pass in the tested sweep. At nominal 0.4 through 1200 the minimum tag fractions across rest and moving launches were 96.56% and 96.71% for X and W at H=1/4, and 97.43% and 94.38% at H=1/8. Periodic recirculation is allowed.

## Why the phase readout matters

The [supplementary test](boost.md) treats the limiting internal dynamics explicitly. As H tends to zero, in these reduced fields smooth envelopes keep the same longitudinal second derivative while the internal graph Laplacian remains finite. An ordinary X link on the moving X slab couples neighboring internal samples at displacement h, which vanishes. On the limiting equation the Gaussian times an internal state $Q_{jr}(J)$ is an exact continuum launch on the infinite line when
$$
Q''=0.25\Delta_{jr}Q+(-1.1+0.1\log Q^2)Q .
$$
Here the X links change j and the Y links shift r by j. This follows by differentiating the Gaussian and adding its logarithm in the onsite term. We initialize Q and its derivative from the sinusoidal preparation at J=0. Two internal RK4 stepsizes, 1/4096 and 1/8192, changed the observed phase-slope differential by less than $4\times10^{-10}$.

Slopes over equal coordinate windows compare different sections of a nonuniform oscillator cycle. We therefore also interpolate dense rest histories at the accumulated kinematic time of the packet. The dense rest runs use length 40, sampling every 0.05. Their maximum unwrapped phase difference from the length 120 rest runs at common samples was below $2.6\times10^{-5}$ radians. For the internal-oscillator launch the X tag phase RMS errors through 240 fall from 0.0552 to 0.0128 to 0.00307 radians at H=1/4, 1/8 and 1/16. W errors fall from 0.0399 to 0.0107 to 0.00262. At H=1/16 the relative errors in tag slope against this replay are −0.00111% and −0.00134%. The original sinusoidal launch still has about 0.020 radians RMS error.

The fixed-site temporal derivative at the exact moving envelope peak carries a factor $\gamma$ relative to the rest derivative. Uncorrected carrier phase thus retains about 0.031 radians RMS discrepancy at H=1/16. Scaling its velocity component by the measured inverse gamma lowers the discrepancy to about 0.0018 radians in each direction. This correction uses the kinematic hypothesis. The primary rate comparison uses the uncorrected derivative.

The evidence covers a narrow family of extended slabs. It does not establish that arbitrary clocks survive, that physical motion is Lorentz invariant on the lattice, or that a clock can form spontaneously.

## Reproduction

Run `python3 run.py`, `python3 replay.py` and `python3 validate.py` offline. In results.json configuration fields are multiplicity (5 for X, 25 for W), inverse H (zero for old rule), inverse tick, length, duration, nominal velocity and tag amplitude. In replay.json j=4, 5, 6 refer to carrier, tag and corrected carrier phase. Internal plans have local hashes only. Regenerate in a scratch copy with the configured GPU SSH environment.

```sh
python3 cases.py > cases.txt
python3 follow.py > follow.in
bash launch.sh slab.cu cases.txt > standard.txt
bash launch.sh slab.cu follow.in > follow.txt
python3 modify.py
bash launch.sh validate.cu validate.in > validate.txt
for i in 4096 8192; do bash launch.sh boost$i.cu boost.in > boost$i.txt; done
python3 dense.py
for v in slab boost8192; do bash launch.sh ${v}_dense.cu dense.in > ${v}_dense.txt; done
python3 run.py
python3 replay.py
python3 validate.py
```
