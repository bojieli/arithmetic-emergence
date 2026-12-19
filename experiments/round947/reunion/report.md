# Positive return age in a driven scalar field

All six tracked phase gains pass the [timing criteria](protocol.md). R36 motion fails at both amplitudes. W reaches 94.44% of the predicted reversal displacement, short of the required 95%. The motion verdict changes with the tracking aperture, passing at R28 and failing at R42. Final position and velocity pass for all six on the primary detector. Full scores (`latest.log`)

| Strength | Point gain | W | M | P | Species span / prediction |
|---|---:|---:|---:|---:|---:|
| .004 | 2736.4 | 2827.5 | 2781.2 | 2781.9 | 1.69% |
| .008 | 10943.1 | 11308.0 | 11123.4 | 11125.8 | 1.69% |

These are mean excess ages in millionths of simulation time over 880–960. Doubling strength multiplies them by 3.99928–3.99944. The finite-body forecast (`compare.log`) reduces RMS discrepancies from 64.22 to 1.37 and from 257.55 to 7.21. Summary (`summary.log`)

The field does positive work on the age reading along the return path in the sense that its integrated rate contribution is positive. At leading order it contributes twice the magnitude of the kinetic loss. The sign tests the scalar coupling. The common quadratic scaling also holds for finite-body errors, so weak excitation alone will not eliminate their fractional contribution at fixed pulse duration.

The second readout (`../../round950/age/reunion.log`) passes with tracked raw and corrected readings. A corrected detector held at the launch site fails even though the body returns. At high strength M gives 12% and P 208% of point. A correction accumulating along the wrong path retains its history. Comparisons use separate synchronized simulations, preselected clocks and a supplied uniform kinetic law.
