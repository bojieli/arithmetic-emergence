# Resolution and volume have distinct effects

The receding signal at d=−30 has the wrong sign on side 100 in both meshes. At .60c, the signed full response divided by its static value changes from −1.133 on side 100 to +.2149 on side 150 at spacing .2. At spacing .1 it changes from −1.392 to +.0946. The corresponding .40c changes are −.4387 to +.3346 and −.9594 to +.2112. The blended signals change sign with them. Halving the spacing on the same small physical box therefore does not remove interference from periodic images.

For the ratio D of the blended and full responses, each divided by its own static value, the corresponding side-150 .60c values are .65971 and .66552. The change in this ratio from side 120 to 150 at d=−30 is .00155 on the coarse grid and .00937 on the fine grid, consistent with the prediction that the refined problem is more sensitive to the remaining images. This ratio can converge substantially faster than the two individual responses.

At d=24 and .40c on side 150 the coarse responses are −.01540 and +.02772. At the same **fraction of the new characteristic speed**, refinement gives −.17775 and −.11933. At the same **absolute speed**, the refined responses are −.01489 and +.02337. This last pair remains oppositely signed. Both absolute-speed cases fall below the predeclared five-percent cutoff on the full denominator. They remain in the results and are excluded only from the better-conditioned ratio subset. The sign near cancellation is sensitive to how initial velocity is matched.

## Prespecified ratio checks

Among retained ratios, 45 of 45 volume changes from side 120 to 150 and 50 of 55 spacing changes were less than .05. Four spacing failures were on side 100. The fifth was the side-150 absolute-speed comparison for .60 of the original speed unit at d=−30, where D changed by .05225. Including small denominators, 47 of 48 volume comparisons and 50 of 60 spacing comparisons passed. The largest absolute differences were .13573 and 2.47045 respectively.

On the two larger sides the coarse fractional and absolute groups share the same 24 input cases. The velocity and launch-bond predictions each passed 22 of 24 there, including all 22 retained. Unity passed 10 of 24. On the finer mesh the first two predictors each passed 20 of 24 at matched fractions and 22 of 24 at matched absolute speeds. All 24 fractional cases and 22 absolute cases met the denominator threshold. Unity passed only 10 per group. Neither simple velocity scaling nor the launch bond gives a uniform prediction.

At the highest sampled speed both refined receding stations on side 150 meet the predicted D<.85 under both speed conventions. The range is .65305 to .71196. At the intermediate .40 speed their range is .85081 to .87919 and none meets that threshold. These separate counts avoid extending the ambiguous description “high speed” to untested velocities.

## Scope and checks

All measurements here use the order-γ² coefficient of a specified paired launch. The ratio D is unchanged by an overall rescaling of the initial source at this order. R201 explains why matching the original quadratic preparation energy cannot fix all positive-frequency energy conventions at finer resolutions. R212 compares absolute amplitudes after a separate rescaling. The large refined calculation uses the whole source volume, including grids of 1500³ positions, with magnetic and reflection reductions and a smaller detector volume justified by the finite support bound in protocol.md.

The compact detector and full-domain control agree within 4.45×10⁻¹⁶ of the static scale. Against 32 independent nonlinear side-100 signals, the largest discrepancy is .000281 on the static scale. A failed SSH connection on case 35 yielded no usable data. The unchanged code reran that case. Diagnostics are retained in interruptions. Run `sh replay.sh` for standard-library scoring from archived binary records. The CUDA launch script requires the original remote GPU environment.
