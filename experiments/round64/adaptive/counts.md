# Results of the energy-based reset

Each time column counts correct readouts from four inputs. The old-only rows score the old answer. The joint score includes the projected intensity and blank gates and excludes overlapping detector positions. Blank phase scores ignore spatial gates.

## Launch parameter 0.35

| New b | Mask | +36 | +42 | +48 | +60 | Joint | Blank /16 |
|---|---|---:|---:|---:|---:|---|---:|
| −1 | untouched | 2 | 0 | 0 | 2 | 2/16 | 6 |
| −1 | energy5 | 2 | 2 | 4 | 4 | 8/16 | 6 |
| −1 | energy10 | 4 | 4 | 4 | 4 | 8/16 | 2 |
| −1 | translated5 | 2 | 0 | 0 | 2 | 2/16 | 6 |
| −1 | translated10 | 2 | 0 | 0 | 2 | 2/16 | 6 |
| −1 | solitary | 4 | 4 | 4 | 4 | 10/16 | 16 |
| 2 | untouched | 4 | 2 | 0 | 2 | 2/16 | 2 |
| 2 | energy5 | 4 | 4 | 4 | 4 | 8/16 | 2 |
| 2 | energy10 | 4 | 4 | 4 | 4 | 8/16 | 0 |
| 2 | translated5 | 4 | 2 | 0 | 2 | 2/16 | 2 |
| 2 | translated10 | 4 | 2 | 0 | 2 | 2/16 | 2 |
| 2 | solitary | 4 | 4 | 4 | 4 | 10/16 | 16 |
| old only | untouched | 4 | 4 | 4 | 4 | 10/16 | 16 |
| old only | energy5 | 4 | 4 | 4 | 4 | 0/16 | 16 |
| old only | energy10 | 4 | 4 | 4 | 4 | 0/16 | 16 |

### Scope and cost of the intervention

The energy terms are means over the four old inputs and all five phase settings. Weight and adjustment outside the packet are fractions of their respective totals across those cases. A dash indicates a zero denominator. The geometrical reference region has radius R+1.

| Background | Mask | Weight | Outside weight | Outside adjustment | Mean ΔE | Mean Σ abs(ΔEᵢ) | Squared change |
|---|---|---:|---:|---:|---:|---:|---:|
| carrier | energy5 | 76067.55 | 0.3239% | 0.0016% | -83.7 | 2450 | 56.133 |
| carrier | energy10 | 532143.11 | 0.9746% | 0.1106% | -103.35 | 2866.8 | 76.173 |
| carrier | translated5 | 76067.55 | 100.0000% | 100.0000% | -0.094675 | 0.20742 | 0.038055 |
| carrier | translated10 | 532143.11 | 99.9777% | 97.2535% | -0.44469 | 3.5242 | 0.10637 |
| blank | energy5 | 0.00 | – | – | 0 | 0 | 0 |
| blank | energy10 | 120584.57 | 88.5821% | 95.1018% | -66.544 | 86.28 | 23.313 |
| blank | translated5 | 0.00 | – | – | 0 | 0 | 0 |
| blank | translated10 | 120584.57 | 100.0000% | 100.0000% | -2.4617e-05 | 3.3919e-05 | 7.5504e-06 |

## Launch parameter 0.27

| New b | Mask | +36 | +42 | +48 | +60 | Joint | Blank /16 |
|---|---|---:|---:|---:|---:|---|---:|
| −1 | untouched | 0 | 0 | 4 | 0 | 4/12 | 6 |
| −1 | energy5 | 4 | 4 | 4 | 4 | 12/12 | 6 |
| −1 | energy10 | 4 | 4 | 4 | 4 | 12/12 | 6 |
| −1 | translated5 | 0 | 0 | 4 | 0 | 4/12 | 6 |
| −1 | translated10 | 0 | 0 | 4 | 0 | 4/12 | 6 |
| −1 | solitary | 4 | 4 | 4 | 4 | 12/12 | 14 |
| 2 | untouched | 0 | 0 | 4 | 2 | 6/12 | 2 |
| 2 | energy5 | 4 | 4 | 4 | 4 | 12/12 | 2 |
| 2 | energy10 | 4 | 4 | 4 | 4 | 12/12 | 2 |
| 2 | translated5 | 0 | 0 | 4 | 2 | 6/12 | 2 |
| 2 | translated10 | 0 | 0 | 4 | 2 | 6/12 | 2 |
| 2 | solitary | 4 | 4 | 4 | 4 | 12/12 | 14 |
| old only | untouched | 4 | 4 | 4 | 4 | 6/12 | 16 |
| old only | energy5 | 4 | 4 | 4 | 4 | 0/12 | 16 |
| old only | energy10 | 4 | 4 | 4 | 4 | 0/12 | 16 |

### Scope and cost of the intervention

The energy terms are means over the four old inputs and all five phase settings. Weight and adjustment outside the packet are fractions of their respective totals across those cases. A dash indicates a zero denominator. The geometrical reference region has radius R+1.

| Background | Mask | Weight | Outside weight | Outside adjustment | Mean ΔE | Mean Σ abs(ΔEᵢ) | Squared change |
|---|---|---:|---:|---:|---:|---:|---:|
| carrier | energy5 | 76521.75 | 0.2419% | 0.0007% | -101.99 | 2977.2 | 84.856 |
| carrier | energy10 | 560305.35 | 0.2180% | 0.0000% | -114.43 | 3352.5 | 100.78 |
| carrier | translated5 | 76521.75 | 100.0000% | 100.0000% | -0.0080471 | 0.022807 | 0.0033387 |
| carrier | translated10 | 560305.35 | 100.0000% | 100.0000% | -0.019594 | 0.055863 | 0.0096066 |
| blank | energy5 | 0.00 | – | – | 0 | 0 | 0 |
| blank | energy10 | 120586.14 | 61.1988% | 57.9625% | -66.544 | 86.279 | 23.313 |
| blank | translated5 | 0.00 | – | – | 0 | 0 | 0 |
| blank | translated10 | 120586.14 | 100.0000% | 100.0000% | -2.5825e-05 | 3.5774e-05 | 7.9823e-06 |
