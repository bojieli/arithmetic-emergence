# Which measurements remove the need for a pure launch?

The earlier receiver rejected genuine targets when just 5% of a pulse entered an adjacent label. A different receiver can remove this restriction. It needs at least two distinct nonconjugate Fourier channels, a common spatial preparation, and knowledge of the cyclic structure used to measure those channels. It need not know the amplitudes of the different harmonics.

## Why harmonics work

A step along x preserves the label. A step along y adds f(x mod 5) to it. A constant nonzero change around a unit square means f(x)=ax+b with a nonzero mod 5. There are 20 such functions and 3,105 alternatives. These reduce to one target and 84 alternative representatives for the ideal grating test.

At a single point take the discrete Fourier transform of the five real label readings,

    Qᵣ(t)=Σ_z exp(−2πirz/5) q_z(t),   r=0,1,2.

The other two channels are complex conjugates. For a grating launch with a shared unknown envelope times a fixed five-vector and zero velocity, the normalized histories obey

    Yᵣ(t)=Qᵣ(t)/Qᵣ(0)=T_{f,r} G(t).

Here G is the normalized signal that would travel without the cell mass, common to the excited channels. The operator T_{f,r} is the spectral average of the Klein–Gordon shift operators Tₐ in R318 at harmonic r. On cos(ωt), Tₐ gives cos(√(ω²+a)t). Thus all these operators commute. The time traces are unchanged after normalization by an unknown constant complex gain per measured harmonic. Shifting the common label origin also contributes only a constant phase. If the gain makes a channel too weak to measure, division becomes unreliable.

Given two available channels i and j, try assigning them to target channels k and l. Test

    T_{target,l} Yᵢ − T_{target,k} Yⱼ = 0.

Each summand applies a causal time integral to the observed waveform. For the correct rule and assignment, commutation proves the identity. Turning this necessary condition into identification requires showing that every alternative fails it.

## Exact finite-family check

Let Mᵣ be the spectral measure of the cell Laplacian at harmonic r. If the first unequal moment of Mᶠᵢ * Mᵗᵃʳᵍᵉᵗₗ and Mᶠⱼ * Mᵗᵃʳᵍᵉᵗₖ occurs at order n, their output difference begins with that moment difference times (−αK₀)ⁿG(0)t²ⁿ/(2n)!. The convolution * adds cell eigenvalues. Any common smooth profile with nonzero center value therefore distinguishes the assignments in continuous time. The leading high powers make extremely short observations insensitive.

Calculate moments at the original site on label zero and the two opposite-label pairs as integers a,b,c. In harmonic 1 the moment is (a−c)+(b−c)x with x=2cos(2π/5) and x²=1−x. Harmonic 2 exchanges b,c. These are algebraic conjugates, so agreement of the nonzero harmonic moments for one correctly assigned channel implies agreement of its conjugate as well. The neutral moment a+2b+2c is independent of f. Together the channels recover the label-zero moment. R302 already found that no negative representative shares the target label-zero moments.

Exact integer-pair arithmetic verifies the stronger statement allowing any shared permutation, including the neutral channel. Of 85 representatives times three unordered observed pairs times six ordered distinct target assignments, 1,440 first fail at order four, 79 at order six and eight at order seven. Only three of 1,530 survive, the three correct pairs of the target representative. This extended permutation calculation followed the primary check. Affine relabeling can exchange the two nonzero pairs. The result covers any two observable channels provided they are genuine harmonic channels with a fixed assignment over the entire history. It does not reconstruct an arbitrary mixing matrix.

With a neutral-only preparation the label shifts disappear from the dynamics exactly. No observation of that evolution can distinguish f. A single nonneutral channel also lacks the cross-check above. The theorem assumes continuous observation and the smooth linear equation.

## Transfer to nonlinear dynamics

The primary finite test recognizes the neutral channel and allows the two nonzero pairs to exchange. It uses 257 samples per label, composite Boole integration, output times 4,8,…,32, and modes of amplitude at least 10% of the strongest at launch. We fixed the threshold .00246484 at half the smallest negative residual from the smooth uniform grating for any single nonzero harmonic assignment. We accepted below .9 times this threshold, rejected above 1.1 times it and abstained between. Without the required channels the primary test abstained.

At a new refinement d=40 we used nonlinear amplitudes .02 and −.08. The factorized spread launch and two single-harmonic mixtures gave six target cases. The detector accepted all six and rejected all 504 negative cases. The maximum target residual was .000677. Swapping the two charged pairs with fixed complex gains gave the same decisions. On the earlier 24 target combinations from d=24 and 48, including mixed adjacent occupancy through 50%, the revised detector also passed, with zero negative acceptances. Those previous preparations are retrospective checks.

The held-out neutral-only and zero-mean launches lack the channel combination required for the primary detector. A secondary check comparing the two nonneutral channels accepted the two zero-mean targets and had no false acceptances among the corresponding alternatives. We did not use that secondary check to revise the primary counts.

## What remains assumed

Unknown gains after the Fourier transform and unknown gains before it have different effects. Applying unequal gains to the five individual labels mixes harmonics and rejected every held-out target with the required modes. Swapping only labels 1 and 2 also rejected every such target. A shared permutation of whole harmonic channels preserves the equations. An arbitrary permutation of raw labels can destroy their meaning.

Independent uniform sensor errors at 10⁻⁴ of launch amplitude preserved the six held-out classifications in one seeded run. At 10⁻³ all six targets were rejected. No statistical guarantee follows from these draws. The same unknown spatial history must reach the different harmonics at launch. R328 tests that hidden assumption directly.

Run sh replay.sh to repeat the exact proof checks and summarize the archived measurements. FULL=1 sh replay.sh uses clang++, NumPy and SciPy to regenerate the held-out trials. The legacy input is the archived R324 data.
