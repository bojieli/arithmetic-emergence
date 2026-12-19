# The four-cycle schedule transfers to two unequal compositions

**Ten forward readings and all 45 direct pairs pass the 500 ppm and .05 age gates on both meshes and both signs.** The largest rate difference involving either new preparation was 409.56 ppm. The original six readings still contain the most discrepant pair, at 477.61 ppm. These are separate simulations of five preparations exposed to identical incident fields.

## Frozen transfer

The [protocol](protocol.md) and hashes (`freeze.sha256`) freeze the [R1260 schedule](../../round1260/shared/protocol.md) for [R1256](../../round1256/composition/report.md)'s two unequal compositions. The original six-reading result was known. The two new profiles were withheld from the waveform design. No adjustment was made here. For quintic rise 112–208 and fall 368–464 define F equal to one on the plateau and zero outside the cycle. The empty central vacuum is

    1 ± .005 [F(t) + F(t−266) + F(t−510) + F(t−776)].

The last return occurs at 1240, with asymptotic offset ±5.12. The same initial incoming spherical wave prescription, force and solver as R1260 are used without subsequent external intervention. The profiles are computed from a reduced stationary problem. The full original 25-label equations determine their evolution. Both grids h=1 and .5 use dt=h/4.

Use archived independent undriven references for every profile at the same grid through 3104. The two modes are ordinary (a) and central (b). For projection q use the unwrapped negative phase of (q+i q̇/m)/2 at the first radial site, applying the same fixed vacuum mass and inverse rest phase calibration as R1260. This result requires the field velocity. No raw-phase claim follows. The six archived readings have both squared radial mode integrals scaled by .8, 1 or 1.2. The four new readings instead have ordinary-to-central ratios 2:1 and 1:2 at the original summed norm, coded 21 and 12.

## Maxima across signs on 0–3072

Each row reports independent maxima of absolute rate and cumulative age errors. Rates use every pair of half-unit samples separated by at least 32 predicted elapsed units. Individual comparisons use prescribed incident scalar time, pair comparisons subtract the two calibrated ages directly.

| Comparisons per sign | Count | h=1 ppm | h=.5 ppm | h=1 age | h=.5 age |
|---|---:|---:|---:|---:|---:|
| New versus prescribed time | 4 | 254.89 | 256.69 | .01762 | .01836 |
| Among new readings | 6 | 307.60 | 310.06 | .02772 | .02757 |
| New versus archived readings | 24 | 409.56 | 403.48 | .03066 | .03225 |
| Archived individual and pair checks | 21 | 477.61 | 474.84 | .03919 | .04077 |

The largest new cross-comparison is the 1.2 ordinary versus 1:2 ordinary reading on the positive cycle near 1136–1172. The worst late rate across the enlarged set in 1300–3072 is 399.93 ppm. All readings satisfy the amplitude and monotonicity requirements. The minimum relative amplitude across both modes and all five preparations was .12015 or higher. At least .54381 of both current and initial nonneutral energy stayed inside radius 24. Among the new driven profiles these fractions exceeded .65008. Sampled total energy drift in the new runs was below 3.23×10⁻⁶ coarse and 1.98×10⁻⁷ fine.

All scores (`scores.csv`) reproduce the original archived subset exactly for peak rate, peak age, RMS and terminal values. The [exhaustive check](check.py) computes the spread between maximum and minimum age increments over all readings plus prescribed time for every eligible interval, confirming the same maxima. There are 18,492,321 positive and 18,490,002 negative overlapping intervals per grid. They are not independent trials.

With the two-cycle delay 360 in R1256 the 1:1 and 1:2 ordinary readings differed by up to 598.46 ppm at h=.5. The four-cycle schedule passes the larger comparison set. The input duration and peak contrast also change, so this comparison alone cannot identify the mechanism. The test covers this specific preparation family, incident signal and radial geometry. It cannot establish arbitrary waveform transfer, indefinite survival or uncalibrated autonomous clocks.

Run sh replay.sh to verify the saved data and sh replay.sh full to repeat the eight added simulations locally. The replay uses existing R1255, R1256, R1259 and R1260 archives. Summary (`summary.txt`) · Enumeration (`check.txt`) · [Simulation](run.py)
