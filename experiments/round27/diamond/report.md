# Can the square give a usable result in one launch?

**Yes for a calibrated choice between two sums.** A single reading identified either 7 or 10 in all 256 clean trials with random input phases and timing errors up to two time units. Blocking the intended intermediate made every one of these readings fall below threshold. Independent edge disorder spoiled this separation. The same threshold also missed one answer on a finer internal lattice.

## One launch and two candidate answers

Use the square from round 26. Call one opposite pair L and the other R. Every L vertex connects to both R vertices, with positive weights $g_{ik}$. Each vertex carries a complex field on a cyclic internal coordinate j of period p. The simulation evolves

$$\ddot u_{ij}=(p/12)^2(u_{i,j+1}+u_{i,j-1}-2u_{ij})+
\sum_{k\sim i}g_{ik}(u_{kj}-u_{ij})-(1.3-0.1\log|u_{ij}|^2)u_{ij}.$$

Start at unity and add opposite displacements on opposite vertices. With $e_r(j)=\exp(2πirj/p)$, the L pair receives $±A(xe_1+ye_b)$ and the R pair $±Aze_4$. Here x, y, z are unit complex phases and b is either 2 or 5. Start every velocity at $i\sqrt{1.3}u$. There is no intermediate relaunch, gain or phase cycling.

At a fixed time measure the complex half-difference on R, Fourier transform with normalization $1/p$, and compare the magnitudes at 7 and 10. Return the larger label if it clears a fixed threshold, otherwise abstain. This assumes simultaneous access to the two R arrays, a known basis and a prepared set of two candidate outputs. No information about which b was used goes to this decision. Deciding between these precomputed answers is easier than recovering an arbitrary sum.

Why these labels? At equal weights the readout is even in the two left inputs together and odd in the right input by the two reflection symmetries. Up to cubic order the possible frequencies are $±4$, $±12$ and $±4$ plus two contributions from $\{±1,±b\}$. For either b, the only way to enter either measured bin at this order is $4+1+b$. The square forces the local response through the intermediate harmonic $1+b$ because the first-order left and right signals have disjoint support. At b of 5 a half-period shift is equivalent to swapping the left vertices, so the R field has no odd harmonics even at large amplitude in the symmetric system. These label choices help the decoder. Higher-order contamination is possible.

## Calibration and interventions

With p of 48, centered time steps of 1/32 and zero launch phases, search A in 0.15, 0.25, 0.35, 0.45, equal edge weights in 0.1, 0.25, 0.5, 1, 2, 4 and times in steps of 0.25 through 32. Choose the largest weaker target where both unwanted bins and both blocked target amplitudes are below a tenth of it. Blocking projects the pair $±(1+b)$ out of each acceleration during a separate diagnostic run. This intervention uses knowledge of the input. Ordinary detection requires no intervention.

The selected A was 0.45, edge weight 0.5 and time 22.25. The two amplitudes were 0.001395 and 0.0004414. Blocking reduced them to 0.0000362 and 0.0000114. Blocking the other case's intermediate instead gave 0.001393 and 0.0004415. Omitting any one input left at most 0.00000235 in the expected bin. These checks support mediation at finite amplitude. They cannot exclude all higher-order pathways.

After a pilot with a lower threshold admitted noisy blocked signals, set the threshold to half the weaker calibration amplitude, 0.0002207. The following trials used fresh random draws. This is a tuned device experiment using the same labels throughout.

## Timing, disorder and noise

Each condition uses 128 launches per b with independent uniform random phases and matched blocked controls. Timing offsets are uniform in the stated interval, rounded to simulation steps. Disorder means multiplying an edge weight by a uniform factor within the stated relative range. It is constant during a launch. A common factor preserves the reflections. Independent factors generally break them.

* In clean geometry even ±2 timing jitter left the correct bin above threshold and the blocked reading below in every trial. The blocked target was under one tenth of the live target in all trials.
* With ±0.5 jitter and independent edge errors up to 1%, all 256 trials still met that tenfold criterion. At 5% the fraction fell to 79.7% and at 20% to 14.8%. Correct detection fell to 91.4% and 62.5%, respectively, counting abstentions as misses. Blocked controls triggered the detector in 11.7% and 69.5%. A correct label alone is weak evidence for the route.
* A common change up to 20% with ±0.5 jitter retained tenfold suppression and correct noiseless detection in all 256 trials. This distinguishes changes in overall coupling from broken symmetry over the sampled conditions.

For measurement noise, assume independent zero-mean Gaussian errors of standard deviation σ per real or imaginary field component per vertex and internal site. The two distinct Fourier bins then have independent component errors $σ/\sqrt{2p}$. Add equivalent errors directly at readout, with 50 draws per simulated launch. These repeats share the underlying dynamics.

In the clean geometry with ±0.5 jitter, σ of 0.0005 gave 99.99% correct and 0.070% triggering after blocking. Doubling σ to 0.001 gave 99.29% correct but 20.34% triggering after blocking. The false-trigger rate matters when interpreting a claimed intermediate. These tests exclude correlated detector drift, errors in initial amplitudes and noise during evolution.

## Where calibration fails

At p of 48 and step 1/128, the weaker nominal amplitude was 0.0004474. At p of 192 and step 1/256 it dropped to 0.0001640, below the original threshold. Both targets still showed more than tenfold suppression when blocked. This detector is tied to its lattice and timing. The tests establish a finite, engineered demonstration with a restricted input alphabet. They do not establish general-purpose arithmetic or continuum robustness.

Run `python3 run.py` with a C++17 compiler to regenerate `results.json`. The script builds its embedded solver in a temporary directory, uses seed 8937, and checks the key suppression and disorder results. Two runs gave identical output.
