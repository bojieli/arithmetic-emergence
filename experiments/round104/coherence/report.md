# Spatial coherence controls two different observables

**A phase error of 0.01 radians on the A plate preserved all 200 product decisions but spoiled all 200 local gradient readings in the first experiment.** The same scale of error on B preserved every gradient at the corresponding clean decision time, while only 41 of 200 product decisions passed and 36 missing-input records triggered. At equal amplitude, changing the spatial symmetries of the error could restore both observables.

The field, source shell, tuned force, separated finite plates, observed comb, 34-frame stream, unknown start and decision times are as in [R102](../../round102/trigger/report.md). The new [primary protocol](protocol.md) and [follow-up](followup.md) vary launch coherence. The [CUDA solver](test.cu) retains only the causal predecessor of the observation region at each update, using at most five steps of Manhattan displacement per tick. Every clean reading at side lengths 400, 500 and 600 agreed bit for bit with R102. Every retained update passed the force-window check. The guard does not inspect the discarded exterior.

## Decisions

The 200 active records are five labels per operand and eight checker delays. A further 88 records have one or both plates missing, including 40 with B present alone. For a fixed delay, a deterministic mask is shared across label pairs. This is a controlled comparison, with eight masks per setting and no interpretation of the 200 as independent noise realizations.

Each detector site rounds to the nearest multiple of $2^{-24}$. At $w=0$ use $x,j=-5,…,4$, $y=5j$ relative to the center at radius 20. Average 500 samples weighted by $\cos(2πz/5)e^{-2πij/5}$. After rotating by each candidate fifth root, require absolute real part above $10^{-8}$ and absolute imaginary part below $\tan(π/20)$ times absolute real part. Announce after two consecutive qualifying ticks of the same class. A passing product must be $ab$ modulo five and arrive at least one tick after the nominal A write. Some spurious announcements pass the numerical label by coincidence.

At that time the eight-frame mean of the filtered left-minus-right difference G must agree with $0.4/(4π×1.01×20^2)$ to 2%. The filter uses tensor weights [1,2,1]/4 in each dimension, and the two centers differ by two sites. This is one gradient sample at a known radius. To separate gradient distortion from changes of announcement time, we also evaluate at the time of the corresponding clean launch. This matched-time comparison uses an extra run and is excluded from the ordinary receiver.

## Primary results

N=400. Joint counts require correct arithmetic and gradient at the actual announcement. Matched counts use the clean announcement times. Random phase signs are independent between plates and sites, with the same sign for all five counters at one site. The odd period-five mask is $(0,+,+,-,-)$ along y. The pinned random mask has exactly the same zeros and magnitudes.

Disturbance | Arithmetic /200 | False /88 | Joint /200 | Matched gradient /200
---|---:|---:|---:|---:
None | 200 | 0 | 200 | 200
A only ±.01 rad | 200 | 0 | 0 | 0
B only ±.01 rad | 41 | 36 | 41 | 200
Both ±.00001 rad | 200 | 2 | 200 | 200
Both ±.0001 rad | 112 | 33 | 56 | 60
Both ±.001 rad | 50 | 37 | 9 | 28
Both ±.01 rad | 41 | 36 | 7 | 0
Both period five .01 or .1 rad | 200 | 0 | 200 | 200
Both pinned random .01 rad | 41 | 36 | 4 | 10
Both spatially constant +.1 rad | 200 | 0 | 40 | 40
B delayed one tick everywhere | 200 | 0 | 200 | 200
B delayed independently with probability .01 | 3 | 39 | 3 | 200
B delayed independently with probability .4 | 22 | 37 | 22 | 200
B delayed on y residues 1 and 4 | 200 | 0 | 200 | 200
B delayed randomly off the comb, mean .4 | 46 | 39 | 46 | 200
A delayed independently with probability .01 | 192 | 0 | 34 | 35
A delayed on y residues 1 and 4 | 200 | 0 | 200 | 200

N=500 with gain 1.001 and a different mask seed confirmed the separation. Both period-five .01 and periodic B delay passed all 200 joint decisions with no false alarms. Pinned .01 passed seven joint decisions with 38 false alarms. B-only random .01 still gave 41 arithmetic successes and all 200 matched gradients. The mean-absolute-deviation detector, which discards counter labels, had similar failures. Neither detector ever triggered on records without B. All primary scores (`results.json`) include continuous uniform errors and phase slopes.

A diagnostic subtracting the B-only complex sequence from the active sequence before classification recovered all 200 products under both-plate random .01 errors at both sizes. This requires a separate trajectory at the same B and disturbance. The result shows that an additive B-only contribution can hide the product. At N=400 the raw detector copied the exact announcement time and label of the B-only run in 157 of 200 records under these simultaneous errors. In 75 cases it announced by the first A arrival, before a mixed signal could arrive.

## Two independent first-arrival tests

Let $h=.19671567867310397$. The first sample after B receives just one fifth-step contribution. On the comb the B label drops out. With a delay indicator $l_{x,j}$ and phase disturbance $β_{x,j}$, the projection before quantization is

$$P=\frac{.05h^2}{200}\sum_{x,j}(1-l_{x,j})\cos β_{x,j}\,e^{-2πij/5}.$$

For the tested phases the signs of the five cosine values stay fixed. Mean absolute deviation multiplies the formula by $2\operatorname{mean}_z|\cos(2πz/5)|$. The largest measured deviations were below $1.35×10^{-9}$ and $1.58×10^{-9}$, inside the quantization bounds $2^{-25}$ and $2^{-24}$. Equal-magnitude phase errors cancel initially, but later paths mix neighboring phase signs. A single delayed visible site can instead contribute $.05h^2/200≈9.67×10^{-6}$ immediately.

Let F be the A write at $w=5$, excluding delayed sites, and $c=(1,2,1)$ indexed by −1,0,1. On the first A arrival, the gradient difference from the matching B-only record is exactly

$$\frac{h^2}{32}\sum_{i,j} c_i c_j [F(-1+i,j)-F(1+i,j)].$$

Only the central W slice receives A by then. The largest absolute discrepancy across all trials was $2.24×10^{-8}$ or less versus a rounding bound of $4×2^{-25}$. A spatial phase perturbation odd under $(x,y)↦(-x,-y)$ makes F even because the undisturbed phase is odd and the checker is even. An even timing mask likewise preserves parity. The antisymmetric measurement annihilates this direct contribution. Later protection is numerical in the presence of the displaced source.

## Separate symmetry and linear-response checks

Follow-up data (`follow.json`) compare new paired random masks. Odd and even A phase errors agree in absolute magnitude at every point. Both are zero at the center. Periodic B is a randomly chosen function only of y modulo five and vanishes at residue zero. It need not be odd. N=600 uses gain .999. Counts below show N=400 and N=600 respectively.

Disturbance .01 rad | Correct /200 | False /88 | Matched gradient /200 | Joint /200
---|---:|---:|---:|---:
Odd random A | 200, 200 | 0, 0 | 200, 200 | 200, 200
Even random A | 200, 200 | 0, 0 | 5, 0 | 5, 0
Odd random B | 31, 36 | 37, 39 | 200, 200 | 31, 36
Periodic B | 200, 200 | 0, 0 | 200, 200 | 200, 200
Odd A and periodic B | 200, 200 | 0, 0 | 200, 200 | 200, 200

An ideal homogeneous checker and B-only plate with period-five phase retain translation by ten in y. Consequently five comb residues repeat and their weighted sum vanishes. With both plates the label translation of [R81](../../round81/twist/report.md) preserves phases depending only on y modulo five. The actual source breaks these translations and arbitrary odd A errors can also break them. At .1 rad the combined mask lost 24 and 12 arithmetic successes. The symmetry tests support two different mechanisms and do not give a universal guarantee.

For a quantitative check, [adjoint.cpp](adjoint.cpp) propagates the gradient filter backward through the homogeneous linearized checker. With G the filtered difference, $K_{-1}=0,K_0=G$, and local checker magnitude U,

$$K_{j+1}=(2+h^2[L+0.1\log U_j^2-0.8])K_j-K_{j-1}.$$

The quadratic force correction has zero derivative at its center. The linear spatial operator is neutral and symmetric. Its time-dependent shifts by scalars commute, so the response at lag j is the inner product of $K_j$ with the actual difference between the perturbed and clean A writes. [tangent.py](tangent.py) averages these predictions over the eight clean announcement samples. This diagnostic knows the write and its perturbation. It receives no gain adjustment or fitted parameters.

At N=400 under random A-only ±.01 errors the measured RMS change was $5.34760×10^{-4}$ versus a predicted $5.34764×10^{-4}$. The relative RMS discrepancy was $1.95×10^{-5}$, well within the prospective 5% criterion. The result identifies ordinary linear contamination of the gradient at this amplitude.

## Replay

Run `python3 run.py`, `python3 follow.py`, `python3 tangent.py` and `shasum -a 256 -c checksums.txt`. The tangent check requires C++17. Clean archives are in ../../round102/trigger. Perturbed files store 288 records of 34 frames each with 25 counter and comb sums, five integer-scaled absolute deviation sums and two gradient channels. All are little-endian doubles.

To replay GPU3 on cloudml, use `python3 gpu.py 400`, `python3 gpu.py 500`, `python3 symgpu.py 400` and `python3 symgpu.py 600`. Each compares clean samples with the corresponding raw R102 file. The original primary N=400 launch was split into three jobs, modes 0, 1–10 and 11–21. The simulations share no mutable wave state between launches. Hashes refer to the archived runs.
