# Preparing the probe in the scalar field restores an inward velocity change

In the R150 spectral experiment a moving probe prepared with its vacuum predecessor gained outward velocity in a uniform field. With the predecessor computed in that field, the largest residual response among the eight moving uniform controls fell to .183% of the old response. Each of the ten intact launches accelerated inward after subtracting its own free drift. Initial velocities differed between the active and vacuum cases, so a comparison of terminal velocities alone still fails.

## Preparation

Keep the R150 current probe field and central momentum unchanged. Let L be its free spatial operator and D the positive weighted one/four-step stencil. On a link i,j, replace the weight of L by the original weight minus γ times the D weight times bᵢ+bⱼ. Use the full modified operator L_b inside the same polynomial approximation to the positive-frequency predecessor R(L_b)f. This includes the interaction between the stencil and spatial variation of b. The constant variant uses the forecast at the probe center. The local variant uses the filtered scalar profile from the simulated source at t=56. No fitted terminal data enter this preparation. Evolve all fields for eight more units with the original rule, without further drive.

Each velocity change is the active final minus initial velocity, less the corresponding change in vacuum. Velocities use the Noether current and signed charge of the odd component isolated by opposite probe signs. Positive velocity points away from the source. Harmonic 1 shares the source channel. This extraction can therefore include changes induced in the source.

## Results and limits

Pairs give harmonics 1 and 2 in units of 10⁻⁷.

* With the constant predecessor, the response was (−3.978,−4.424) at rest, (−3.914,−4.132) at +.25c and (−3.079,−2.817) at +.50c. Maximum relative disagreement across all five signed speed pairs was 10.63%. The result differed by at most .52% from the earlier separate intact minus uniform measurement.
* With the local predecessor, the responses were (−4.110,−4.201) at rest, (−3.724,−3.724) at +.25c, (−3.955,−4.075) at −.25c, (−2.597,−2.672) at +.50c and (−3.227,−3.208) at −.50c. Maximum disagreement was 2.98%. The neutral-only projection gave inward signs with maximum disagreement 5.30%. Relative errors use 2|a−b|/(|a|+|b|).
* Free drifts reproduced R150. Both stencils on harmonic 2 gave impulse closure errors below 3.49×10⁻⁸ of the probe transfer. The largest absolute normalized momentum residuals were 1.19% at stride two and 4.88% at stride four. This does not give an exact momentum conservation law.

Initial shifts between harmonics differ by less than 2.83×10⁻⁸, but the common change relative to vacuum is larger than the signal in several cases. At +.50c the local prescription starts the two active probes faster by (5.623,5.899)×10⁻⁷. Their final velocities relative to vacuum are still positive by (3.026,3.227)×10⁻⁷. The sign of the terminal difference is therefore consistent with an inward change during evolution. A decisive terminal comparison must match the measured launch speed. The predecessor also uses a spatially extended calculation with access to the field. This is a conditional preparation result for two lower harmonics, one source and one resolution. The known upper-band exception remains.

Run `sh replay.sh` here. For the portable scoring subset, include portable.sha256 and each listed path relative to the repository root, then run `python3 round180/dressed/portable.py`. It scores the stored raw records in a temporary directory. To reacquire in a separate copy use `sh launch.sh constant` and `sh launch.sh local` on GPU 2.
