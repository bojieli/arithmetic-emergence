# Measured motion leaves the P-source timing failure in place

Substituting both measured trajectories in the R937 retarded scalar model changes the predicted late excess by +.064 and −.037 ppm at D240 and +.091 and +.063 ppm at D300 for M−W and P−W respectively. At D240 replacing only the source changes the values by −.005 and −.007 ppm. The original late errors are −7.48 and −9.05 ppm. All four changes stay below the frozen 1 ppm limit across apertures and smoothing widths. Primary (`matrix.log`) and alternate extraction (`radius.log`).

The synthetic check (`check.log`) reconstructs synthetic R937 positions from a fictional uniform phase with the same demodulation. The change of individual rates stays below .005 ppm. The original implementation exceeded the charge table during this check. The [amendment](amend.md) preserves R937 endpoint treatment and adds a radius-225 check. [Protocol](protocol.md) and [hashes](freeze.sha256).

The measured quantity is the slowly varying part of a charged intensity centroid. Internal shape or charge evolution can still change the outgoing wave and received clock. This is a diagnostic with both endpoints observed offline.
