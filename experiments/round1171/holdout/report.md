# R1171 · The held-out v=.4 clock stays localized and fails nominal timing

Both k2 W70 axial launches at the new speed retain over 61% of their energy inside radius 100. The carriers pass all 21 late current checks and advance monotonically with minimum amplitude above 2.31 times launch during 2000…8000. As predicted, the nominal detector fails the stationary inverse test at both spacings.

| h | Late E100 fraction | Same-lab slope ppm | Matched slope ppm | Full inverse ppm | Largest signed ppm | Endpoints | Count above 500 |
|---|---:|---:|---:|---:|---:|---|---:|
| 2/3 | .61048 | +781.17 | +39.12 | +51.63 | +835.10 | 2262–3401 | 9,760 |
| .5 | .61033 | +790.96 | +48.37 | +69.03 | +863.18 | 2262–3402 | 11,502 |

There are 12,051,595 overlapping windows with at least 1000 nominal proper units. The longest-cut test (≥3000) passes in both cases, with maxima +289.19 and +304.27 ppm on 2262–5823. Over matched intervals the h change gives a maximum difference of 62.70 ppm and RMS of 11.50 ppm. The spatial sensitivity is smaller than the excess above the 500 ppm threshold. Only two grids and one time step were tested here.

The stationary and moving trajectories are sampled separately. The h=2/3 stationary reference is R1148 with ±6000 axial walls, while the h=.5 reference is R1147 with ±7000. Both moving runs use ±7000. At h=.5 the R1138 and R1147 stationary sensors agree exactly in all ten channels. Raw files are preserved on cloudml2 in /dev/shm/r1171 as medium.bin and half.bin. Independent reductions agree to 1.2×10⁻¹⁶ on the ten sensor coordinates and 3.4×10⁻¹³ on E100. These observations bear on the fixed nominal receiver. A joint delayed controller is a distinct test.

Run bash replay.sh for measurements. See plan.audit for raw hashes.
