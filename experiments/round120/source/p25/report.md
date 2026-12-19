# Two finite-frequency counter harmonics at modulus 25

Changing the counter modulus changes which charged modes can remain slow. With p = 25, the two fifth strides commute because their commutator shifts z by 25. The actual fifth y stride still shifts z by 5x. Keeping that shift yields a slow finite-frequency mode even for the faithful harmonic r = 1. Both that mode and harmonic 5 produce a finite normalized neutral source and a finite reciprocal phase change in this unforced test.

## Spatial projection

Use the [same affine rule](../report.md) and exact force with the tuned eight-tick carrier. Retain x and z modulo 25, with no visible y or W variation in the deviation. Parity drops out of the affine update. The phase exp(2πirz/25) sees an x matrix comprising two terms, one for each stride s = 1, 5. The corresponding weight is K or H.

    (L_s x)_i = weight_s [(4−2 cos(2πrsi/25)) x_i − x_(i+s) − x_(i−s)].

Zero difference energy for stride five requires the profile to repeat every five sites and to vanish unless ri is divisible by five. For r = 5 both requirements allow all five residues. The short operator on them gives the familiar lowest five-state profile (1,.483224,.134810,.134810,.483224) and λ/ε² = .215918257. For r = 1 only residue zero is allowed. The x neighbors contribute two units and the short y phase averages to zero over the five representatives, giving two more units. The limiting λ/ε² is 4K₀ = .835635768. The exact finite-ε calculation uses the actual lowest eigenvector. Its eigenvalue ratio is .833999 at ε = 1/8 and .83563537 at 1/512. This conclusion is for the specified y and W momenta.

## Neutral profile and returning signal

Let m index the retained five x residues, x the limiting unit-peak mode and M its complex-mode difference energy per residue for the short operator. Each x link contributes half its weighted squared difference at each endpoint. The y term adds 2K₀[1−cos(2πm/5)]x_m² for r = 5 or 2K₀x_m² for the projected r = 1. In either case Σ M / Σ x² equals the limiting eigenvalue ratio. The real rotating wave has half this density after counter averaging.

At launch use amplitude h ε with h = 1, the eigenvector above at the actual ε, and the previous-slice phase of the positive-frequency rotating solution. Write e for the temporal ground vector of unit mean, E_j = mean(e^j), Z = 1/mean[1/(e_n e_(n+1))] and D for the positive nearest-neighbor ring Laplacian on the five x residues. At leading order in γ the predicted mean profile Φ obeys

    Z Φ″ + E₂ K₀ D Φ = γ E₃ (h/e₀)² M/2,       Φ(0) = Φ′(0) = 0.

The script solves this by a five-mode Fourier sum. The uniform part grows quadratically. The other four modes remain relevant at fixed macroscopic time. For ω² = E₂ ΣM/(Z Σx²) the predicted phase lag at t is

    2γ E₃/(Z ω Σx²) ∫₀ᵗ sin²[ω(t−s)] Σ_m M_m Φ_m(s) ds.

This follows by projecting the first variation of the edge stiffness onto the rotating wave and using the zero-initial-data oscillator Green function. It includes the finite-time endpoint contribution. Averaging the field over x before evaluating the weighted response would discard the dependence on the occupied residues.

## Measurements

At macroscopic time 6.4 and ε = 1/512, harmonic 5 gives a normalized mean .00066713953 and phase lag 6.27606 × 10⁻⁷ radians, versus .00066713950 and 6.27544 × 10⁻⁷ predicted. Harmonic 1 gives .00171743644 and 6.16350 × 10⁻⁶ radians, versus .00171744090 and 6.16306 × 10⁻⁶. The observed frequencies converge toward .4646722 and .9141354. The charge sectors need not have the same source at matched peak amplitude.

Harmonic 1's five normalized neutral readings at the finest resolution are approximately .002688, .001984, .000966, .000966, .001984. Their standard deviation is .000665. The response is therefore aperture dependent. At ε = 1/8 this mode produces mean .00170074 and phase lag 6.12256 × 10⁻⁶. At that same scale reversing the harmonic-5 launch preserves both observables, while halving its amplitude reduces each by a factor of four within numerical accuracy. All runs at zero and opposite coupling signs remain in the unit affine tube. The largest peak was .12577. This is feedback within a periodic cell, without a separated probe or infinite-volume limit. Arithmetic decoding at modulus 25 is a separate experiment.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` here, and `python3 verify.py` in the parent directory. The raw columns match the parent experiment, with unused W bins and five additional normalized residue means at the end. The charge profile is calculated by power iteration, restricting harmonic 5 to its exact period-five subspace. These data include the projection correction described in the parent report.
