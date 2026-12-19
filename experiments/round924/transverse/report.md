# Transverse refinement preserves the source intervention

All six records reached 720. With transverse spacing reduced from 2 to 1 at fixed axial .04 and time step .02, the largest change across both masks, windows and all four detectors is .00203 ppm, below the frozen .5 ppm limit. The finer records use the matched R892 isolated phase, with the unmodified −10 control subtracted before comparing receivers.

| Mask | Window | Coarse M−W change | Fine M−W change |
|---|---|---:|---:|
|48|480–720|5.5295|5.5285|
|48|600–720|8.4033|8.4012|
|80|480–720|7.6221|7.6213|
|80|600–720|12.0937|12.0927|

All entries are ppm at R36. Full comparisons (`latest.log`) and [protocol](protocol.md). This tests numerical sensitivity of the difference induced by the intervention. It cannot bound the absolute rate error or establish that the modified dynamics conserve energy.
