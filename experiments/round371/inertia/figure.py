from pathlib import Path
import numpy as np
a=np.array([list(map(float,l.split())) for l in Path('scores.txt').read_text().splitlines() if l[0].isdigit()])
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 535" font-family="Arial,sans-serif"><rect width="850" height="535" rx="16" fill="#f0f6f5"/>']
def txt(x,y,t,size=18,c='#14394a',align='start'):
 s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{align}">{t}</text>')
txt(30,43,'Changing the interaction reverses the timing error',26)
txt(30,77,'Extra slowdown relative to the speed prediction, divided by speed squared',18)
for y in [-.2,0,.2,.4,.6,.8,1.]:
 h=362-235*y
 txt(84,h+6,f'{y:.1f}',16,align='end')
 col='#486477' if y==0 else '#cadad9'
 s.append(f'<path d="M98 {h} H785" stroke="{col}" stroke-width="1.5"/>')
for i in range(-1,4):txt(130+156*(i+1),435,i,17,align='middle')
for R,l,c in [(16,100,'#00695e'),(20,420,'#bc471e')]:
 txt(l,110,'Initial radius '+str(R),18,c)
 for k,off in [(.06,-9),(.1,0),(.15,9)]:
  v=a[(a[:,0]==R)&(a[:,1]==k)]
  assert len(v)==5
  for row in v:
   x=130+156*(row[2]+1)+off+(-17 if R==16 else 17)
   y=362-235*row[7]
   s.append(f'<circle cx="{x}" cy="{y}" r="4.2" fill="{c}"/>')
txt(430,466,'Wave-speed response divided by resting-clock response',18,align='middle')
txt(30,502,'Dots represent three launch gradients per radius. Some packets spread substantially.',17)
Path('timing.svg').write_text(''.join(s)+'</svg>')
