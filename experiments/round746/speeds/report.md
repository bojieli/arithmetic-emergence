# Two more velocities and a separate time refinement

All 14 new trajectories completed. The stationary data generated at the two velocities differ from R740 by at most 1.22×10⁻¹⁷. We reused R743 h=.004 and .002 rest histories and generated new dt=h/4 rest references at h=.004. Moving initial data use the full tilted field history. The unfiltered, unwrapped stationary phase is monotone in every case. Inversion gives age without inserting the expected rate. Position is still supplied.

| Speed | Expected | Species 1 | Species 2 |
|---|---|---|---|
| .32 | .89355496 | .89353735 | .89356273 |
| .58 | .58124474 | .58124404 | .58117561 |

Values are age slopes over frames 16–64 at h=.002. Maximum deviation over frames 0–80 on this grid is .0000305. The maximum discrepancy across all grids and windows is .000196. Halving dt alone at h=.004 changes slopes by at most .000005. All [targets](protocol.md) pass. Results (`results.log`). The larger velocity produces an initial periodic-edge tail up to 6.28×10⁻⁹, far from the tracked center.
