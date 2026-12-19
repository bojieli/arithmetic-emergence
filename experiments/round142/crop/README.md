# How much of the receiver carries the imprint?

## Intervention

At T=34 restart the R141/modal launch with m and F zero and R multiplied by a deterministic axial mask, on both consecutive slices. Keep all 25 transverse sites. This is a controlled removal of degrees of freedom. It changes energy and charge. The length-120 ring, timestep .025, γ=.001 and d=8 are unchanged. The two stronger operand pulses and smoothed clock use the same preparation as R141. Each mask runs with a=2 and b=0,…,4, every omission on this slice of the product table, and γ=0 for a=b=2.

Fix every mask center at X=1.125, the nearest site to the empty clock center at T=34. A radius r includes 40r sites on either side. Let B_d be the centered indicator of sites −d through d and H_h=B_h/(2h+1). Our mask is
\[
 M_{r,p,h} = B_{40r-ph} * H_h^{*p}.
\]
Use (p,h)=(24,2) for r=4,8,12, a hard box (0,0) for r=4 and a broader taper (16,5) for r=4. Convolution preserves compact support within ±r. Its frequency factor is
\[
 \left[\frac{\sin((2h+1)k/2)}{(2h+1)\sin(k/2)}\right]^p.
\]
A sharp cutoff introduces a broad spectrum. Suppression at a single frequency cannot guarantee a quiet intensity detector because squared amplitude mixes frequencies and the packet evolves.

## Detector

Using the same absolute axial origin and sender phases as R141, take the projected intensity of R and form its spatial harmonic at k=2π/5 in three cosine-to-the-sixteenth apertures of radii 1,2,4. Let I denote that complex integral and E the weighted intensity. If |I|/E exceeds 10⁻¹² and E≥10⁻⁶, decode 3 round(arg(I²)/(2π/5)) modulo 5. Require all three apertures to agree for three consecutive frames .1 apart. The first possible completion is 34.3. Primary windows follow the charge center. Secondary windows are fixed at X=0. The latter require no trajectory data. For a separate diagnostic subtract the empty-receiver I at identical fixed sites before dividing by the active E. The uncoupled control also uses the coupled empty reference for this diagnostic.

Counts use completion times in 34.1…39.9 and 40…50. Consecutive completions overlap. The strict late check uses only frames ≥40, with first possible completion 40.2.

## Results

The broad radius-4 taper retains 20.35% of the pre-cut charge. All five products at a=2 read correctly by 34.3. Across the strict late interval, out of 99 possible moving-window completions, the counts in b order are 87,83,16,17,83. Fixed-origin counts are 90,84,34,35,84. Every launch reads correctly at T=50 on both detectors. Neither gives a wrong triple at any time or a control triple across the eight negative launches. Control single windows fire spuriously 143 times before T=40 at the moving site and 360 times at the fixed site. No late control singles fire. Agreement across apertures is essential.

For this taper, fixed-origin subtraction removes every control single. It changes the late completion counts for b=2 and b=3 by one each. As a separate test, for every fixed-origin accepted raw triple endpoint recompute each aperture using the joint integral I_AB−I_A−I_B+I_empty, holding E fixed at its active value. All 1,359 such apertures retain their raw labels and clear threshold. The additive background can nevertheless reach 79.5% of raw magnitude. These diagnostic runs are excluded from primary decisions.

For the other smooth taper, radii 4,8,12 retain 29.85%, 67.18%, 89.49% charge. Their moving-window completion counts over T=40…50 are respectively (0,0,0,0,0), (4,1,0,0,0), (26,11,2,2,11). All recover every product at 34.3 and no false triples occur. With the narrower taper at radius 4 even controls reach three-window agreement on 24 late frames across the eight launches. Demanding consecutive agreement rejects these. A hard radius-4 crop produces 696 false moving triples across the controls. Subtracting the empty baseline at fixed sites still yields 321 false control triples. An edge-induced pattern can carry a misleading phase related to mask position.

## Interpretation

A compact axial fragment suffices to initialize a later readable signal under this preparation and shared phase reference. The mask choice matters greatly. It is selected here from five interventions on the same data, so the strongest result needs independent validation. The final detector thresholds are of order one part in a trillion. The numerical data give no laboratory noise guarantee.

The fragment disperses. For b=2 at T=41.9 a ±4 neighborhood around the broad-taper charge center contains 38.3% of retained Q and 43.8% of projected intensity. At T=50 these fall to 16.6% and 20.9%. The intensity maximum lies at X=14.575 while the center lies at X=3.583. No late moving triple for b=2 or 3 meets both 50% enclosure bounds. The evidence concerns storage in a propagating field initialized from a bounded axial region. A persistent particle or memory traveling as one bound object remains unestablished.

## Reproducibility

Run `sh replay.sh scores` for compressed outputs or `sh replay.sh` to recompute with Python 3 and C++17. The generator and parameters read R141/modal. Uncropped b=2 and empty restarts reproduce the preceding full-sector isolation outputs exactly after T=34 for all measured quantities. An initial replay check included the cumulative peak counter, which resets on restart. The corrected check excludes that history variable alone from the physical observables. Post-cut charge drift across masks stays below 5×10⁻¹⁵. Machine-specific hashes check the archive.

The file scores.json uses mask IDs 0–2 for the three standard tapers, 3 for the hard crop, 4 for the broad taper, and 5 for the full-ring replay. Job 0 is A alone, 1–5 are b=0…4, 6 is empty, 7–11 are B alone, 12 is γ=0. Code 5 means abstention. First and last times are in tenths. In stats.log the control and active-wrong counts are given for single apertures, unanimous frames and triples, respectively. The late strict breakdown follows the aggregate scores.
