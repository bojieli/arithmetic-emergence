# The same input powers can transfer eleven times as much energy

**Changing only the relative phases of short waves increased the energy gained by an initially empty long wave by a factor of 11.39.** The short waves lost nearly the same amount in aggregate. A calculation from the free motion predicted both effects. The agreement depends strongly on frequency range and on what is counted as interaction energy.

## Controlled experiment

Sixteen pairs of short waves occupy a periodic ring of 61,440 sites. Within every pair the two spatial Fourier indices differ by four. Multiplication of one wave and the conjugate of the other therefore produces the same long spatial period of 15,360 sites. The highest input index is 492. These inputs are short compared with the observed long wave and remain well below the spatial sampling limit.

In each batch we drew sixteen random lower phases. We then chose upper phases equal to their partners, shifted them all by a quarter turn, or chose ten sets of independent random offsets. The initial power in every component is unchanged. Under the driven nonlinear rule, the paired products can add coherently or largely cancel. Their relative phases also change over time because of dispersion.

We tracked the spatially uniform component, both temporal branches at index four, nearby low modes, the two groups of input waves and all remaining short waves. Our energy for each mode is exactly invariant under the free four-tick evolution. Its change is the signed work of nonlinear interactions on that quadratic. The full driven system lacks a general guarantee that these changes sum to zero. [The calculation](methods.md) explains the distinction.

![Measurement of energy transferred into an empty mode](transfer.png)

## What moved

At 32,768 periods the aligned mean gained 54.694 parts per million of initial free energy at the long mode. The randomized mean gained 4.803 ppm. In all eight batches the aligned result exceeded all ten random results. The quarter-turn mean was 54.695 ppm. The independently predicted ratio for the actual phase draws was 11.387. Averaging the leading calculation over an ideal uniform phase distribution instead gives 11.436. The observed contrast is a deterministic test with a finite set of random phases.

The upper input group lost 5,205.56 ppm while the lower group gained 5,103.12 ppm. Other short waves gained 48.07 ppm. The net short-wave loss of 54.37 ppm was within 0.60% of the long-wave gain. The same comparison differed by 2.0% for randomized phases and 0.46% after subtracting their mean from the aligned result. These band changes constrain the source of the long wave. They do not identify a unique current between two specific modes.

The [fourth-order calculation](expansion.md) predicted a net loss of 54.39 ppm. Its separate predictions of 5,188.97 ppm lost by the upper inputs, 5,116.79 ppm gained by the lower inputs and 17.79 ppm gained by other short waves were less accurate. Their errors partly cancel. The accuracy of the net forecast cannot be assigned to its components.

## Accounting for the uniform motion

The uniform kinetic gain was 224.77 ppm, over four times the observed long-wave gain. Including the ordinary interaction potential left a residual of 1.192 ppm, or 2.18% of the transfer. For the randomized ensemble the same residual was 24.8% of the much smaller transfer, outside the 10% criterion. Subtracting the randomized mean from the aligned result reduced this residual to 0.00243% of the difference in transfers.

The free four-tick motion predicts a common coefficient of 1.0053012 multiplying the interaction potential at long wavelengths. This changes the measurement only. The remaining aligned imbalance fell by a factor of 222 to 0.00981% of the long-wave gain. The [derivation](micromotion.md) also explains why the correction need not work at a temporal resonance.

Moving the inputs to indices 1,920–2,284 at equal total initial free energy reduced the aligned transfer to 0.05127 ppm. Both the physical overlap and frequency mismatch change. The observed aligned-to-random ratio was 5.30. Here the common correction left 149% of the gain unaccounted for. A [second prediction](finite.md) using the initial input spectrum reduced that residual by a further factor of 281 to 0.531% of the transfer. The observed improvement exceeded the finite-order forecast of 142, so the very small residual was less predictable than the gross flows. This estimator depends on the preparation. The [independent frequency derivative check](sensitivity.md) verified its stationary coefficient at all 64 input frequencies.

## Limitations and controls

Of 480 trajectories, 96 formed the main ensemble. Its worst two-branch complex error was 0.772% of the predicted aligned endpoint norm, within the [1% target](protocol.md). Halving the amplitude or coupling reduced the normalized transfer to about one quarter. Doubling the amplitude gave a large 12.3% complex error in the original units. The leading approximation has limited range even when the energy magnitude looks accurate.

With coupling zero the largest normalized q energy was $3.39\times10^{-30}$. Deleting the upper waves while retaining coupling gave $1.55\times10^{-27}$ at the aligned endpoint, above the formal twentyfold floor but immaterial to the main result. Exact enumeration in support.py shows the first possible signed spatial combination at q requires ten remaining factors. The tiny measured value could include numerical contamination. We cannot establish a tenth-order physical transfer from it.

An independent CPU calculation used an edge-by-edge force and integrated the projected work at q over the first 32 periods of three launches. Its direct energy changes and accumulated work agreed within $3.44\times10^{-9}$ relative. GPU q energies agreed with the CPU reference within $7.98\times10^{-9}$ relative in those samples. This is a short-time numerical cross-check only.

The claims apply to the specified neutral diagonal reduction and phase settings. They establish neither an exact conserved energy nor a universal coarse-grained one.

[Replay, raw data and output definitions](replay.md)
