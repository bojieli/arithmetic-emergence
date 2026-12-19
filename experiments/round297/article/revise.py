from pathlib import Path
import re
s=Path('../../round285/article/article.md').read_text()
s=re.sub(r'^## (\d+)\.',lambda x:'## '+str(int(x[1])+2 if int(x[1])>=6 else int(x[1]))+'.',s,flags=re.M)
s=s.replace('## 8. Can a receiver',Path('sections.md').read_text()+'\n## 8. Can a receiver')
s=s.replace('The previous test required a global average and repeated launches.', 'Both arithmetic experiments used global averages.')
s=re.sub(r'^\*\*TL;DR\*\* .*','**TL;DR** A simulated field can multiply two inputs and reveal the arithmetic of its connections, but the model still assumes a spatial network and a clock and has yet to produce universal gravity.',s,flags=re.M)
s=s.replace('One sender knows a','For the following three experiments we use the original link differences, γ = 0.032, U(S) = ε⁴S⁶/6 and the interaction denominator √(1+S²). We specify the applied coefficients directly.\n\nOne sender knows a')
s=s.replace('In localized numerical collisions an improved formula reduced the long-wave energy discrepancy roughly 12,900-fold. At the short-wave resonance it left almost the entire discrepancy. Approximate energy conservation at long wavelengths can coexist with this microscopic failure.', '''**How long must we watch?** On one deliberately tuned ring, a separate fourth-order calculation predicted a delayed energy response from three waves. After 1,642,863 periods the measured response reached 100.76% of a control launched with the extra harmonics already present. The response was only 1.79 billionths of the initial free energy. A long delay can conceal a real effect even when its absolute size remains tiny.''')
s=s.replace('A field can calculate products of independent inputs.','A field can calculate products of independent inputs when the senders can prepare microscopic patterns. With uniform spatial preparation, the field instead reveals the product of a probe frequency and a property of the graph, up to sign.')
s=s.replace('section 17 with','section 19 with').replace('average in section 21','average in section 23').replace('We specify the applied coefficients directly.', 'The long links span m steps in the phase scans, where m is the counter size.')
Path('article.md').write_text(s)
