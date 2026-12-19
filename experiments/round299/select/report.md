# Which dimensions have a finite response to a short point force?

**Three is the only integer dimension for which this particular displacement response stays finite as the box grows and the mesh is refined.** The result is conditional. It changes if the source is charged, the force is switched more gently, the detector measures gradients, or the uniform drift of a finite torus is included. The argument applies to the weak response of the current scalar model and needs no multiplication law.

Earlier tests asked whether binding [favored three axes](../../round111/dilation/report.md) and whether a point observer could [count them](../../round249/site/report.md). Here a single observable supplies both dimension bounds. The question concerns the total displacement left by a disturbance after its source has stopped.

## Experiment

Start from rest. Apply a point force at the origin equally to all five counter states for .8 units of time, then remove it. Its spatial integral is fixed as the grid changes. Use the [R297](../../round297/smooth/protocol.md) linearization and scale the link weights by 3/D in D dimensions so the total stays fixed. The force is an external probe. We calculate the derivative at zero force before increasing the resolution or observation time.

At the same phase of each four-tick cycle, subtract the instantaneous spatial mean, square the remaining displacement and integrate over the entire box. Average this quantity over the free evolution after release. Denote the resulting squared norm by S. Subtracting the mean only changes what is measured. It has no effect on the equations.

In this definition stability means bounded S in the large-box and fine-grid limit. It does not imply nonlinear stability, confinement, small field gradients or finite injected energy.

## One response, two bounds

For an ordinary low-frequency mode of wave number p, the force leaves a displacement amplitude proportional to 1/p. For a high-frequency mode, the two abrupt changes in force leave an amplitude bounded by a constant times 1/p². The squared response has a nonzero oscillatory average at high frequencies. The number of modes in a shell grows as p^(D−1) dp. The limiting radial integrals are therefore controlled by

    long wavelengths     ∫₀¹ p^(D−3) dp       finite for D > 2
    short wavelengths    ∫₁^∞ p^(D−5) dp      finite for D < 4.

The two inequalities intersect at D=3. The [derivation](methods.md) starts with the exact four-tick update, includes all 5ᴰ branches from the fifth links and gives a bound for joint changes of volume and resolution.

## Numerical comparisons

**Two dimensions.** At refinement n=2, doubling the box side from 128 to 256 added .0203094 to S. The predicted logarithmic increment was .0203100. At n=4 the measured and predicted increments were .0196687 and .0196717. A second calculation used the raw field before any signal could cross the periodic boundary. The last doubling of observation time added .0203053, so this growth also occurs without subtracting a mean.

**Three dimensions.** An independent continuum calculation summed 125 branches and obtained S≈3.77224. Increasing the resolution and the physical box size together gave

| Refinement n | Physical side L | S |
|---:|---:|---:|
| 2 | 4 | 5.20159 |
| 4 | 6 | 4.13502 |
| 8 | 8 | 3.94062 |
| 16 | 12 | 3.85356 |
| 32 | 16 | 3.80956 |

The last value is about 1% above the continuum estimate. The single massless branch contributes only .04790 to the limiting value. The remaining branches matter substantially even though they do not change the dimension bounds.

**Four dimensions.** At fixed L=4, refining from n=8 to 16 to 32 raised S from 41.23 to 48.24 to 54.82. The final increase was 6.574, close to the predicted asymptotic increment of 6.674. Coarser runs were nonmonotonic. The analytic divergence argument does not rely on fitting those three points.

## Why this does not explain three-dimensional space

Several changes to preparation and measurement overturn the selection.

* **Reverse the force halfway.** The total impulse vanishes. At n=2 in two dimensions the last box doubling changed the response by less than .000001. A purely charged source also removes the long-wavelength divergence. Its two-dimensional response settled at .967404.
* **Smooth the pulse.** A triangular temporal envelope of equal integrated impulse suppresses the high-frequency response by another inverse power of p in amplitude. Four dimensions then pass. A fixed physical source width also removes the short-distance obstruction.
* **Change what is measured.** In three dimensions the squared gradient measured by the bare graph Laplacian grows without bound. On the same joint sequence the last three values were 218, 442 and 876. A one-period impulse of equal total strength also fails the displacement test in three dimensions.
* **Include uniform displacement forever.** On a finite torus a net force creates a uniform velocity. The raw infinite-time squared norm then diverges in every dimension. Our separate pre-return calculation avoids this uniform-mode convention by ending before any periodic image can contribute.

Thus the field equation permits a precise dimension-sensitive experiment. To turn it into a physical selection principle one would need an independent reason for the specified forcing spectrum, the displacement norm and the order of limits. The neutral experiment is unchanged if the counter twist is removed. Its result alone cannot explain why arithmetic and spatial dimension would have a common origin.

[Protocol](protocol.md) · [Derivation and checks](methods.md) · Lattice data (`lattice.txt`) · Extended runs (`extra.txt`) · [Replay](replay.sh)
