# Does cancellation explain the outlying velocity forecast?

Sections 3 and 7. Seed 3204 in R1525 had relative RMS error 1.529 under the leave-one-out forecast. If two individually accurate terms nearly cancel, their sum can look inaccurate on a relative scale. An omitted waveform can also produce a large residual even when the two terms reinforce.

Reproduce the two-term prediction on each complete mesh. Define cancellation as one minus the RMS of the sum divided by the sum of the individual RMS values. Rank the absolute RMS error and report it relative to the sum of term norms. Resolve the error orthogonally into the component parallel to the prediction, the remaining component in the two-waveform span and the orthogonal component. This retrospective decomposition uses the measured target only for scoring. Also omit each additional training seed in turn to check instability. Validate the squared error identity, ranks, R1525 peaks and relative errors.

Predict seed 3204 has cancellation above .5 and its residual is less than .25 of the sum of term norms. A stronger alternative explanation would be an error outside both learned waveforms. Report the best attainable relative error in their span, and the smallest and largest errors under deletion. Do not use these target fits as forecasts.
