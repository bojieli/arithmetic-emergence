# R995 | Locating the impulse residual

**The large corrections in [R988](../../round988/stress/report.md) track the changing size of the core.** Restricting the nonuniform-channel moment to physical radius 80 reproduces its global value within 16.51 ppm of launch energy across 12 cases, with 9.01 ppm RMS error. The correction reaches 494 ppm. A separate estimate from the equal-time energy second moment agrees within 4.55 ppm at that radius. There is measurable outward transport, and a small total correction can include a substantial relative contribution from the exterior.

## Where the correction accumulates

Use the R983 isolated launches, the R988 radial solver and the [R986](../../round986/audit/report.md) transverse moment convention. Write m for the graph mean of the field X, Y=X−m, μ=z/r, and D=∂t+∂z. The correction tabulated below is

    J_Y(R) = ½ ∫_{r≤R} p″(t−z) r²(1−μ²) ⟨|DY|²⟩ dt d³x/(4π).

Divide by initial energy E in the same 4π convention and multiply by one million. R in the integral is the wave-coordinate radius, equal to physical radius divided by .712768189823743. All radius labels in the table are physical. The total scalar-adjusted excess I+L−E is approximately −J_Y. The channel-mean correction to this rule reaches 3.9 ppm in R988. Signs here follow J_Y. The full column includes all radii through t=1600 without a tail correction for Y. Time-step extrapolation uses (4×.02 result − .04 result)/3 at h=.5.

| Clock | Width | R48 | R64 | R80 | R96 | Full |
|---|---:|---:|---:|---:|---:|---:|
| W |150|62.1|−3.6|−6.3|−2.9|−3.6|
| W |300|49.6|44.5|12.3|14.6|15.3|
| W |450|41.8|59.5|36.3|32.0|33.6|
| W |600|42.1|60.7|51.6|46.7|47.8|
| M |150|453.9|489.1|478.9|482.5|493.6|
| M |300|337.9|372.8|368.7|366.4|378.0|
| M |450|122.9|128.4|125.4|122.2|130.7|
| M |600|−93.3|−98.5|−101.3|−104.0|−98.0|
| P |150|439.6|465.5|456.0|459.9|472.5|
| P |300|380.5|412.1|408.0|406.4|420.9|
| P |450|194.6|201.6|198.5|195.2|208.1|
| P |600|−32.5|−35.7|−38.7|−41.6|−30.9|

The shell contributions can have either sign because p″ changes sign. W needs a larger aperture than the other two clocks. At P width 600 the R80 exterior adds +7.8 ppm, about one quarter of the total magnitude. This calculation localizes a signed integral and does not certify that any portion of the field stays bound forever.

Use e_Y=(⟨Y_t²⟩+⟨Y_r²⟩)/2+V, assigning the entire interaction potential V to the deviations. This leaves precisely the free kinetic energy of the scalar mean in the complementary channel. Outside radius 96, e_Y accounts for 3.1, 68.0 and 122.0 ppm of M launch energy at t=300, 600 and 1500. P gives 3.8, 86.7 and 191.7 ppm. The volume integral of −⟨Y_t Y_r⟩ divided by that of e_Y over t=400–1200 is +.216 for M and +.246 for P. Their corresponding ratios beyond R160 rise to .292 and .307. These are signatures of outward transport. They measure neither escape to infinity nor the momentum of a recoiling core. Shell data (`summary.txt`).

## Equal-time check and launch controls

Replace the null-plane moment by an equal-time spherical second moment

    A_R(t) = ∫₀ᴿ r⁴ e_Y(t,r) dr,
    J_size(R) = ⅓ ∫ p″(t) A_R(t) dt = ⅓ ∫ p(t) A_R″(t) dt.

The coefficient follows from the angular average 1−μ² of 2/3 and the half factor in J. Replacing ⟨|DY|²⟩ by e_Y and t−z by t is a diagnostic approximation. For a slowly varying nearly virialized core the angular stress correction can be small. No such assumption enters J itself. Constants and linear drifts in A_R cannot contribute. At R80 the RMS discrepancy between J_size and J_Y is 2.05 ppm. Integrating all radii gives 1.56 ppm. For M width 150 the R80 estimate gives +479.0 ppm against +478.9. At width 600 it gives −101.3 against −101.3. The largest mismatch occurs in W at short width. Moment comparisons (`partition.txt`).

The following controls use dt=.04, h=.5 without extrapolation.

* Shifting the first edge from 225 to 525 leaves the isolated body unchanged. At width 150 the M and P global corrections change from +494 and +472 to −418 and −351 ppm. Their R80 values become −419 and −356. The energy estimate agrees within 4.87 ppm at R80 over all delayed cases. The sign reversal in a fixed region supports a changing core size. The largest delayed change when truncating at 1200 is larger than in the original cases, so delayed global values are less precise.
* Truncating the initial nonuniform field at physical radii 48–64 instead of 80–96 makes W especially sensitive. Its width-150 correction becomes +287 ppm, of which +251 lies inside R80. The corresponding M and P totals stay near +494 and +474. The altered cutoff intersects more of the broader W core.
* Reinstating the radial mean of the initial R494 profiles while retaining the original nonuniform launch suppresses the response. With a 1/r continuation beyond 400 wave units and taper from 1700 to 1820, the largest magnitude is 11.1 ppm across all twelve cases. The R80 past domain through the observed pulse excludes this remote taper. With the restored mean tapered at physical radii 80–96 instead, M and P at width 150 retain +155 and +136 ppm. A compact restoration launches an inward disturbance as well as an outward one. These controls change the initial mean and energy. They evaluate J_Y only. The scalar-free launch relation to the outgoing waveform needs adjustment in these runs.
* Tapering the restored scalar at 300–400 wave units gives −138 ppm for M width 150 and −120 for P. Moving that taper to 700–800 gives −8.9 and −9.5 ppm, within .02 ppm of the remote-taper run. Late widths respond more to the 700–800 taper. Taper and boundary data (`check.txt`).

## Finite-radius stress balance

The split has an exchange term. Set F equal to the mean graph force on X and put j_Y=−⟨Y_t ∇Y⟩. Define the canonical stress T_Y using Y for derivatives and the full V for pressure. Its energy balance has source F m_t and its momentum balance has source −F∇m. This follows by subtracting the scalar kinetic stress of m from the full stress. Let S_Y be the spacetime integral of p(T_Y,xx+T_Y,yy) on a ball. Twice integrating the two conservation laws against transverse moments, as in R986 but keeping the surface terms, gives

    S_Y − J_Y = ∫ [p r(1−μ²) F m_r + p′ b F Dm] dV dt
                + ∮ [p r(1−μ²) T_Y,rr + p′ b (⟨Y_t Y_r⟩+μ T_Y,rr)] dA dt,
    b = r²(1−μ²)/2,  p = p(t−z).

Divide both integrals by 4π. The cutoff times must enclose the support inside the ball, which holds through R220 in the baseline test. At R80 and M width 150, S_Y=22808.0 ppm while J_Y=478.9. The two volume terms are 22320.6 and −4.9, the two surface terms 5.5 and 7.9 ppm. Ignoring scalar exchange would drastically overstate the nonuniform correction. The largest R80 balance error is about 70 ppm at dt=.04, 17.5 at .02 and .009 after two-step extrapolation. This is a check of the partition using the same field data.

## Error checks and reproduction

The calculation repeats R988's four-node angular quadrature, .4 sampling cadence and Simpson time integration. Direct sums use bins of whole radial cells, with surface stress interpolated at a midpoint between the last included and first excluded node. Halving dt from .04 to .02 changes R80 J_Y by at most .69 ppm. Coarsening h to 1 at .04 changes that quantity by at most .15 ppm. Stopping at t=1200 rather than 1600 changes the original totals by at most .33 ppm at dt=.02. In delayed controls this check reaches 16 ppm. Interior values at R80 are insensitive to the time cutoff once the pulse support clears the sphere. All RMS comparisons use the 12 profile-width combinations, which share launch histories.

Run `bash replay.sh` here to refresh tables or `bash replay.sh full` for the local CPU trajectories as well. Stored results occupy about 90 MB. In summary.txt (`summary.txt`) blocks labeled .02 use extrapolated J and raw .02 energy samples. The equal-time values in partition.txt (`partition.txt`) use the same extrapolation as J. The 9999 label denotes all simulated radii.
