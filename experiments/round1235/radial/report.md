# R1235 | Radial clocks can stay concentrated and lose time

**Yes for energy confinement.** In the free linear continuum, two ordinary and central non-Gaussian packets each retain over half their total energy in a radius 24 ball through time 256. Revising their preparation lets them do so even during the two R1232 pulses. Reading phase at the center still fails timing badly. The result concerns a finite interval and a chosen incoming waveform. It gives no indefinitely stable particle.

## Construction

The [R1232](../../round1232/three/report.md) Gaussian result motivates a wider family of radial shapes. Take c²=.95 with ordinary and central masses .415626938 and .359435671. For k in [0,.2] choose a real signed spectral profile v of unit L² norm and set ω²=m²+c²k². The positive-frequency incident field is

    q(r,t) = √(2/π) ∫ k v(k) sin(kr)/(kr) exp[−iω(t−128)] dk / ω.

Each complex field represents two real quadratures. Choose equal incoming energies for their joint test. The ordinary and central internal modes are orthogonal. The total incoming energy ∫ (|q_t|²+c²|∇q|²+m²|q|²) d³x equals 8π per mode in this convention. Omit the 1/2 throughout since ratios cancel it. In the pulse replace m² by m²ρ² for the changing energy. The background energy is excluded.

Writing u=rq, the radial gradient integral to R is ∫₀ᴿ|u_r|²dr − |u(R)|²/R. [base.py](base.py) integrates the sine and cosine products analytically including that surface term. Call the position and velocity Gram matrices Q and V in energy-normalized Fourier coordinates. Positive frequencies give the energy fraction kernel (Q+V)/2 times cos[(ω−ω′)(t−128)]. For each real weighted sum of observation times take the top eigenvector of the weighted kernel. [search.py](search.py) adds violating times and adjusts their weights. The [free design](spectra.py) is a degree-26 Legendre expansion of this vector at 64 Gauss nodes. High cutoffs in the exploration (`search.log`) improve minima but can generate rapid phase excursions, so the pulse experiment freezes .2. No optimality claim is needed.

Independent direct integrals (`free.csv`) of q, q_t and q_r at .25 cadence give minima .57323323 ordinary and .53417474 central. They agree to 10⁻¹³ from 32 to 72 frequency nodes. Continuous-time interpolation is safe here. For the energy vector after removing the common exp(−imt), its global norm is constant and its first and second derivatives in norm are bounded by Ω and Ω² times this constant, Ω=√(m²+.95·.2²)−m. Any normalized local energy therefore has second derivative bounded by 4Ω². Piecewise linear interpolation loses at most 4Ω²(.25)²/8 <.000080 between samples. This numerical construction clears half without relying on a sampled peak alone.

## Transfer to two incident pulses

The [frozen transfer](pulse.md) uses [R1228](../../round1228/transverse/report.md) on the same R1221 quintic fronts. For each component with longitudinal momentum kμ multiply the free plane wave by

    exp[−i m² Δ(t−x/c) / (2(ω−ckμ))].

Use the prescribed center x=cδ, where δ=Δ(t−δ)/2, and target age T=t+δ. This prepares the full initial tails with the coordinate map. It differs from independently superposing a pulse and finite packet at laboratory time zero. The initial total perturbation energy differs slightly from incoming energy. The free design fails near time 128 in the lower pulse. The recorded (`energy.csv`) fractions there are .49380 ordinary and .45742 central. For the upper pulse the sampled minima are .57320 and .53413.

After that failure, [scan.py](scan.py) tested changing the endpoint weight in the free kernel, leaving the rest at the midpoint. A common weight .76, split equally between the two ends, yielded the [adapted design](adapted.py). This uses the same spectrum for both pulse signs and the rest run. It was selected after pulse comparisons. A separate blind validation would need new conditions.

## Adapted energy test

Minimum fractions on the .25 laboratory grid from 0 through 256. The first three columns divide local by **current** total perturbation energy, the last two by **incoming** total for the corresponding mode or mixture. The full time series includes the ordinary incoming ratio as well. The mixture combines energies before minimizing.

|Pulse extremum|Ordinary|Central|Mixed|Central vs incoming|Mixed vs incoming|
|---|---:|---:|---:|---:|---:|
|Rest|.54516|.51573|.53045|.51573|.53045|
|.8|.53819|.50834|.52327|.46712|.50661|
|1.25|.54514|.51570|.53042|.51573|.53045|

The lower pulse takes energy from the packet during passage. The individual central clock fails the half-incoming-energy test while passing the half-current-energy test. Energy series (`adapted_energy.csv`) · Refined time samples (`extra.csv`) · [Methods and interpolation](methods.md)

## Adapted center timing

At the prescribed center take negative unwrapped phase relative to launch and invert the same profile's unforced calibration through time 352. Check all .25-grid intervals of ΔT≥32 from 0 to 256, and separately from 200. The age errors at 240 are measured relative to the predicted offset of −6.051762 or +9.011732. Rate errors use differences of age deviations divided by ΔT, with the central minus ordinary gap taken over identical endpoints. Each ppm extremum keeps its sign.

|r|Age errors at 240|Full ordinary / central ppm|Pair ppm|Post ordinary / central ppm|
|---|---|---|---:|---|
|.8|+.26925 / +.34864|+3299 / +5412|+2676|+1176 / +1319|
|1.25|−.40525 / −.52428|−4870 / −7952|−3186|−1769 / −2043|

The center signals remain above .703 times their initial magnitudes. Phase advances per sample fall within .070… .128 radians. Of 4753 post intervals, 4751 and 4753 fail at least one 500 ppm criterion respectively. The primary free profiles also fail. Angularly distinct plane waves acquire different delays, so the calibrated point reading need not equal T even in the linear continuum. This test leaves open different receivers, shapes and mode combinations. Free design timing (`timing.csv`) · Adapted timing (`adapted_timing.csv`). The inherited light and heavy column names denote ordinary and central respectively, independent of mass ordering.

## Reproduction

Run `bash replay.sh` here with the project NumPy and SciPy environment. It verifies inputs, searches, recomputes the series and checks hashes in the original environment. Replay log (`replay.log`) · [Initial protocol](protocol.md). The two standalone spectrum files expose `masses`, `c` and `spectrum(i,k)` for i=0 ordinary, i=1 central. Use radians, the time origin above, and zero outside the stated band. The spectral cutoff permits long spatial tails. The study assumes infinite space.
