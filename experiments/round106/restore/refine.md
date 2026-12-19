# Additional frame inversion after the primary failure

N400 first-arrival subtraction under simultaneous random ±.01 phase errors restored 143/200 joint decisions at 32 bits (forecast ≥180), 200/200 at 40 bits. The first design also degraded clean arithmetic and failed partial delays. Freeze a new receiver using the first three charged frames and first two neutral frames without label information. Use exactly the 32-bit channels as before. Classify on or after all required frames are available, still requiring two consecutive samples. Reuse the first detector's unknown-start rules.

On the B arrival plane distinguish charge already present from sites with first harmonic magnitude <.0005, treated as one tick late. With H the normalized transverse hopping matrix and d_j=2+h²(f'_j−7.5), the third charged frame is predicted from full-plane first arrivals X and one-tick-late arrivals Y by
    [d₂d₁+d₂d₀+d₁d₀−2+3.375 h⁴ + 10h²(d₀+d₁+d₂)H + 75h⁴ H²]X
      + [d₂+d₁+10h² H]Y.
The excitation supports are complementary. Solve by 18 fixed Jacobi iterations. This is a linear inverse filter applied to measured data, with no replayed wave trajectory. Denoising comes from using the larger third sample. Use the resulting X and Y as estimates of the nuisance input, propagate each by the same projected polynomial as before.

For A, keep the original first estimate. The second neutral arrival minus its eight-tick history and minus the predicted second A frame is a candidate late impulse. Use its inversion-odd part, retaining only sites where the residual difference with the opposite site exceeds .0005. The gradient projection ignores the even part. Same clock gate as above. Keep all calibration choices frozen.

Repeat baseline, independent and continuous ±.01, .1, single-plate timing controls and new combined problems mixing phase and timing. Use full halfwidths (110,125), moderate (50,70) and small (25,45) in x,y. These are larger than the inherited comb. Include completely new paired noise seeds at N=400 center 110 and N=500 center 90. Forecast ≥90% joint and zero false alarms in the large aperture for simultaneous ±.01 errors at N400 center 100 and the new centers. Require the same for the 1% B timing test. Retain failures in all cases. Recheck bit-identical raw traces in repeated trials. Report whether any improvements extend to the moderate aperture.
