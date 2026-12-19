# Communication across distinct matter modes

On the 125-field original graph with R705 split stiffness, all three receivers detect a slow-field source before direct slow propagation could reach them. The measurement reads the difference of two simultaneous matter projections four units apart. Each comparison uses its own evolving state. Neither the fast scalar nor a counterfactual trace enters the readout.

| Receiver mass | D=100 | D=180 | D=280 | 180 / difference |
|---|---:|---:|---:|---:|
| .415627 | 98.8 | 180.0 | 279.8 | .99448 |
| .359436 | 99.7 | 182.0 | 279.6 | 1.00056 |
| .928851 | 98.8 | 178.2 | 278.8 | 1.00000 |

Times are first crossings of absolute difference 10⁻⁷ at h=.05. The middle ratio slightly above unity is a threshold and phase effect. No event approaches the literal earliest continuum time D−6 from the edge of the compact source to the near tap. The direct slow arrival bound at D=280 is 274/.7=391.43. All signals exceed 3.97×10⁻⁶ in peak magnitude. Absent source, absent receiver and all-slow controls remain below 2×10⁻¹⁵ in the windows. Last halving of h and dt changes the waveform by at most .384% of peak. Results (`results.log`) and [design](protocol.md).

The gain sensitivity check (`balance.log`) is retrospective. The 10⁻⁷ trigger can fire within 3.3 time units with relative gain mismatch as small as 10⁻⁵. An initial calibration obtained from the two symmetric receiver readings recovers arrival times within .1 for all nine finest traces even with 1% constant gain mismatch. This assumes a symmetric and centered packet at launch. Preparation offsets, gain drift and measurement noise remain separate issues.

The detector needs two spatial samples or an equivalent spatial derivative and a way to compare them. A single temporal channel cannot in general substitute for those data. The response here requires a prepared receiver. The tested transmission is presence versus absence, since opposite source signs produce almost equal early responses. This supports a shared operational channel in one external spatial dimension with W uniform. The scalar speed one and matter speed .7 were supplied independently. [R711](../../round711/born/report.md) demonstrates scalar transfer in the smaller axial sector.

Run prep.py using the R408 environment. The launch used send.sh cloudml 1 0 3 1 and send.sh cloudml2 6 2. Run fetch.sh then score.py and balance.py.
