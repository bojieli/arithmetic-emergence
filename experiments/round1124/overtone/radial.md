# Independent numerical reference

After recording the main R1124 protocol and before inspecting GPU outputs, the radial CPU solver integrated the five coupled original fields at zero speed using the same launch and range 4800. The detector is at r=10 with the odd-origin reduced-field stencil, which has a different spatial truncation error from the cylindrical stencil. The initial radius is W=140/(1+√5)=70/φ.

The results in radial.log are measurements, not predictions. The earlier working note incorrectly described them as predictions even though the CPU data were already inspected. The initial local script used a width half as large in the chirality normalization only. The corrected normalization uses the same W as the simulation. The read count is unchanged. The graph evolution is confined to the five-label sector but generates the other graph harmonic through nonlinear mixing. The radial launch has k=2 and its harmonics can feed k=1. Use the recorded GPU outcomes for the actual moving-clock test.

The h=.5 repeat estimates the effect of radial truncation error. Comparing the stationary CPU signal with a moving cylinder is an interim diagnostic pending a matched cylinder. A complete same-stencil test compares the moving and rest cylindrical records.
