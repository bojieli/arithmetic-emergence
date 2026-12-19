# R1161 · The v=.3 wide launch still passes at h=2/3, dt=.025

The k2 W70 cloud retains 60.87% of its launch energy within radius 100, versus 59.98% at rest. Both carriers advance monotonically with minimum relative amplitude above 3.34 throughout 2000…8000, and all 21 late chirality checks pass. The raw-data reconstruction agrees with recorded detector components to 2.7×10⁻¹⁵ and E100 to 2.8×10⁻¹³. Independent factorized launch energies differ by at most 1.1×10⁻¹² relative.

The maximum inverse clock error is +419.143 ppm on 2176–3273. No interval exceeds the 500 ppm limit. Windows ≥3000 reach 145.203 ppm, the whole interval +26.643 ppm, matched-age slope +17.080 ppm and same-lab slope +390.307 ppm. The matched stationary reference also supports the [speed .5 arm](../wide/protocol.md).

A secondary prediction added the time-refinement change at h1 (R1140 minus R1128) to the h=2/3 trajectory at dt=.05 (R1148). Applied separately to rest and moving phases before inversion, this gave a +421.230 ppm maximum on 2175–3273. Forecast versus observation differs by at most 8.80 ppm and 1.11 RMS on all 12,263,628 overlapping intervals. The mixed term in the measured inverse ages has maximum 9.34 ppm and RMS 1.16. For comparison the time-step change at h=2/3 has maximum 33.77 and RMS 5.23 ppm. The spatial change from h1 at dt=.025 reaches 114.78 and RMS 25.98 ppm. The mixed term is smaller in these norms, with no guarantee at other speeds, widths or finer resolution.

Run bash replay.sh. The raw cylinders are archived remotely as rest.bin and axial.bin in /dev/shm/r1161 on cloudml2 at the time of writing. See remote.log for hashes. The two-arm decoder uses the nominal trajectory and stationary phase inverse, with no speed-specific calibration.
