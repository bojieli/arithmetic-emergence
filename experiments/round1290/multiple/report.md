# Inferring the graph and testing whether one speed fits every channel

On the full native arithmetic graph, the observer was given the form of the force and its normalization. Each inference used one trajectory of signed positions at three nearby radii. The decoder was given no speed table and fitted one spatial coefficient per channel. The common-speed cases used different coefficients across seeds. The heterogeneous cases assigned five coefficients to 25 channels each.

All 48 clean cases and all 48 at independent uniform position error bounded by 10⁻⁶ recovered the 250 edges, selected the correct class and estimated every speed to within 1%. The largest relative speed error at that noise level was .0716%. At 10⁻⁵ there were 36 successes and 12 abstentions, all in the common-speed family. There were no accepted failures. Three meshes reuse the same eight preparations.

The two raw clock readings remained usable in all 24 heterogeneous runs and 21 of 24 shared-speed runs. The exception was seed 20 at squared speed .72 on all three meshes. Its phase reversed on at least one interval. Inferring the graph does not require that both clocks keep working. Seed and common speed were coupled in the design, preventing attribution from this observation alone.

## Article review

Section 4's heterogeneous medium varies stiffness along space as well as between fields. Here the coefficient of each field is spatially constant. This measures identifiability of the wave equation. A shared limiting speed for rapidly oscillating media is a different question. In Section 7 the launch conditions matter. With a single B, rescaling lengths by the speed ratio compensates the speed exactly in the continuum. The [next test](../../round1291/width/protocol.md) varies each speed at fixed seed and tests the corresponding width change.

[Design](protocol.md) · Results (`snapshot.txt`) · Per-case errors (`summary.csv`)
