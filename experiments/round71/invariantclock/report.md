# A neutral clock that survives spatial routing by construction

**At fixed κ=1/1024, all twelve tested products passed with either integrated clock.** The cubic receiver kept peak phase discrepancy below .0094 radians while limiting the exterior to at most 2.51% of total term magnitude. A separate tag comparison is still required to see the product.

## Why change the readout?

[R70](../../round70/robustrings/report.md) samples neutral phase near the packet's nominal center. Directed powers can move the packet relative to this observer before each rectangle closes. The [new protocol](preregister.md) keeps this original clock as a control and adds two spatially integrated receivers. It was recorded after seeing R70 limiting trials. This is a change to observation, with identical fixed-weight dynamics and gate scoring.

At each visible site x average over the 125 internal states, forming

$$c_x=\operatorname{mean}_z(u_{xz}-i p_{xz}/\sqrt{1.3}).$$

The sign is chosen so a positive-frequency cosine has increasing phase. The constant is the R70 convention for the velocity scale. Each sampled clock is the argument of either $C_1=\sum_x c_x$ or $C_3=\sum_x |c_x|^2 c_x$. Both are computed for the signal and the independent ungated pilot. Neither includes the operand values, controller timing corrections, expected displacement or access to individual internal labels. C1 could also be obtained from the global sum over all states. C3 requires access to visible local neutral means before cubing and summing.

### Exact symmetry and its limit

Every routing layer permutes visible sites with an internal bijection on each fiber. Thus the list of complex means permutes, and $C_1$ and $C_3$ remain unchanged at each intervention. This statement is algebraic. It does not imply that the two arms subsequently evolve identically. In the R70 global κ=0 control, every layer also commutes with the remaining dynamics. Thus both integrated receivers on that pair must agree throughout, even when the nominal-center clock disagrees. The zero weight removes connectivity and cannot establish the positive-weight result on its own.

There is additional cancellation in the force on the global mean. Define $U=\sum_x\operatorname{mean}_z u_{xz}$. At an instant of free evolution,

$$\ddot U=-U+.1\sum_x\operatorname{mean}_z\left[u_{xz}\log\max(u_{xz}^2,10^{-100})\right].$$

Each paired spatial difference contributes zero to this sum, whatever its symmetric coupling. The source is permutation invariant at each instant but depends on the full distribution of field values. It does not close on U alone. Higher moments such as C3 have no comparable linear cancellation of all gradient terms. Concentrating weight on large local amplitudes can reduce exterior contributions at the cost of this extra dependence.

## Checks against cancellation and exterior sensitivity

For the selected clock let $d_x$ be the summand, $C=\sum d_x$, $W=\sum |d_x|$. We report the minimum coherence $|C|/W$ and maximum exterior mass fraction $W_o/W$ over both arms and all 151 times. Here the exterior is farther than six units from the prescribed nominal center. This spatial split is only for auditing the clock. The integrated clock itself does not require a tracking aperture.

The supplementary support criterion requires $|C|/W>.5$ and $W_o/W<.25$ throughout. A small measured exterior phasor alone can be misleading if large terms cancel. The archive also gives the maximum exterior phasor magnitude relative to the total, the angle caused by deleting the exterior and the unwrapped discrepancy between the two interior-only clocks. In general, for $|C_o|<|C|$, removing the exterior changes phase by at most $\arcsin(|C_o|/|C|)$. This follows from the angle of the tangent to the disk centered at C of radius $|C_o|$. The support criterion alone cannot guarantee the .15-radian clock tolerance.

The sampled phase test is identical to R70. Positive increments below π/2 every .4, radius above one quarter of launch and absolute pilot–signal discrepancy below .15 radians are all required. A joint pass also requires temporal product recovery, transport on both arms, relative shifted waveform error below .1 and sampled energy residual below .01, using R70's original tag receiver. Each clock is evaluated separately. Matching phase is a relative frequency and coherence test. It is not a claim that a local observer can instantaneously obtain a spatial integral.

## Representation assumptions

These clocks require coherent **signed** neutral quadratures, shared phase orientation and velocity scaling. A detector of intensity alone cannot distinguish a state from its simultaneous sign reversal. A real one-component field without a conjugate quadrature does not specify the phase sign from a single snapshot. The convention that associates visible sites and hidden fibers matters to C3. A permutation mixing only some members of different fibers can preserve the global linear sum yet change the sum of cubes. Neither receiver can decode the central product on its own because internal permutations leave the neutral means invariant. The relative tag receiver remains distinct.

[The integer representation control](representation.py) explicitly tests 1,375 fiber-preserving permutations and a change of representation. Three 125-member fibers start with constant quadrature pairs $(1,0),(0,1),(0,0)$. Exchanging 62 entries of the first and third fibers changes no individual value and preserves C1. The real numerator of C3 changes from 1,953,125 to 488,375 with its imaginary numerator unchanged, so the phase changes. Reversing both quadratures preserves every intensity and negates both clocks.

## Dynamic tests

The controls repeat 49 R70 trajectories without changing field updates or routing. X and D denote axial and diagonal motion. Global denotes all-site routing in the κ=0 disconnected limit. The first table gives success counts and worst absolute phase discrepancies in radians. Local joint uses R70's original radius-1.2 moving observer. The second table gives extrema across both arms with the exterior beyond six physical units. Outside share uses the sum of individual magnitudes, while outside ratio is the magnitude of the exterior sum relative to the total phasor magnitude. Deletion angle measures the effect on a single arm. Interior lag measures relative pilot–signal phase when using only the inside.

Cases | N | Gate | Local joint | C1 joint | C3 joint | C1 joint + support | C3 joint + support | Peak local | Peak C1 | Peak C3
---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:
X 0 | 7 | 7 | 3 | 7 | 7 | 0 | 7 | 0.2045 | 0.02697 | 0.009399
X 1/4096 | 7 | 7 | 3 | 7 | 7 | 0 | 7 | 0.2044 | 0.02699 | 0.009395
X 1/1024 | 7 | 7 | 3 | 7 | 7 | 0 | 7 | 0.2042 | 0.02705 | 0.009384
X 1/256 | 7 | 5 | 3 | 5 | 5 | 0 | 5 | 0.2032 | 0.02731 | 0.009303
X 1/4 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0.2479 | 0.07079 | 0.07416
D 1/1024 | 5 | 5 | 4 | 5 | 5 | 0 | 5 | 0.1638 | 0.02407 | 0.006009
D 1/256 | 5 | 3 | 3 | 3 | 3 | 0 | 3 | 0.164 | 0.02412 | 0.006099
X global 0 | 4 | 4 | 0 | 4 | 4 | 0 | 4 | 0.2012 | 1.421e-14 | 4.263e-14

### Cancellation and exterior influence

Cases | Moment | Min coherence | Max outside share | Max outside ratio | Deletion angle | Interior lag | Min radius | Min step | Max step
---|---:|---:|---:|---:|---:|---:|---:|---:|---:
X 0 | first | 0.3549 | 0.4077 | 0.2288 | 0.227 | 0.05282 | 0.9313 | 0.4074 | 0.4591
X 0 | third | 0.7208 | 0.02505 | 0.02219 | 0.02184 | 0.008075 | 0.9884 | 0.4002 | 0.4711
X 1/4096 | first | 0.3549 | 0.4077 | 0.2287 | 0.227 | 0.05281 | 0.9312 | 0.4074 | 0.4591
X 1/4096 | third | 0.7208 | 0.02504 | 0.02218 | 0.02183 | 0.008077 | 0.9884 | 0.4002 | 0.4711
X 1/1024 | first | 0.3549 | 0.4077 | 0.2286 | 0.2268 | 0.05277 | 0.9312 | 0.4074 | 0.4591
X 1/1024 | third | 0.7208 | 0.02502 | 0.02215 | 0.0218 | 0.008082 | 0.9884 | 0.4002 | 0.4711
X 1/256 | first | 0.3547 | 0.4077 | 0.2283 | 0.2264 | 0.05263 | 0.9309 | 0.4074 | 0.4591
X 1/256 | third | 0.7208 | 0.02493 | 0.02202 | 0.02168 | 0.008062 | 0.9883 | 0.4002 | 0.4712
X 1/4 | first | 0.2948 | 0.4935 | 0.2144 | 0.2161 | 0.06464 | 0.9094 | 0.4061 | 0.4591
X 1/4 | third | 0.7101 | 0.02737 | 0.02139 | 0.02133 | 0.07149 | 0.9954 | 0.3927 | 0.4855
D 1/1024 | first | 0.3558 | 0.3912 | 0.1479 | 0.1449 | 0.04613 | 0.9415 | 0.4102 | 0.459
D 1/1024 | third | 0.72 | 0.01642 | 0.01082 | 0.01038 | 0.00616 | 0.9939 | 0.4001 | 0.4705
D 1/256 | first | 0.3557 | 0.3913 | 0.1475 | 0.1444 | 0.0462 | 0.9413 | 0.4102 | 0.459
D 1/256 | third | 0.72 | 0.01638 | 0.01075 | 0.01031 | 0.006255 | 0.9938 | 0.4001 | 0.4705
X global 0 | first | 0.4061 | 0.327 | 0.2153 | 0.2111 | 0.05375 | 0.9482 | 0.412 | 0.4591
X global 0 | third | 0.7208 | 0.02303 | 0.02078 | 0.02052 | 0.006246 | 1 | 0.4003 | 0.471

## Findings

At κ=1/1024 all seven X and five diagonal cases pass the strong gate test and both integrated phase criteria. The nominal local clock supplies only three and four joint passes respectively. Across these two directions the peak C3 discrepancy is below .0094 radians. C3 has coherence above .719 and at most 2.51% exterior mass. The C1 observer also tracks phase, but its coherence reaches about .355 and its exterior share exceeds 40% in some X samples. C1 does not pass the supplementary support criterion.

The same joint result holds for the seven X cases at κ=1/4096. The next weight, 1/256, preserves the integrated clock but leaves two gate waveform failures in each direction. At κ=.25 all seven X temporal products remain wrong despite an integrated phase discrepancy below .075 rad. The clock readings do not supply a substitute product channel.

These results identify a control-dependent finite-horizon regime with a fixed connected microscopic graph, preprogrammed layer timing and a nonlocal phase measurement. They do not predict a continuous interval of working weights or establish an autonomous clock-and-gate system.


## Supplementary bound on arbitrary exterior readings

After seeing low exterior mass in the first integrated trials I added [a deterministic robustness calculation](robust.py). It concerns the observation only. It grants no robustness to changes of the field dynamics, unknown interior phase, temporal aliasing or disruption of the tag receiver.

At each sample denote the measured interior phasor by I and the sum of exterior term magnitudes by B. Suppose an arbitrary replacement exterior phasor E, independently for each sample and each arm, obeys $|E|≤g B$. This permits setting the exterior to zero or arbitrarily rephasing its terms at $g=1$. When $|I|>gB$, the phase of $I+E$ lies within $α=\arcsin(gB/|I|)$ of the interior phase. Its magnitude lies between $|I|-gB$ and $|I|+gB$.

Check the initial principal branch, then widen every adjacent interior phase increment by the sum of both endpoint angles. Require the entire widened interval in $(0,π/2)$. This also fixes the correct phase unwrapping inductively. Widen every absolute interior pilot–signal phase difference by the sum of the two contemporaneous angular bounds and require it below .15. For the minimum radius test divide the smallest lower magnitude bound by the initial upper bound. These checks suffice for every allowed exterior. They are conservative and failing a bound does not establish actual desynchronization. robust.json (`robust.json`) gives the interior-only test, the measured-budget test and a bisection lower estimate for the permitted multiplier. Values use a numerical guard of $10^{-10}$ in the inequalities.

For X motion at κ=1/1024 all seven C3 clocks pass for arbitrary exterior phasors up to **2.15 times** the measured exterior magnitude budget. All seven interior-only C1 clocks pass, though none has the same guarantee even at one times the measured C1 exterior budget. These multipliers refer to sums of clock-term magnitudes, not a scale factor for the physical field.


## Reproduction

With Python 3, its standard library and a C++17 compiler for the controller audit, run from this directory.

```sh
python3 run.py
python3 margins.py
python3 verify_clock.py
python3 audit.py
python3 representation.py
python3 robust.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

The archive (`samples.txt`) appends to R70's final time row a pilot stream and a signal stream. Each has 151 blocks of twelve real numbers. Each block holds the six interior then six exterior sums. The six entries give real part, imaginary part and sum of absolute summands first for C1 then for C3. The common volume factor is omitted because the phase and all ratios are scale invariant. [verify_clock.py](verify_clock.py) compares all common observations to the selected R70 baseline. The controller table audit uses the C++ generator from the current CUDA source and an independent enumeration.

For a new run [gpu.py](gpu.py) sends the standalone [wave.cu](wave.cu) with its local lookup data to authorized cloudml GPU index 3. This requires over 84,000 MiB free and CUDA SM90 support. The aggregate archive is replaced on success. The analysis concerns finite simulated trajectories and assumes an external coherent measurement. No finite-speed collection mechanism for the integrated observations is included.
