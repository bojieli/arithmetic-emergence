# Dipole growth is sensitive to the radial grid

Review of sections 6 and 11 after 432 of 432 batches. The 96 directions at each angular degree were repeated at three discretizations and in vacuum. The largest free squared-norm deviation was 8.34 × 10⁻⁶. On the fine spatial grid 11 dipoles crossed a gain of two by time 1200, 65 by 4800, and 64 were still above two at the end. The largest measured dipole gain on any grid was 11.27. Across all meshes, neither degree two nor degree three exceeded 1.027.

Halving the time step at spacing one changed dipole peaks by at most .024%. Halving the spacing at fixed step changed 86 of 96 peaks by over 5%, with seven new crossings of two. The largest relative difference was 20.64% using the finer result as denominator. The median fine-grid peak occurred at 4608. The time window and spatial grid both matter.

A small translation adds a dipole proportional to the radial derivative. A moving center can therefore produce growth in a detector fixed to the original origin. The [projection check](../../round1282/translation/report.md), now compared against 76,992 original values with zero mismatch, and the [momentum intervention](../../round1283/momentum/report.md) support this explanation for part of the response in 32 directions. They do not prove stability in all 96. [R1284](../../round1284/transverse/protocol.md) tests directions orthogonal to any such translation. The article's other long-lived preparation is a distinct system.

[Protocol](protocol.md) · Full results (`snapshot.txt`) · Paired refinement (`paired.txt`) · Per-run table (`summary.csv`)
