# An externally controlled reset lets a replacement answer dominate

Before delivering the second pair of inputs we replaced the field near the moving packet with an independently simulated, undisturbed version of that packet. A radius-ten intervention restored all 32 sampled replacement answers across two target families. The same intervention translated 25 length units behind the packet gave 12 correct, exactly the score without intervention. **When we withheld the replacement inputs, the old answer was still readable on all 16 observations after the radius-ten reset.** This operation changes which answer can dominate a later measurement. It leaves recoverable information about the original input.

## Protocol

We used the W trials from R61/twopass. A first cosine pattern carrying b=1 and another carrying a=1,2,3,4 produce the original answer a modulo five. The additions are two simulation steps apart. At +42 after the second addition we measured the old answer and intervened on the two stored field slices. We then wrote b′=−1 or b′=2 followed by the same a two ticks later. The second operation aims to replace the answer by −a or 2a modulo five. Measurements at +36, +42, +48 and +60 follow the second a input. Each of four paired transitions per target uses five separate histories with synchronized phase settings j. We reuse these histories across measurement times.

The reference is a moving wave evolved separately with no inputs. The reset mixes the observed state with this reference at each field site using a smooth weight equal to one through R−1, zero from R+1 and a half cosine between. Each time slice receives the corresponding reference values. The translated control uses an identical taper shifted by 125 lattice steps behind the centroid. The blank has identical source patterns on a zero initial field and a zero reference. Interventions happen even when the preceding reading already indicates the desired result.

At each time the receiver extracts each pixel's first phase-scan coefficient of the cosine counter harmonic on the central disk of radius five. It sums the squares of those complex estimates and rounds to the nearest doubled product phase. It uses no earlier observation or subtraction of the first answer. The trajectory, trigger, phase scans and replacement field are external resources.

## Decoding and spatial distribution

At the primary +42 time and b′=−1, both centered radii gave four of four correct. No intervention and both translated interventions gave zero. The isolated new answer and old-only controls were each correct in all four. At b′=2 the respective scores were four of four with either centered reset and two with either translated reset or none. Across both targets and all times radius five recovered 30 of 32. Its two misses occurred at +36 for the primary target. The radius-ten blank had eight correct in 32.

The radius-ten reset passed the spatial and phase tests together on just 16 of the 32 observations. The original test asks whether the moving ball contains over half the whole projected intensity, beats the matched blank locally and exceeds fixed and reflected controls by more than a factor of two. This projected intensity can contain both answers. The solitary second write gave 20 of 32 joint passes. See [all counts](counts.md).

With no new input at +42, the radius-ten reset left 3.18–4.71% of whole projected intensity inside the detector. Its absolute local intensity was about 0.54–1.88% of that in the corresponding untreated old-only case. All four old answers remained readable. A later appearance of the replacement therefore demonstrates neither deletion of all old information nor erasure of a stored microscopic state.

## Energy and intervention size

We used the predeclared site energy with centered velocity, the onsite potential, and half of each bond's energy at either endpoint. Means below cover four old inputs and five phase histories equally. These are dimensionless energy diagnostics of the intervention, with no multiplication by cell volume. They leave the physical cost of implementing a controller unknown.

The old packet averaged 82,363.87 energy units. Radius five removed a net 51.77 and changed individual site energies by 3,559.98 in summed absolute value, 4.32% of pre-intervention energy. Radius ten removed 142.68 and changed site energies by 4,304.18 in summed absolute value, 5.23%. The sum of squared changes across both field slices rose from 106.20 to 147.24. The corresponding translated absolute local energy changes were only 0.28 and 0.77. Thus the controls match geometry but have very different work and field adjustment magnitudes. This comparison cannot isolate position at fixed work.

## Checks

The 64 overlapping control records reproduced R61 within 2.67 × 10⁻¹⁵. A CPU lattice sum verified the effective mask weights, 66,937.70 and 526,574.47 spatial cells. The code checks both translated counterparts, identical costs before the two possible new targets and the consistency of local and global energy accounting. Run python3 run.py and python3 summary.py using the R61/twopass raw data. Each binary block has 48 ASCII fields followed by a 51 × 51 complex disk in little-endian doubles. The extra 30 values beyond R61 give before and after energies, signed change, absolute local changes, mask weight and squared field adjustment for each of five phase histories. For a fresh authorized run use python3 generate.py followed by sh launch.sh 1 and sh launch.sh 0 on cloudml GPU 0.
