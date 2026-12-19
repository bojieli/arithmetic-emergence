# Prime factors from a single return detector

**Result.** On an unknown finite cyclic orbit driven by one repeatable step Z, the first stride that shortens the return period is the smallest prime factor of the orbit length. Replacing the step by that stride and repeating recovers multiplicities. A source and a one-bit return sensor suffice in the ideal model. No numerical divisibility test or prime list is supplied to the detector or search. The price is an external pulse sequencer, a marked state, and potentially very long experiments.

## Physical protocol and arithmetic

Start each probe at one marked state. A pulse moves the state by the same permutation Z. After each block of k pulses the sensor reports only whether the mark is occupied. The generator links randomly named sites into a cycle. It uses the chosen size N to construct that cycle and has no prime-specific wiring. The decoder gets neither site identifiers nor N. It controls reset, block length and the number of observations, with a timeout of 128 for the first unit-stride probe. It measures the unit period first, so the ordinary integer N is already known to the controller before the later probes. A classical computer could factor that integer directly. The point here is to locate the factor signature in the dynamics.

Let B be the current block, initially Z, and n its measured period. Concatenation gives $B^a B^b=B^{a+b}$. Feeding an entire block of k copies into a b-fold repetition gives $(B^k)^b=B^{kb}$. If Z is the central commutator of the earlier shear graph, the latter product can alternatively be realized by a rectangle with sides k and b when B=Z. The script verifies the endpoint equality in 1,239 cases using direct X and Y moves and their inverses for moduli 2 through 15. The comparisons include the additive law. In the main experiment the controller performs block repetition. This is a physical interpretation of the algorithm, not spontaneous arithmetic in a vacuum.

**Return law.** For an orbit of size n the first positive return of stride k occurs at

$$
L(k)=\min\{b\ge1:n\mid kb\}=n/\gcd(n,k).
$$

Indeed, removing the common divisor makes the two remaining factors coprime. The same relation can be read spectrally. The unit shift on the orbit has eigenvalues $\exp(2\pi i j/n)$, each with squared overlap $1/n$ at the marked site. Raising the shift to its kth power leaves exactly $\gcd(n,k)$ eigenmodes at eigenvalue one. Thus the zero-frequency weight of the **sampled return amplitude** is $1/L(k)$. Equivalently this is the average of the deterministic return bits over a full stride period. The simulation measures first returns, not a separate spectral instrument.

**Factor extraction.** For each n greater than one try k=2,3,… until $L(k)<n$. Any such k has a common prime divisor with n, and that prime would itself shorten the period. So the first k must be the least such prime. Replace B by k copies of B and measure its new period. This divides n by exactly k. Continue until period one. For N=36 the observed sequence is 36,18,9,3,1, with factors 2,2,3,3. For N=1 the factor list is empty. The program checks the measured drop by repeated addition and rejects inconsistent observations. Trial division is used only as a separate scorekeeper.

## Resources and what cannot be resolved

The initial probe consumes N elementary steps. At a stage of period n, B spans $N/n$ elementary steps. Before the first successful stride p, each failed k costs $kN$ steps and the successful stride costs N. Hence the exact noiseless pulse count is

$$
N\left[1+\sum_{p\text{ in the factor list}} p(p-1)/2\right],
$$

with multiplicities retained. The number of observations at that stage is $(p-2)n+n/p$. A prime input costs order $N^3$ steps. This is not a speedup over standard factorization. A pulse representing a commutator itself costs four primitive moves if those are the hardware operations. The stated costs exclude resets and readout time.

|Period|Factors|Unit pulses|Return observations|
|---:|---|---:|---:|
|36|2,2,3,3|324|79|
|37|37|24,679|1,333|
|72|2,2,2,3,3|720|151|
|127|127|1,016,254|16,003|
|128|2 seven times|1,024|255|

The clean simulation recovered all 128 tested periods from 1 to 128 inclusive. This finite sweep checks implementation. The return law supplies the general proof with an adequate timeout.

**Exact ambiguities.** If each query is limited to stride at most six and at most six observations after reset, periods 35 and 37 both yield only zeros. No product of integers from one to six is divisible by 35 or 37. Even an adaptive policy restricted to those queries cannot distinguish these two periods. Stride five with seven observations separates them. A faulty actuator that silently advances twice on a 36-cycle produces the same return stream as a working device on an 18-cycle. A working detector on the identity returns period one, whereas a detector stuck off triggers a timeout. The inference concerns only the accessible orbit of the actual actuator, not the total system size.

## Noise and calibration

Each binary observation has false-negative probability 0.10 and false-positive probability 0.02. At each observation the system is held fixed while r independent nondestructive readings are majority voted. Pulse delivery and resets are exact. Each row uses 200 independent simulated attempts, seed stream 40217. Failures include both incorrect lists and rejections. Results below use correct / wrong / rejected.

|Reads r|N=36|N=37|
|---:|---:|---:|
|1|25 / 11 / 164|0 / 5 / 195|
|3|148 / 11 / 41|18 / 1 / 181|
|5|184 / 3 / 13|127 / 2 / 71|
|9|199 / 0 / 1|193 / 0 / 7|
|15|200 / 0 / 0|200 / 0 / 0|

For odd r write $e_r(u)=\Pr[\mathrm{Bin}(r,u)>r/2]$. If the clean trace contains A positive and D negative observations, the probability of failure is at most $A e_r(0.10)+D e_r(0.02)$, capped at one. Any deviation must first err along the clean execution, so no assumptions about the subsequent adaptive trajectory are needed. At 15 reads this is at most 0.02354% for 36 and 0.12444% for 37. These guarantees use the calibrated independent-error model. The 200 perfect trials alone permit an error rate up to about 1.49% by a one-sided exact 95% binomial limit. Correlated detector drift, failed pulses, and hidden changes in the unit are outside the noise model.

To replicate, run python3 run.py in this directory with standard Python 3.10 or later and assertions enabled. It writes results.json with individual clean traces, noisy counts, costs and control results. A physical test would blind the orbit size and actuator step, calibrate independent sensor errors first, and include the doubled-actuator control. No laboratory observations were made.
