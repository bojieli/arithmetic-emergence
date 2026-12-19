# Aligned 3D dispersion

The map slots now agree with the static axes. All nine maps pass primitive-step checks (`verified.log`) along the actual CUDA bond directions, excluding periodic seams. The same maps and initial conditions were used as in R733. All 36 measurements (`results.log`) meet the original criteria.

| N | Speed range | Largest species gap | RMS from .88941 |
|---|---|---|---|
| 64 | .889957–.890601 | .000247 | .000842 |
| 128 | .889703–.889939 | .000165 | .000411 |
| 192 | .889683–.889806 | .0000861 | .000346 |

Correcting the axes reduces the finest RMS offset from .000418 to .000346. The remaining offset is consistent in sign with the [larger static estimate](../../round737/static/report.md) .88968 plus finite propagation corrections. That estimate is a subsequent diagnostic. The paired gap at N192 is larger than in the crossed R733 run. Two modes, three samples and two wave vectors cannot demonstrate all-mode isotropy. A common low-frequency dispersion coefficient need not bound every signal speed.
