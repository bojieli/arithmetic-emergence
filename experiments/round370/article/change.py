from pathlib import Path
p=Path('article.md')
s=p.read_text()
i=s.index('All four trials failed the original test.');j=s.index('## 23.',i)
s=s[:i]+'''All four trials failed the original test. In one trial the center briefly held 52% of the energy but fell to 4% during the same interval. Some conclusions changed when we enlarged the box. A field traveling outward could disturb the center again after reaching the edge.

**How large was the error?** We repeated that trial on a periodic grid with 720 sites on each side. We used an interval short enough that a wave traveling at the vacuum speed from a neighboring copy could not reach the center. We then changed the smaller box to let the average spherical wave continue outward. The smaller simulation used only its own field measurements.

![](art/boundary.svg)

On the 290-site grid this reduced the root-mean-square error in the central energy fraction from 12.45 percentage points to 0.17. In the later interval used to score persistence, grids with 290 to 500 sites per side gave central fractions averaging 17–18%, below our 20% criterion. The larger reference run ended before that later interval.

## 23. Does a moving object keep relativistic time?

We gave a prepared packet a spatial phase gradient. Its motion and shape then evolved freely. We measured its position from the center of the first oscillation pattern and read its phase through a window following that center. Each preparation had its own stationary control. In units where long waves travel at speed one, the prediction for uniform motion is

    moving rate / resting rate = √(1−v²).

All ten moving packets remained concentrated over roughly two binding times. Only four matched the predicted rate within 1%. In one run the packet traveled 62 sites and retained 96% of its initial first-pattern signal in a moving ball. Its speed in the second half was 0.234. The predicted rate ratio was 0.972 and the measured ratio was 0.934. Enlarging the grid changed the ratio by less than 0.0002.

With the nonlinear interaction disabled, six moving waves passed the rate test and all six spread out. A phase can follow the expected timing law even when there is no lasting object to carry it.

The localized packets also changed shape and speed. The discrepancy shows that speed alone failed to predict this clock reading under these launch conditions. Establishing universal proper time requires clocks with different internal states following comparable trajectories.

'''+s[j:].replace('## 23. Does the universe compute?', '## 24. Does the universe compute?')
s=s.replace('The seven-term model now connects the counter, the weak conservation law and finite-time localization.', 'The seven-term model connects the counter, the approximate conservation law and finite-time localization of moving objects.')
p.write_text(s)
