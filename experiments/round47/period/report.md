# Changing the hidden period in a three-dimensional localized packet

A period-five pattern can be embedded exactly in a period-160 graph. That embedding still has only five distinct phase samples. Holding the input harmonic at one instead weakens the magnetic twisting and changes the observed motion by several sites. Increasing the phase sampling while preserving the plaquette phase has a much smaller effect in this test, with an important change of graph connectivity.

## Three physically different operations

Use x and y modulo m, w modulo n, and residue z modulo p, where p divides m. Each X and W hop advances one coordinate. A Y hop also adds cx to z. All hops include inverses. On this four-index graph use the real field
$$
u_{tt}=\Delta_{\mathrm{graph}}u-u+0.1u\log\max(u^2,10^{-100}),
$$
with six nearest neighbors and unit base spacing. The two initial frames at zero and one time step earlier sample
$$
u(x,y,w,z,t)=e^{-0.06(x^2+y^2+w^2)}
[\cos(1.1t)+\epsilon\cos(2\pi r z/p+1.3t-0.55a)] .
$$
The coordinates use their centered representatives, and a is x or w according to the launch axis. All three visible coordinates are active, and every residue evolves. This is a prepared phase ramp, without a claim of a moving eigenstate. The primary comparison uses $\epsilon=0.08$ and centered time stepping of size 0.2.

A rectangle of area A in the XY plane acts on harmonic r by $\exp(2\pi i crA/p)$. The sampled profile has $P=p/\gcd(p,r)$ different input phases, while the first positive area that restores its phase is $p/\gcd(p,cr)$. For $p=5k$ compare the following.

* **Fixed harmonic.** At $r=c=1$ the unit-square phase drops from $2\pi/5$ to $2\pi/p$. The preparation resolves p phases and the graph remains connected.
* **Scaled harmonic.** At $r=k,c=1$ the initial data repeat every five residues. Both frames factor through reduction modulo five. Neighbor shifts and the pointwise nonlinear force preserve this identity by induction, including any generated harmonics. All normalized observables in this test must repeat at fixed box dimensions. For the same reason adding five to c is invisible in this preparation.
* **More phase samples at the original flux.** At $r=1,c=k$ there are p initial phases but the original unit-square phase. The graph splits into k copies labeled by z modulo k. Each copy is a five-site residue problem at a different initial angular offset. The projected signal combines those preparations. This isolates phase sampling at fixed nominal flux by changing connectivity.

A second connected comparison uses the neighboring harmonics $k\pm1$, keeping c at one. Their unit phases differ from $2\pi/5$ by $\pm2\pi/p$. When p and r are coprime all p samples occur.

## Measured propagation

For every visible site project u and its backward time difference onto the launched character, using the normalized complex Fourier sum over z. Let the tag weight be twice the sum of the squared magnitudes of these two projections. Report its centroid in the centered box. This is a moment of the selected harmonic. It is neither the motion of the full energy nor an unwrapped trajectory. The centroid can change when the packet disperses, and its weight can change by mode conversion.

For the $80\times80\times81$ base, the following displacements are at time 32. All rows use $r=c=1$. The two launch directions are independent runs.

|Period|X launch, X coordinate|X launch, Y coordinate|W launch, W coordinate|
|---:|---:|---:|---:|
|5|−0.03710|−0.18885|4.85299|
|10|−0.05560|0.02631|4.44248|
|20|0.97433|−0.78165|1.82917|
|40|0.08288|−1.27441|2.03774|
|80|1.40313|−1.82356|2.21248|

The corresponding flat graph with $p=80,c=0$ gives 2.24634 along either launch direction with negligible sideways motion. The variation of the twisted runs with period is nonmonotonic. At p = 80 reversing r preserves X and reverses Y. A single endpoint cannot determine a long-time speed or an orbit radius.

On the $160\times160\times161$ base with 160 residues, there are **659,456,000 field sites**. At time 32 the fixed-harmonic X launch gives (2.05282, −1.01128). The repeated five-site pattern gives (−0.03710, −0.18885), while adding phase samples at fixed flux gives (−0.03735, −0.18765). The latter pair differ by about 0.00122 sites. With amplitude 0.01 at time 40, step 0.1 and the smaller base, the matched-flux centroid difference between p of 5 and 80 is 0.000049. At amplitude 0.25 it reaches 0.00619. This is a finite-time comparison with specific phase preparation.

## Time-step sensitivity

At p = 5, the transverse endpoint at time 32 goes from (−0.03710, −0.18885) to (0.02391, −0.27978) and (0.03742, −0.29649) as the step decreases from 0.2 through 0.1 to 0.05. Even the sign of the small longitudinal component changes. At p = 80 the same sequence is (1.40313, −1.82356), (1.39677, −1.82567), (1.38608, −1.82008). The initial previous frame and the backward velocity used by the detector both vary with step size. Numerical changes can exceed the small matched-flux differences. The repeated-profile result, in contrast, holds independently of the step.

## Connected neighboring harmonics

At p = 160, r = 31 and 33 each sample all 160 residue phases on a connected graph with c = 1. Their unit fluxes differ from the five-point value by only 0.03927 radians. With step 0.2 at time 32 the X launches give (0.05753, −0.21073) and (−0.12688, −0.08305), compared to (−0.03710, −0.18885) for r = 32. The W advances are 4.85246, 4.83726 and 4.85299, respectively. For the same box with step 0.1 at time 48 the r = 33 and 32 W advances are 3.26245 and 3.32164. These tags do not maintain steady transport over the observed interval. The tests separate changes of winding and phase resolution, without proving convergence in the infinite-time limit.

## Verification and raw data

The 150 double-precision CUDA executions include 141 distinct configurations. Nine repeated cases agree within the replay tolerance. They comprise 5,205,909,760,000 site updates excluding measurements. Across the checked five-period embeddings at fixed box size, the largest discrepancy over the stored moments is below 1.21 times ten to the minus 13. At p = 20 and 80 the scaled-harmonic traces with c = 1 and 6 agree exactly in the recorded data. The sign-reflected Y centroid test differs by less than 1.05 times ten to the minus 14.

The CPU replay uses four smaller configurations on the 20 by 20 by 21 base at p = 20. It compiles the same local launch, update and observation functions for scalar execution with a different summation order. The largest absolute discrepancy across all stored moments is below 1.03 times ten to the minus 12. This tests the device computation and reductions. It is not an independent derivation of the model.

Run python3 run.py to analyze the three saved histories and rerun the CPU comparison with a C++17 compiler. Regenerating the raw CUDA histories separately requires the configured SSH host cloudml with GPU index 3 available and the CUDA compiler at /usr/local/cuda/bin/nvcc. Run python3 gpu.py, python3 extra.py and python3 neighbors.py in sequence, then python3 run.py. The launchers use a temporary remote directory, restrict visibility to index 3 and retrieve data on standard output. The device inventory reported NVIDIA M403 and CUDA runtime reported NVIDIA H200. The numerical work used double precision with a fixed block reduction on the device followed by ordered host summation. The largest run used two field frames of 659,456,000 doubles each.

Each row in samples.txt, extra.txt or neighbors.txt begins with m, n, p, r, c, axis (0 for X or 2 for W), steps per time unit, final time, amplitude and measurement time. It then gives total tag weight, the three tag first moments, radial second moment, neutral weight, residual harmonic weight and three neutral first moments. All are recorded every two time units. The analysis saves SHA-256 hashes and derived values in results.json.
