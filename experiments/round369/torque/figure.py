from pathlib import Path
import numpy as np,re
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 535" font-family="Arial,sans-serif"><rect width="850" height="535" rx="16" fill="#eff6f5"/>']
def text(x,y,t,s=18,c='#15364b',a='start'):
 o.append(f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}">{t}</text>')
text(32,42,'When does an approximate conservation law appear?',26)
text(32,75,'Rate of change of the weighted rotation quantity, relative to its first value',18)
for i in range(7):
 y=107+i*44
 text(93,y+6,'1' if not i else '10⁻'+'¹²³⁴⁵⁶'[i-1],16,a='end')
 o.append(f'<path d="M105 {y} H585" stroke="#cadada"/>')
for i,a in enumerate([.08,.04,.02,.01,.005]):text(105+120*i,401,str(a),17,a='middle')
s=Path('control.txt').read_text()
for key,label,col in [('base','Equal rules for all labels','#00695c'),('broken','Label-dependent rules','#b94822')]:
 v=np.fromstring(re.search(key+r' \[([^\]]+)',s).group(1),sep=' ')
 assert len(v)==5
 y=107-44*np.log10(v/v[0])
 coords=' '.join(f'{105+i*120},{b}' for i,b in enumerate(y))
 o.append(f'<polyline points="{coords}" stroke="{col}" stroke-width="3.5" fill="none"/>')
 for i,b in enumerate(y):o.append(f'<circle cx="{105+i*120}" cy="{b}" r="5" fill="{col}"/>')
 text(600,y[-1]-4,label,18,col)
 text(600,y[-1]+21,'≈ '+str(round(v[-2]/v[-1]))+'× reduction',17,col)
text(345,432,'Wave amplitude',18,a='middle')
text(32,477,'Every step to the right halves the amplitude. The reduction factors refer to the',18)
text(32,505,'last step. Each curve uses the median absolute rate across ten initial patterns.',18)
Path('torque.svg').write_text(''.join(o)+'</svg>')
