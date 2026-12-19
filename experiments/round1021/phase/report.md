# Internal orientation matters at fixed site B

A single counter rotation at word position 65000 moves the P directional residual after laboratory speed adjustment from +11.346 to +4.150 ppm on tracked overlap and from +9.776 to +7.480 ppm on launch projection. Both changes exceed the 2 ppm threshold. Volume motion gives changes −6.982 and −2.082 ppm. The axial rest drift changes from −.000926 to −.000897 (3.08%), below the 10% threshold. The odd speed changes from .007748 to .007725. Axial even residuals are now −1.114 and +5.673 ppm respectively. Scores (`latest.log`), [protocol](protocol.md).

The phase-averaged rigid model in R1023 predicts zero change under this rotation and fails the timing comparison. The preparation rotates the isolated body relative to the bond labels and then recomputes the spatial corrector, so the macroscopic environment is shared while microscopic launch strain can change. One rotation does not resolve dependence on the full counter cycle.
