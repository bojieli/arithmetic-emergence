from pathlib import Path
p=Path('article.md')
s=p.read_text()
a=s.index('This explains why one energy-loss mechanism');b=s.index('## 20.',a)
s=s[:a]+'''How much of an actual packet falls under this protection? For the stationary shape with a root-mean-square radius of 20 lattice spacings, 45% of the wave action lies outside the range covered by the proof. At radius 80 the fraction falls to 0.0034%. Being outside that range does not imply decay.

**Does a packet stay together when the field has to build up?** We returned to the radial approximation, which conserves total wave action by construction. Starting with the stationary density and zero field, the packet retained over 98% of its action within twice the initial radius after four binding times. Without the interaction the fraction fell to 7.4%. We define one binding time as the initial stationary packet’s wave action divided by its binding energy.

We then used a Gaussian density and gave it outward motion. In one run the outward motion doubled the initial kinetic energy. The central fraction fell to 24% at four binding times and recovered to 62% at sixteen. Doubling the extra energy left only 1% in the center at sixteen.

![](art/retention.svg)

A central concentration can recover while some material continues to escape. To establish stable matter we need both a persistent core and a test of the assumed conservation of wave action under the microscopic rule.

'''+s[b:]
p.write_text(s)
