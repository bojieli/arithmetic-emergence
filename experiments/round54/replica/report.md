# Fixed-time product readout from complete wave evolutions

**All 625 cases at period five and all 2,401 at period seven decoded correctly at tick three.** This includes both signs and zero without any change of readout time. One fixed, bounded receiver worked for both periods. The decoder also succeeded with the raw global joint field sums, without subtracting the solo histories. It still required a matched reference and several repeated launches.

## Independent protocol

The earlier period-five construction was known. The local protocol and its digest were recorded before this replication. The numerical decoder receives only two ordered lists of measured numbers. It receives no coordinates, timing, law identifier or operands. The simulator and scorer know those labels. This is blinding of the decoder, with exhaustive deterministic evaluations and no independent human observer.

Use integer x,y,w with hidden residue z modulo p. X and W move along their axes. A directed Y step of length d adds d to y and dx to z. With zero old field the explicit rule is
$$
u_{t+1}=(1.96-6h-6g)u_t-u_{t-1}+h A_1u_t+g A_qu_t+0.004u_t\log u_t^2 .
$$
Each adjacency sums six neighbors, using signed steps of length 1 or q. The logarithmic product vanishes at zero. Original weights are $(h,g)=(0.04,0)$, revised weights $(0.01,0.04)$. Main revised runs use $q=p$.

Set $r=\lfloor p/2\rfloor$. For every $a,b\in[-r,r]$ and $o,s=0,\ldots,p-1$, put a positive unit impulse at $(o+a,0,0,s)$ on tick zero. Advance once before supplying b. At tick one add unit displacements across the line $(x,b,3-|b|,k)$ for $x=o-r,\ldots,o+r$. Repeat for each k. The reference uses $a=0$ with the same o,s,b. At tick three sum the signed joint field over the chosen aperture and subtract the two corresponding solo sums. For each list select the largest entry, abstaining when the top gap is at most $10^{-12}$. Return the difference of the query and reference indices modulo p. The signed operands are used to score after predictions, not to pick the winner.

The C++ simulator evolves the joint state and each solo through the target tick. It stores active indices in a sparse list and accumulates the full signed fields on an address array. The largest possible coordinate is 30 and the smallest is at least −24 in a buffer from −32 to 31. No spatial seam, clipping, support-intersection shortcut or formula for the product enters the time stepping. The previous slice in the joint update remains the actual pre-injection field. Solo histories independent of a row or candidate are reused.

## Why the fixed timing works

For the launch geometry, the displacement in y and w needs three hops. For $q=7$ there are only the ordinary shortest routes. For $q=5$ a displacement 3 also admits $5-1-1$ in the relevant axis, and similarly for −3. Every three-hop route keeps x fixed. Hence the earliest overlap of the evolved inputs occurs at tick two, after two steps from A and one from B. The first nonlinear interaction appears at tick three. Every directed route with the literal Y shift changes z by the same total, so the unique candidate producing overlap is $k=s+(o+a)b\bmod p$. The reference subtracts $s+ob$. The crossing is positive since the nonlinear increment for positive amplitudes u,v is $0.008[u\log(1+v/u)+v\log(1+u/v)]$. Timing is fixed even for $b=0$ because only its W displacement has changed.

The box receiver sums all residues over $-3\le x\le9$ and $|y|,|w|\le2$, a common set of 325 visible sites. This covers a shortest-route interaction for every launch. The smaller aperture replaces the x range by $[-2,2]$. These are finite arrays with external summation, not a demonstrated local collection circuit at one site.

|p|q and rule|Global correct|Box correct|Small correct|Minimum global gap|
|---:|---|---:|---:|---:|---:|
|5|Original|625|625|300|5.42543e−5|
|5|5 revised|625|625|300|1.23633e−5|
|7|Original|2401|2401|686|5.42543e−5|
|7|7 revised|2401|2401|686|4.48812e−6|
|7|5 revised|2401|2401|686|1.23633e−5|

Every missed small-aperture case above abstained. It can miss the query or its reference. Solo A has no k input. Solo B produced no resolvable k contrast in any test. Both solo sums are invariant in k because the detector includes every residue. Consequently removing the baseline subtraction changes the constant component but preserves the ranking, as verified directly for global sums. The p query launches and p matched reference measurements remain external resources. Advancing the reference residue by one made every main prediction wrong.

## Controls and confounds

* Removing the twist left 225/625 and 637/2401 correct, exactly the zero products. Long-only propagation, removal of the nonlinear term, and delaying B to tick two each led to universal abstention. The maximum linear numerical gap was below $2.2\times10^{-14}$.
* Keeping the twist only during the first update gave 225 and 637 correct. Enabling it only after that update gave 425 and 1,225 correct. The first input already propagates in the chosen graph before b is presented. Neither switch reproduced the entire arithmetic table.
* At period seven with stride five, suppressing the hidden shift on long Y steps changed the global score to 1,813/2,401. All 588 errors were at $|b|=3$. A long step and two opposite short steps now give a different hidden shift than three short steps. The bounded box nevertheless decoded all 2,401. It excludes the meeting at $|y|=4$ while retaining $|y|=2$. Thus perfect performance in this aperture does not identify the microscopic long-link law.

Run Python 3 on run.py with a C++17 compiler. The script verifies the protocol hash, compiles wave.cpp in a temporary directory and writes results.json. Score triples are correct, wrong and abstained. Sample vectors are ordered by global, box and small baseline-subtracted sums, raw global joint sum and raw B sum. The timing and placement are externally controlled. This test establishes a conditional modular computation and does not establish autonomous input generation, synchronization or reuse.
