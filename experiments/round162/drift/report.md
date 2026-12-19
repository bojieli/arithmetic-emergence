# Multiplication when the relative phase changes between launches

R160 shows an exact ambiguity if the relative phases are independent and uniform. Here they are unknown but vary as a polynomial in an equally spaced slot index. A slot is a fresh simulation with a new displacement noise pattern, read at the same place and age. There is no communication among launches. A comparison over shots requires external memory, an agreed origin, scheduled access to a sender capable of encoding the negative of its operand, and repeatable wave shapes.

Write q=ab mod 5, sⱼ=(−1)ʲ and let yⱼ be twice the measured clock intensity harmonic phase, in turns. The empirical observation model is

    yⱼ = 2sⱼq/5 + P(j) + eⱼ mod 1.

P includes the two unknown phases and a common propagation offset. Slot-dependent deviations, including changes in the transfer function, enter e. The exact group identity does not by itself establish this linear phase law. We test the decoder on the actual wave outputs.

With m+1 slots take wⱼ=(−1)ʲ binom(m,j). Then Σwⱼjᵏ=0 for k<m and Σwⱼsⱼ=2ᵐ. The receiver outputs

    q̂ = (2^(m+1))⁻¹ round(5 Σwⱼ yⱼ) mod 5.

A whole turn in any coordinate changes the rounded integer by a multiple of five, so no phase unwrapping is required. When P has degree below m this recovers q whenever |Σwⱼ eⱼ|<1/10. Three slots tolerate an arbitrary affine drift in the ideal model. Four tolerate arbitrary quadratic drift. The deliberately curved panel adds j(j−1)/10 turns to y, shifting the three-slot integer by one and hence making every three-slot answer wrong in the small-error regime.

## Results and limits

With γ=.032, all 25 pairs under affine drift gave correct clock results in three slots. With only the first two slots 7 were correct. Under the chosen quadratic drift the three-slot rule gave zero correct and the four-slot rule 25. The mean channel exhibited the same counts. Disabled interaction, missing A and missing B each gave abstention. At the original fixed observation the first-mode-referenced clock also gave all 125 active single-slot readings correctly, whereas the clock alone without differencing gave 27. The detector measures Fourier harmonics at a prescribed time 29.4 over a radius .9, as in R160. This is not a demonstration of delivery by that time.

The affine and quadratic panels share slots zero and one. There are 125 distinct active shots and 15 control shots. Each input pair gets one random pair of initial offsets and slopes and one prescribed curvature. These are deterministic results on that panel. They do not estimate a general error probability. At four-bit rounding of the doubled phase the affine three-slot and curved four-slot clock scores fell to 24 and 20. R163 changes the schedule without changing the number of measurements.

The summary prints mode 0 for clock, 1 for mean, 2 and 3 for their respective locally referenced versions. The three counts are correct active labels, silent controls and active abstentions. Then come maximum absolute wrapped phase error in fifth-turn units and correct active counts for 3 to 10 bits. Quantization is applied after extracting a phase. It does not include the potentially more expensive amplitude measurements.
