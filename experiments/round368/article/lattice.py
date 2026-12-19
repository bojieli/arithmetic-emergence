from pathlib import Path
p=Path('article.md')
s=p.read_text()
i=s.index('A central concentration can recover')
j=s.index('## 20.',i)
s=s[:i]+'''**Does the microscopic lattice agree?** We evolved all five labels on a three-dimensional grid with 230 sites per side and a damped outer region. The initial packet had a root-mean-square radius of 16 sites. We measured energy within 32 sites of the center over the last three of roughly ten binding times.

With the predicted initial field, the central region held 96% of the initial energy on average. With no initial mean field, it held 90%. Turning off the nonlinear interaction reduced the result to 5% in the prepared-field comparison. Increasing the box to 290 sites per side changed the prepared-field result by about 0.2 percentage points.

The radial approximation missed an important change. At four binding times with no initial field, 98% of the remaining signal in the original oscillation pattern was near the center. That central signal amounted to only 83% of its initial total. This diagnostic estimates wave action from displacement and velocity. It can change when the field changes the oscillation frequency or transfers energy to other patterns.

The microscopic interaction sustained a concentrated object for the observed interval. We supplied its initial density profile. Its formation from disordered waves, lifetime and response to motion remain separate tests.

'''+s[j:]
p.write_text(s)
