# R960 | Timing of charged radiation

**The displaced receiver samples a different charged field. That change has the right sign and accounts for part of the late error.** At D240 over 900–1072 it contributes +2.16 to +2.59 ppm to the one-way differential clock rate. The R955 residual after R937 is −7.57 to −9.75 ppm. The two source-centered corrections are appreciably smaller for forcing inside radius 80. Both change sign as the radius changes. These are retrospective calculations with no fitted coefficients.

## Calculation

Recompute each isolated radial launch from R791, using R858 inversion symmetry with multiplicity weights on the 65 representatives. Work at h=1 in wave coordinates with time step .125 and physical separation D=240 or 300. Let P remove the graph mean, d=D/c, M the graph matrix, H(F) the Hessian of the potential on displacement F, and T the translation and angular projection operator. P retains all massive graph coordinates. It also retains any massive sectors with zero counter label.

The reference one-way model is R955 at step .02 with R937's coupled point correction. Read the excess one-way minus measured rate from R955 (`../../round955/cadence/latest.log`). Add changes in model rate with their signs. All comparisons are receiver M or P minus receiver W for the same source. The existing point correction treats motion in the scalar coupling and kinetic clock factor. It excludes the charged additions below.

* **Detector sampling.** For isolated source S, calculate E(t)=P[T₀₀(d−x(t))−T₀₀(d)]S(t). Here x is the inward R937 trajectory from isolated waveforms, measured in speed-one units. Translate at each time, including the change in the angular bounds at every radius. Use E as the change of incident field at the receiver. This is a sampling approximation with the receiver Hessian held at rest. It omits convective terms in the scattered field, simultaneity changes across the detector and the effects of changing receiver phase or shape. This models changed exposure during interaction, distinct from shifting the readout on the recorded solution as in R918.
* **Source dipole.** Project the scalar mean of isolated receiver R into the source-centered axial dipole as in R911. Use the coefficient multiplying the axial coordinate, with the five-dimensional radial Laplacian. For this incident coefficient B solve
     
      (∂tt−Δ+H(S)) Y = −[H(S)−M] g B.

  The smooth quintic gate g drops from unity to zero at physical radius 80±8. It restricts only the drive. Translate the dipolar field back to receiver monopole as C=P T₀₁(d)Y. This includes source translation and internal dipole deformation. There is no added neutral return.
* **Source monopole.** Use the corresponding scalar spherical average for B with three-dimensional Laplacian. Use C=P T₀₀(d)Y. This includes the source phase lag and any spherical deformation. The isolated-source clock shift from Y at the latest integer before 1072−d is diagnostic. At D240 it is −.663 to −.672 in receiver contrasts. This lag alone cannot be interpreted as the timing change of a massive signal at the detector.

For each incoming change C or E solve the same equation at the receiver with S replaced by R and g=1. Add that incident change to the scattered variation and compute R843's central phase-age derivative. The paired readout is a moving radius-36 measurement, introducing additional aperture uncertainty. The mass matrix remains in both wave equations. In a freely propagating sector with frequency ω and wavenumber k the dispersion obeys ω²=k²+m². A translation Δx changes the phase by kΔx, while a time shift of equal numerical size gives ωΔx. The latter can greatly overstate the effect for slow waves. The return calculation avoids choosing a common effective group speed.

## Controls

Unlike the sampling change, the absolute charged return can contain overlap terms shared by the two descriptions of one-way coupling. At lowest order the bilinear force for a graph-constant incident field B is 2 B M S. The one-way receiver equation already includes the interaction of its own scalar field with the incident charged wave. Following R906, solve the corresponding free equation for U with source −2 g B M S. Substitute Y−U for Y only at translation to the receiver. The residual measures additional source scattering beyond this shared term. Angular projections about different centers do not commute. This control is a diagnostic of the split, without proving unique separation.

## Results

RMS rates in ppm over the four M−W and P−W contrasts against M and P sources. Each post window covers +40 through +160 relative to 2D/c. Late denotes 900–1072. Columns after baseline are cumulative. The last column uses both source corrections at radius 80. Shared W baselines and overlapping windows limit independence.

| D | Window | R955 with R937 | Add detector sampling | Also add source dipole and monopole |
|---|---|---:|---:|---:|
|240|post|1.625|.900|.949|
|240|late|8.831|6.515|6.185|
|300|post|1.742|.772|.769|
|300|late|1.642|1.365|1.360|

Detector sampling alone improves all 16 signed discrepancies in absolute value. For D240 late the added rates are +2.593, +2.161, +2.173, +2.339 in MM, PM, MP, PP order with receiver first. Changing h to 2 moves any of the 16 detector estimates by at most .037 ppm. Halving the time step moves them by at most .025 ppm. For the radius-80 dipole the respective changes are .017 and .006 ppm or less. These controls test the two initial calculations only. They do not establish resolution of the monopole or paired dynamics.

At D240 late the radius-80 source dipole and monopole add +.016 to +.312 and +.088 to +.250 ppm. At radius 48 both turn negative with magnitudes below .042 ppm. With unrestricted drive both are negative and individually reach −2.32 and −2.67 ppm. Restricting the first interaction thus changes the inferred signal much more than halving the step. At radius 80 the Born-subtracted sum with detector sampling leaves 5.976 ppm RMS late, versus 6.185 without subtraction.

The unrestricted Born-subtracted late D240 tests change sign again. The dipole contributes +.29 to +1.30 and the monopole +.24 to +1.61 ppm. Even adding both and detector sampling leaves a negative residual in every case. An absolute charged source correction is poorly identified by this split. A localized source phase lag or Doppler shift alone fails to explain the late discrepancy. A cleaner test would vary source phase directly with matched neutral histories, then compare the change in paired and one-way rates. Mutual changes of angularly resolved charged fields and nonlinear receiver motion remain open.

All changes (`table.txt`) include d and m columns for dipole and monopole, radius 48, radius 80 and unrestricted (inf). Clean denotes free Born subtraction, evaluated only at D240. RMS and numerical controls (`summary.txt`) use rounded contributions from those tables. Run `bash replay.sh` here to rescore stored histories and `bash replay.sh full` to regenerate with clang++ and the R408 environment. The initial directory archives superseded setup files.

