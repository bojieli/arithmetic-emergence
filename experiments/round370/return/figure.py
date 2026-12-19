import numpy as np
from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 520" font-family="Arial,sans-serif"><rect width="850" height="520" rx="14" fill="#f1f6f6"/>']
def txt(x,y,t,size=18,c='#14394a',align='start'):
 s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{align}">{t}</text>')
txt(28,42,'How the edge of the box changes the center',27)
txt(28,76,'Central energy as a percentage of initial energy',19)
for n in range(7):
 y=399-45*n
 txt(73,y+6,str(n*10)+'%',16,align='end')
 s.append(f'<path d="M85 {y} H795" stroke="#c2d6d7"/>')
for i in range(7):txt(85+710*i/6,424,i*100,16,align='middle')
for f,x,c,l in [('pinned_290',30,'#bd4528','290, fixed edge'),('period_720',265,'#16364b','720, periodic'),('radial_290',485,'#0b9984','290, outgoing spherical wave')]:
 a=np.loadtxt(f+'.txt')[:301];u=a[:,21]/a[0,11]
 print(f,u.max())
 coords=' '.join(f'{85+710*t/600:.2f},{399-450*p:.2f}' for t,p in zip(a[:,0],u))
 style='stroke-dasharray="8 6"' if x==485 else ''
 s.append(f'<polyline points="{coords}" fill="none" stroke="{c}" stroke-width="{5 if x==265 else 3}" {style}/>')
 s.append(f'<path d="M{x} 105 h30" stroke="{c}" stroke-width="4" {style}/>')
 txt(x+40,111,l,17,c)
txt(435,455,'Time in lattice units',18,align='middle')
txt(28,490,'All three runs start with the same hollow shell. The two close curves overlap.',18)
Path('boundary.svg').write_text(''.join(s)+'</svg>')
