# An internal phase reference removes two unknown spatial origins

A weak counter-neutral wave at twice the axial frequency let a receiver recover every tested product modulo five under arbitrary cyclic changes of the x and W origins. The preparation still requires relative phase control. Shifting only the reference phase by one fifth of a turn changed every decoded result by one.

## Preparation and readout

Use the exact periodic subspace of the 25-counter affine rule established in [R121/lift](../../round121/lift/report.md). On five residues of x,y,W,z, write δ=2π/5. The previous and current normalized deviations both contain

    A = .1 1{x=a,y=0,z=0},
    B = .1 1{y=2} cos[δ(bz+W)],
    pilot = p cos(2δW),    p=.001.

The physical deviation is ε times their sum. The uniform reference carries neither operand. It evolves with both writes in the same trajectory with γ=.001. The complete set of 704 primary runs had a maximum physical deviation .101, inside the affine neighborhoods.

At reduced time T=.8, let F(k,l) be the mean of the normalized deviation times exp[−iδ(kx+lW)] over all four coordinates. Set

    X=F(1,0),    Y=F(1,1),    R=F(0,2),
    D=Y conjugate(X),    J=D² conjugate(R).
    answer = 8⁻¹ round[2 arg J / δ] modulo five.

All three magnitudes must exceed the prescribed threshold. A translation by s,t in x,W changes F(k,l) by exp[−iδ(ks+lt)]. Thus D gains exp(−iδt), which cancels in J exactly. The previous [disjoint detector](../../round121/lift/report.md) used D alone and required a known W phase.

In the absence of a pilot, the shear and reflection argument gives D a phase 2qabδ up to a real sign for twist q. If the added reference remains real and perturbs D little, doubling the angle of J gives approximately 8qabδ modulo 2π. Translation invariance is exact. The product forecast requires a small dynamical error. The pilot breaks the shear symmetry used for the original product proof.

## Primary results

The [protocol](protocol.md) fixed the readout time and thresholds. With the 10⁻¹² threshold on normalized coefficients the results were as follows.

* At q=1, all 100 pairs across ε=1,1/8,1/32,1/128 decoded correctly, including the 20 zero-second-operand cases. The smallest mixed magnitude |Y| was 9.51 × 10⁻¹¹ and the largest doubled-angle error was below .000290 radians. The 44 omissions and 100 zero-interaction controls remained silent.
* For q=−1 and q=0 at ε=1/8 and 1/64, all 100 additional active cases gave the expected negative products or zeros. All 44 additional omissions were silent.
* All 25 x,W origin choices gave identical decisions on each record, at both 10⁻¹² and 10⁻¹⁰. On the 100 active q=1 records the old receiver returned 500 correct out of 2,500 translated views. The new receiver returned 2,500. The views are correlated copies. In a separate test we translated both initial fields by two x and three W positions and applied the connection-preserving shear to z. At ε=1/8 the evolved neutral profiles agreed with the translated originals within 3.47 × 10⁻¹⁸ in absolute units.
* At threshold 10⁻¹⁰ the main q=1 grid yielded 60/100 correct, with 40 blanks at T=.8. All 100 passed at the separately scheduled T=1.6. At T=.2 only five main cases passed even at 10⁻¹². No time search enters the primary score.

## Where the reference fails

When we independently added δ to the pilot phase, the doubled invariant should acquire approximately −2δ. Since −2·8⁻¹ equals one modulo five, this predicts a one-unit error. Every one of 25 cases at ε=1/8 had that error. A common translation of the prepared field and a relative phase error have distinct consequences.

Without a pilot, 80 of the 100 active cases failed the three-channel threshold. The remaining 20 all had b=0, where a strong neutral W input can itself excite the second harmonic. Thus removal of the reference did not always silence the detector.

At ε=1/8, pilot amplitudes .00001, .0001, .001 and .01 each gave 25/25 and all 11 omissions silent at 10⁻¹². The mixed magnitude without the second write reached 8.36 × 10⁻¹³ for the .01 pilot. At .1 it reached 1.62 × 10⁻¹⁰, giving five false activations and only nine correct products out of 25. Frequency doubling of the index-two wave can populate index four, equivalent to minus one on five residues. A large reference can therefore compromise the very channel used to establish contact.

## A precision bound on new records

The first threshold admits tiny false activations when profile errors reach 10⁻¹¹. For the [follow-up](noise.md) we chose a threshold of 2 × 10⁻¹¹ and held out ε=1/16 and 1/64 at q=1. Assume every entry in the measured normalized x,W profile is perturbed by at most η=10⁻¹¹. By the triangle inequality each Fourier coefficient changes by at most η. The doubled invariant then has angular uncertainty bounded by

    4 asin(η/|X|) + 4 asin(η/|Y|) + 2 asin(η/|R|)

provided all three magnitudes exceed η. The smallest active coefficient was 9.55 × 10⁻¹¹ to three significant figures. Adding the measured phase residual to the bound gave at most .42006 radians, below the half-spacing π/5. All 50 active cases remained above the threshold even at the worst allowed perturbation. Every one of 72 controls had at least one coefficient at or below 7.47 × 10⁻¹⁵, guaranteeing continued rejection. Deterministic signed noise on all 3,050 translated views gave the expected decisions.

This bound concerns perturbations **after** the recorded profile was formed. It does not cover noise in the initial state, the dynamics, numerical integration or the timing. At ε=1/64 it corresponds to an absolute physical profile error of 1.56 × 10⁻¹³. The receiver still requires a known orientation, mode assignments and reduced sampling time.

## Replay

Run `sh replay.sh` on the archived profiles or `sh replay.sh --fresh` to rebuild all records. C++17 and Python 3 suffice. The two binary archives follow the case order of acquire.py and noise.py. Each record stores five successive samples, each consisting of the running maximum physical deviation and 25 normalized x,W entries in little-endian binary64 format. The fields x,y,r in results.json are X,Y,R above. In run.log, counts keyed by zero indicate correct outputs, other integers give signed offsets modulo five, and None indicates a blank.
