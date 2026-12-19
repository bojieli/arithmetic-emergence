from pathlib import Path
p=Path('article.md')
s=p.read_text()
a=s.index('These solutions assume a slowly varying packet');b=s.index('## 20.',a)
s=s[:a]+'''**Can the packet lose its energy to other waves?** The binding calculation assumes the packet keeps approximately the same wave action. For a nearly monochromatic wave this is its energy divided by its frequency. One way the assumption can fail is for two waves to combine into another at their summed frequency.

Here the counter arithmetic constrains the physics directly. Label patterns have indices from zero to four. Combining two patterns adds their indices modulo five. Two waves with index one can therefore feed index two. The receiving wave must also have the right frequency and momentum for sustained resonant transfer.

In the seven-term rule we proved that two lowest-band waves with index one and momenta below 0.069 radians per site cannot meet those conditions. At higher momentum we found an allowed conversion. Direct nonlinear evolution reproduced its complex amplitude to within 0.15% in a refined test.

This explains why one energy-loss mechanism is unavailable near rest. A localized object contains a range of momenta and can also lose energy through other interactions. Its lifetime under the microscopic rule remains an open question.

'''+s[b:]
p.write_text(s)
