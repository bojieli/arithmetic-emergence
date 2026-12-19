# R1101 follow-up | Two rotations on the full commuting cell

**All four words survive under a joint readout.** Reading each initial Fourier sign separately fails on counterrotation. The joint rule was introduced after two coarse cases, then held fixed on the remaining signs and all half-step cases.

## Why a further test

The ideal one-bit launch in the [primary study](../memory/report.md) sees only five classes of internal labels. Adding a fifth x harmonic to that preparation still leaves a period-five x direction. We instead use the actual commuting group G=Z₂₅ × Z₅ with the same four positive neighbor couplings, and two complex characters

    Y₀(x,y) = exp(2πiy/5),
    Y₁(x,y) = exp(2πi(x/25+y/5)).

The order of Y₁ is 25. Equality of both characters forces equal y and then equal x, so the pair is faithful as a representation of G. Their squared masses at unit vacuum are m²=(2−2cos(2π/5))/8 and m₁²=m²+(2−2cos(2π/25))/8. These are eigenvalues of K=(Δₓ+Δᵧ)/8. At vacuum B they scale by B².

[Protocol](protocol.md) and hashes (`freeze.sha256`) were fixed before observing the faithful runs. The setup uses the same 125-field radial equation as the primary test, width 70 in speed-one coordinates, speed .712768189823743, h=1, dt=.1 and outer radius 1600. The two ideal signs are independently selected. For a pair (i,j) the initial deviations are

    u = A exp(−r²/(2W²)) [Re(Y₀+Y₁)/√2 + n₁],
    v = A exp(−r²/(2W²)) [Im(i m Y₀ + j m₁ Y₁)/√2 + m n₂].

Here i,j are real signs ±1, A=.009208151015845567, and n₁,n₂ are the original seed-1101 Gaussian perturbations of standard deviation .001 over all 125 labels. All four writes start at B=1 with exactly identical displacements and differ only by their prescribed velocity components. The order-25-only test sets B=m/m₁=.9780135261 for a matched physical mass, using displacement amplitude BA and velocity amplitude BAm.

## Individual decoders

At r=10 form each character's mean complex displacement and velocity coefficients qₖ,pₖ by multiplying by its conjugate and averaging over G. Let m₀=m. The signed response is Jₖ=−4 Im(conjugate(qₖ)pₖ)/(B mₖ). Our reference current is (BA)² exp(−1/49). Each pair signal starts at one half of reference. At each of 101 scheduled times from 30,000 to 40,000 a read requires magnitude above .1 of reference. Sustained recovery requires at least 96 joint correct reads, no above-threshold wrong signs and median energy fraction in radius 100 greater than .5. A single spatial station accesses all internal channels. The signs are known only for scoring.

Single order-25 results (`scores.log`) give 101/101 for both signs with late median margins of 14.106 and 14.308 reference units and .819 and .818 energy retention. The four two-carrier writes differ.

| Write | Correct J₀ | Wrong J₀ | Correct J₁ | Joint correct | E100 fraction |
|---|---:|---:|---:|---:|---:|
| ++ | 101 | 0 | 101 | 101 | .8004 |
| +− | 49 | 52 | 101 | 49 | .7910 |
| −+ | 51 | 47 | 101 | 51 | .7892 |
| −− | 101 | 0 | 101 | 101 | .8005 |

Equal rotations preserve both signs in this test. With counterrotation the order-five sign sometimes reverses while substantial energy remains nearby. Independent reading by the two initial Fourier signs therefore fails. These are temporal samples of four deterministic launches, with one perturbation held fixed. They do not estimate probabilities over perturbations or configurations.

The linear controls ++ and +− gave 101 erasures of both signals each, with .00184 of initial energy in radius 100. Independent infinite-domain Fourier quadrature (`theory.log`) gives a maximum absolute late current below .00017 of reference for either channel. The finite box inflates the residual by comparison, with maximum normalized discrepancy about .0031 over the full window. That error does not account for the recovered nonlinear margins. It does not by itself bound nonlinear reflection errors.

## A secondary joint decoder

After inspecting the coarse ++ and +− cases, we [fixed a secondary decoder](joint.md) before examining the other two words or the refined results. At every x retain the y first-harmonic coefficients q(x),p(x). Form

    J = −4 meanₓ Im(conjugate(q)p)/m,
    Q = 2 meanₓ (|q|²+|p|²/m²).

The ratio |J|/Q lies in [0,1]. It measures total rotation imbalance. A circular wave gives a ratio close to one at either sign, while two equal counterrotating components give a small ratio. The receiver reads j from J₁. It predicts i=j when |J|/Q exceeds .5 and i=−j below .5. It erases a tie, |J₁| below the floor, or Q below the floor. These rules use one instantaneous measurement and do not fit a time origin.

All four words decoded correctly on all 101 coarse sample times. The two negative-first words supplied 202 held-out decisions. The smallest distance of |J|/Q from .5 was .197 and the smallest excess of |J₁| above its floor was .681 reference units. Both free controls erased every time. This joint test uses a different decision rule than the original independent signs, which remain a negative result.

## Conditional deterministic read margin

Let u denote the pair (q,p/m) over 25 x labels, with squared norm Q=2 meanₓ(|q|²+|p/m|²). The total current is a Hermitian quadratic form with operator norm one in this norm. Indeed, 2|ab|≤|a|²+|b|². J₁ is the same form after projecting onto one x momentum and multiplying by m/m₁≤1. If the detector perturbation has norm ≤ε, then the change in each of Q,J,J₁ is bounded by D=2√Q ε+ε² by expanding its quadratic form. The triangle inequality bounds the change in |J|−Q/2 by 1.5D.

Use coordinates divided by √Jref so all three observables are in reference units. For correct positive margins define

    H = min(Q−.1, j J₁−.1, ij (|J|−Q/2)/1.5).

Then any perturbation smaller than H/(√(Q+H)+√Q) in normalized norm leaves that decision unchanged. Errors in the raw real fields have norm bounded above by the square root of the label mean of squared displacement error plus squared velocity error divided by m². This follows from Parseval, including the conjugate y frequency. The bound is conditional on the computed trajectories and concerns measurement at the sampling times. It does not address changes at launch, between-sample behavior or discretization error. [Margin script](margins.py).

## Where the single-channel interpretation fails

Parseval resolves J into signed currents over x momenta at y frequency one. In the pair runs the residual J−J₀−(m₁/m)J₁ must come from the other 23 x channels, because the decoder for the second written channel uses a different frequency normalization. Each channel has |J|≤Q using the common m. Thus the absolute residual divided by total Q gives a lower bound on the fraction of detector intensity outside the two nominal writes. This bound uses only the saved detector observables. It does not measure energy integrated over space.

In the coarse late window the median lower bounds for ++ and −− are .014 each. For +− and −+ the medians are .250 and .219 and the maxima .512 and .497. Substantial detector intensity has therefore left the original two channels in the counterrotating cases. This explains why a readout confined to those two channels can miss information. It does not establish a unique causal pathway for the sign changes. [Check](cross.py).

## Half-step and intervention checks

The [time refinement](refine.md) kept h=1, R=1600 and all inputs fixed. At dt=.05 the direct signs again fail for opposite rotations. Correct word counts ++,+−,−+,−− are 101,49,50,101. The four words are all correct simultaneously at only 49 of 101 late times, versus 48 at the original step. Inner fractions are .80035, .79179, .79000 and .80050.

A one-sign intervention changes just the selected velocity component while holding the other sign fixed. With each possible fixed partner and each late time there are 202 comparisons per component per grid. Flipping the first sign gave both required direct J₀ outputs in 100 coarse comparisons and 99 refined comparisons. Flipping the second sign gave both required J₁ outputs in all 202 comparisons at each grid. The other decoded sign was preserved correctly for both states in 202 and 202 comparisons when flipping the first, but 100 and 99 when flipping the second. Thus the signs are independently settable while the direct outputs are coupled. Intervention results (`independent.log`).

By contrast, the secondary joint decoder recovered every word at all 101 refined late times. Every single-sign intervention flips exactly the requested decoded bit and leaves the partner unchanged. The smallest refined parity distance is .207, the smallest J₁ margin .659 reference units above its floor. Across both grids the computed margin (`margins.log`) tolerates raw detector RMS error below .00082 in the stated displacement and velocity/m norm for all late reads. This concerns perturbations around the saved responses only. An exploratory history check (`history.log`) found all four joint outputs correct at every saved t=0,100,…,40000 on both grids, while direct counterrotation failures appeared after t=10000.

A single seeded background and two time steps do not establish statistical independence, storage capacity, continuum convergence, noise stability during evolution, or readout by an observer inside the model. The two bits are recoverable using a combined rule on these trajectories. They are not established as dynamically independent degrees of freedom.

## Reproduction

Run `sh summary.sh` to rescore or `sh summary.sh full` to rebuild and simulate on CPU. See [provenance](provenance.md) for an initial checksum invocation error that caused duplicate identical CPU jobs and the independent bytewise replay check. Checksums and reruns (`verify.log`). Saved secondary scores (`joint.log`). No remote computing or GPU jobs were used.
