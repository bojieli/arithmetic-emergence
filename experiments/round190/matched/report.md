# Matching velocity at launch resolves the terminal sign discrepancy

At matched initial velocity all 14 terminal velocity differences point towards the source. The two lower harmonics agree to within 3.97% in these trials. This passes the 20% criterion even for the two newly held-out directions at .65c. An inward sign is therefore consistent with the earlier outward terminal shift at fixed carrier momentum. The two preparations impose different initial velocities in the scalar field.

## What changed

Each active and vacuum launch uses its own carrier momentum to target the same initial charge velocity. The predecessor is dressed by the local scalar field as in R180. Only the launch state enters the solve. Subsequent evolution is free of controls. Source insertion, widths, coupling and observation interval are in protocol.md. The largest measured launch mismatch was 1.04×10⁻¹², well below 10⁻¹⁰. The solver and measured launch velocities differed by at most 2.23×10⁻¹⁶. We subtract the velocity of a paired vacuum trial at the final time. Independent vacuum drift reached 5.13×10⁻⁹.

## Velocity results

The values below are the two signed terminal differences, in units of 10⁻⁷. Positive launch velocities move away from the source.

* At rest, −4.110 and −4.201.
* At +.25c, −3.724 and −3.724. At −.25c, −3.955 and −4.075.
* At +.50c, −2.597 and −2.672. At −.50c, −3.227 and −3.208.
* At +.65c, −1.710 and −1.701. At −.65c, −2.259 and −2.171.

After removing the source's charged component at injection, all 14 differences remain inward. The maximum symmetric disagreement between harmonics rises from 3.96% to 5.29%. A constant scalar bias produces at most .631% of the intact moving response. The largest relative drift of the extracted probe charge in the intact runs was 2.69×10⁻⁸. This charge concerns the sign-isolated component of the probe.

## Momentum depends on preparation

Every intact velocity-calibrated kinetic momentum shifts inward. For both derivative lengths the finite-difference canonical momentum per unit charge also shifts inward once its launch offset is removed. Its terminal value relative to vacuum can be positive for the faster incoming packets. For harmonic 2 at −.65c, the carrier starts 10.084×10⁻⁷ above vacuum and the P₂/Q offset falls from +9.550 to +7.450 in units of 10⁻⁷. The kinetic offset ends at −3.963 in those units. Inferring a force from the terminal canonical difference alone would misidentify the direction.

The 8-unit tests use a single source, a single resolution and a chosen momentum calibration. They show approximate agreement for this packet family. Exact universality, a continuum limit and independent momentum conservation require separate tests.

Run `python3 round190/matched/portable.py` from the repository root with the files in portable.sha256. The complete directory also supports `sh replay.sh` with the dependencies in its manifests. comparison.json contains every start and end measurement, including Q, integrated current, carrier and both canonical estimates.
