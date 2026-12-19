# How many sites does the receiver need?

The 500-site R95 comb and both 125-site variants recovered all 600 products and rejected all 264 omission controls. Each detection also met the 2% gradient RMS criterion in both bands on the corresponding R95 record. Three counter labels can suffice, but the choice of labels matters.

We repeated the hidden timing and 30-bit measurement of R95 at w = 50. Positions were (x,5j,50,z). The full comb takes x,j from −5 through 4. The smaller combs use −2 through 2 or the five even values from −4 through 4. Each uses all five z values and the fixed weighted sum and two-frame detector of the protocol.

The initial 75-site prediction failed. With labels 0, ±1, the even pattern retained every product but produced two false alarms across three boxes. The compact pattern gave 151, 155 and 154 hits out of 200 and 40 false alarms per box. Using only z = 0 gave false alarms on every control.

After inspecting N400 we substituted 0, ±2 and froze the revised prediction before analyzing the N500 and N600 apertures. The normalized contrast

[u(0) − (u(k)+u(−k))/2] / [2(1−cos(2πk/5))]

cancels the constant and retains the same first harmonic for either k. Moving from k = 1 to 2 reduces relative second-harmonic leakage from 2.618 to .382. Both 75-site patterns then passed all product, gradient and control tests. Only the even variant on N500 and N600 was the new primary prediction. The trajectories themselves were already known from R95.

Shortest graph distances set lower bounds on collection. The maximum distance to the center was 12 for the full comb, 8 for the compact 125-site comb and 10 for the even 125-site comb. The revised 75-site choices still required 8 and 10 respectively. The separate gradient filters used 10,410 sites combined, with maximum distances 25 and 40 in the two bands. R100 considers communication capacity.

Run `python3 run.py`, `python3 outer.py` and `python3 delay.py`. Keep the R95 unscheduled binaries and logs available for gradient replay. Each local binary holds 288 cases of 81 frames of 500 signed 32-bit samples at scale 2⁻²². Regenerate with `sh launch.sh N` for N = 400, 500 and 600.
