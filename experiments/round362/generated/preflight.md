# Initialization check

The initial implementation oriented each real eigenvector using its first element. That element was exactly zero for the chosen source band, producing an invalid zero launch in the first preflight. This was caught by energy normalization before using the results. Choose sign by the largest absolute component and assert unit RMS for every mode. Rerun every job. No source from the invalid launch enters the reported data.
