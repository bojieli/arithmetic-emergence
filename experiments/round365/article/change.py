from pathlib import Path
p=Path('article.md')
s=p.read_text()
a=s.index('**TL;DR**');b=s.index('## 1.',a)
s=s[:a]+'''**TL;DR** A single rule can produce modular multiplication and an approximately inverse-square field, yet even fixing the arithmetic, the free waves and a common speed limit leaves the direction of light-like bending undetermined.

'''+s[b:]
a=s.index('The shared rule scales both frequencies')
b=s.index('## 20.',a)
s=s[:a]+'''The simplest shared rule scales both frequencies equally, so β/α = 1. General relativity gives 4GM/(bc²). Recovering that angle requires β/α = 2. Can we predict this ratio without using bending data?

**Can a common speed limit select the interaction?** We required that in each uniform background no small wave packet travel faster than the long waves there. We also required the leading wavelength-dependent correction to the long-wave speed to vanish. The original three-term rule failed the speed test. Its fastest packets traveled about 1.50 times as fast as the long waves.

Adjusting the strength of the three-term interaction to meet both requirements forced β/α = 1 within that restricted family. The result depended on which links we allowed. Adding one positive energy term involving the second difference across five-step links let the ratio vary again.

We then tested a seven-term family with the same arithmetic and identical free waves at zero background. Every member satisfied both propagation requirements, including the test for matter-like waves. The resting clocks had identical first-order responses. The long-wave speed could increase, decrease or stay fixed as the background changed. We verified those responses from the energy of the lattice. The corresponding inward, outward or absent bending follows from the ray calculation above.

The speed bound restricts how fast waves can travel in each uniform environment. Bending depends on how that speed changes between environments. A theory of gravity needs to predict that change.

'''+s[b:]
p.write_text(s)
