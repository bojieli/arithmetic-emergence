# A spatial translation of the generated counter mean gives a modular product

**Scope.** One sender sets a winding b and an observer selects a spatial frequency a. The readout is calibrated at b=0. In the companion two-sender test the receiver has no input-dependent harmonic selector. Both experiments are direct real updates with no tensor field, band projection or external drive after launch.

## Dynamics

Use the original full scalar interaction in R250/projector, with γ=.032, K=.20890894205034952/n², J=1+.20890894205034952−K, and long step L. W is uniform. With period m use m³ real amplitudes u(x,y,z). The four signed short moves are translations in X and shifts (x,y±1,z±qx); long moves are their Lth powers. This is a periodic invariant pattern of the deviation rule. A doubled physical period can support the alternating background. For odd L the long moves also flip the background sign. The program updates the deviation using the two printed force derivatives in a four-tick cycle.

Let P average over z, D be the weighted graph Laplacian, T=I−D/[12(K+J)], S=TPu, c=(I−P)u, and b(S)=S/√(1+S²). In addition to the linear update the gradient comes from the sum over sites of

    S⁶/(6n⁴) − γ b(S) Σⱼ wᵢⱼ [(Sᵢ−Sⱼ)²+(cᵢ−cⱼ)²]/2.

The counter average removes the cross term. The force on the neutral component has a term proportional to the local averaged squared differences of c. A wave winding in the hidden counter therefore generates an observable that is constant across the counter. See real.cpp. The largest observed absolute deviation was .652 or less, within the unit tube.

## Why the prediction is exact

Initialize both slices with .2 cos[2π(z+by)/m]. If q is a unit modulo m, put s=q⁻¹. The relabeling

    (x,y,z) → (x+s b, y, z+b y)

commutes with X and Y because q s b=b modulo m. It preserves every summation, real function and link weight in the update. The initial b-pattern is the pullback of the b=0 pattern. At every time the measured mean over y,z at x is exactly the baseline at x+s b. Its Fourier coefficient with exp(−2πi a x/m) therefore changes by the factor exp(2πi a s b/m). This argument does not require a linear approximation. Whether the coefficient is nonzero or detectable does depend on the interaction.

At the first tick the vertical link contribution contains 1−cos[2π(qx+b)/m] and its long-step counterpart. With L=m and no other initial variation only the ±q nonconstant harmonics can occur then. Additional frequencies can build up over time. For d=gcd(q,m)>1, translation of x by m/d commutes without a counter permutation and fixes the input. Thus only multiples of d can occur. If b is also a multiple of d, use the inverse of q/d mod m/d and read the reduced product (a/d)(b/d)(q/d)⁻¹ modulo m/d. We do not infer b uniquely from a nonunit multiplier.

## Results and limitations

All 11,088 applicable harmonic comparisons across 1,920 trajectories passed, including 9,888 with b≠0. The smallest reference peak exceeded 2.43 × 10⁻⁷, and the largest relative prediction error was below 6.82 × 10⁻¹². The m=7,9,11 panels were run with the code frozen after the m=3,5 checks. With commuting moves or zero interaction every tested nonconstant mean harmonic was below 10⁻¹². Some comparisons reuse the same trajectories. The controls identify a necessary mechanism for this preparation, not a general impossibility of computing in a commuting universe.

Orientation is essential. Reversing the x labels reverses q, conjugating the measured phase under a fixed harmonic sign. If the detector axes are also relabeled the two descriptions are indistinguishable. For q=−1 the b label is read with opposite sign to q=1. The identity at every time proves why no increase in precision can supply an absent orientation choice.

Run sh replay.sh in this folder with C++17 and Python 3. The source and score files were hashed before the larger orders. The stored comparisons are deterministic numerical identities, not independent statistical samples.
