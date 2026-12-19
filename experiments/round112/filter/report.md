# Can the interaction remain weak enough for a strong packet?

The added coupling that improves weak clock shifts can also destabilize a strong excitation. In a reduced geometry the original strong launch reached a peak field above 10⁶ at tick 45. Two alternative interactions stayed below 177 over 1,600 ticks. Their costs differ. One removes almost all of the upper mode's contribution to the source. The other changes the response to large fields while preserving the leading weak-field predictions.

## Launch and diagnostic

Use the upper-band carrier from [the moving packet study](../../round96/core/report.md), counter harmonic −1, axial phase increment .16 per site, Gaussian width 9.5, previous profile traveling at −.2111233. We retained the axial envelope and removed the transverse envelopes. The resulting field repeats every 10 sites in x and two sites in y. The numerical evolution includes every position of this periodic cell, five counter labels and an axial ring of 400 or 800 sites. It is a different physical launch from a localized three-dimensional packet.

We report peak absolute field, spatial mean, integrated source density divided by site count, and the mean squared amplitude left after counter subtraction. These include returning waves. The stop threshold is a safeguard, not a singularity test. The finite-time comparison does not establish stability, transverse confinement or a particle mass.

## Spatial filter

With P the counter mean, T = I−L/C, w=(I−P)u and S=TPu, replace w in the interaction only by v = F(L/C)w. The added potential is −γ Σ S v Lv and the force is

    γ {T P(v Lv) + (I−P) F [S Lv + L(Sv)]}.

Use F=1, F=1−x and F=1−3x²+2x³. For an eigenmode λ the leading source and fractional frequency shift are multiplied by F(λ/C)². This can destroy the agreement of probes from different bands. The polynomial is local but enlarges the maximum propagation distance. The weak response of low-frequency modes is preserved approximately.

At amplitude 70 and 400 sites the initial means of v Lv were 2120.31, 7.072 and .2085. The corresponding ratios to the original were .00334 and .0000983. The narrow-carrier prediction with λ=13.6791 and C=14.5069 gives .00326 and .000091. The finite spectral width matters. At 800 sites only half the box-averaged source is expected for a packet with the same width. The total remained nearly unchanged.

The unfiltered force reached the guard at tick 45 at both lengths and for either coupling sign. Adding a positive square term γ²⟨Sw,L(Sw)⟩/2 delayed it to tick 66. The charged gradient energy then equals ⟨(1−γS)w,L[(1−γS)w]⟩/2. This controls only that term. The original logarithmic on-site potential remains unbounded below. At amplitude 35 the unfiltered and square cases reached the guard at ticks 126 and 166. Both spatial filters passed the initial 400 ticks. In the longer 800-site follow-up both signs survived 1,600 ticks for either filter at amplitude 70.

## Saturation

The [second test](saturation.md) uses b(S)=S/√(1+S²/R²) and ΔV = −γ Σ b(S) w Lw. Differentiation gives the force

    γ {T[b′(S) P(w Lw)] + b(S)Lw + L[b(S)w]}.

Because b(0)=0 and b′(0)=1, the initial source at S=0 and the infinitesimal signed clock response are unchanged in both bands. At finite amplitude the rate of sourcing decreases. This is an extra physical assumption with a new scale R. It does not guarantee a lower energy bound. The operator retains the two-link reach of the original interaction.

The 800-site follow-up at amplitude 70 reached tick 1,600 with R=.25,1,4,16 at both signs. The R=64 case crossed the guard at tick 115. With R=1 the largest field amplitude was 176.39, versus 154.85 with zero coupling. The final mean squared counter deviation was 74.95 versus 73.71. A mean squared deviation is not a measure of packet width. Tracking localization in three dimensions is required.

Independent centered directional differences on a mixed state agreed with the force contraction to relative error below 1.9 × 10⁻⁷ in all variants. Run python3 run.py and python3 saturate.py. Each output row lists tick, peak amplitude, spatial mean, source before multiplication by γ per site and mean squared counter deviation. Cases use axial size, law index, coupling, launch amplitude and optionally the time horizon. Indices 0–3 mean unfiltered, linear filter, cubic filter and square. Indices 4–8 mean R=4^(index−5).
