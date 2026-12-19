# What to test next in a field implementation

The most discriminating test of the original proposal is to remove access to the preparation history. Start with two independently randomized field preparations, erase the generators' control records from the processor's inputs, and require a third preparation that can enter the same apparatus again. Randomly interleave fresh and recycled preparations while keeping the nominal label fixed. Test both known shifts and unknown operands. Keep all losses in the denominator. A simple winding change under a known drive passes only the first control.

For a physical realization, first establish the state model, shared reference, copy budget and accessible modes. Optical coherent pulses, single-photon polarization qubits and whole classical field configurations have different distinguishability. A bright pulse may supply far more than one copy of a phase. Leakage to an additional mode or a common oscillator correlated with the label changes the input contract. A successful arithmetic demonstration under those conditions could indicate a useful extra information carrier. It would leave the ontological origin of spacetime unresolved.

## Reproducibility and scope

The archive includes the manuscript sources and a Python 3 standard-library replication script. Run python3 reproduce.py from its directory with assertions enabled. The script runs the calculations in a temporary copy and compares their JSON records. The exact arithmetic checks include integer addition thresholds, dyadic product certificates, a lattice norm enclosure, stochastic kernels and polynomial remainders. The circuit scores, rank elimination and probability estimates use floating point. Their mathematical claims are supported separately by analytic arguments. The half-integer lattice is an auxiliary operator arising from local Gram overlaps. It is not proposed as a microscopic spacetime.

This is an internally checked research note. Parallel derivations and code checks share the same research environment. They do not constitute external peer review. No hardware results or claims of priority are implied.
