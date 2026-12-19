# Directed edits beat the random proposal control on six of eight paths

All 32 runs completed. At 40–200, median absolute error from the predicted clock rate decreases from .000965 to .000494 and median R40 projected retention rises from .9374 to .9584. Six pairs improve timing and all eight improve retention. The six joint improvements pass the [stated criterion](protocol.md). The count holds at 60–180.

The initial-state comparison (`baseline.log`) gives a more conservative view. Relative to the untouched starting paths, directed switches improve both measures on five of eight paths. Undirected requests improve both on zero. The initial medians were .000717 and .9480. Thus part of the paired advantage comes from damage done by the control. Storage and coordinated edits are supplied during preparation and the paths are frozen during motion. Full scores (`latest.log`).
