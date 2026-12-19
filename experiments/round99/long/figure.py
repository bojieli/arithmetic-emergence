import json,math
from pathlib import Path
def data(i):
 return [list(map(float,l.split())) for l in Path(f'packet{i}.txt').read_text().splitlines() if l.startswith(f'{i} ')]
s,w,b=data(1),data(0),data(2)
def action(d):return [x[25]/d[0][24] for x in d]
def contrast(d):return [(x[16]-x[20])/d[0][16] for x in d]
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 908" width="1400" height="908">','<rect width="1400" height="908" fill="#faf9f5"/>']
ink='#132c43';teal='#017268';salmon='#c04426';gray='#617588'
def label(x,y,t,size=22,c=ink,weight=400,a='start'):
 v.append(f'<text font-family="Helvetica Neue, Helvetica, Arial, sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{t}</text>')
def line(x,y,x1,y1,c,w=1):
 v.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{c}" stroke-width="{w}"/>')
def curve(x,vals,scale,c,w=3):
 d=' '.join(('M' if not j else 'L')+f'{x+530*j/1808:.2f},{580-330*a/scale:.2f}' for j,a in enumerate(vals))
 v.append(f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>')
label(55,66,'A persistent center can change its internal oscillation',42,ink,700)
label(56,112,'The first harmonic weakens as the second harmonic grows. Both are measured across the five counter states.',24)
label(56,151,'14,464 ticks   •   500 × 500 × 1,000 spatial sites   •   Damping outside the observed core',21,gray)
for x,name,scale in [(100,'First harmonic inside the moving core',1),(790,'Second harmonic in the full domain',.2)]:
 label(x,210,name,26,ink,700)
 label(x,240,'Action relative to initial total action' if x==100 else 'Contrast relative to initial total contrast',20,gray)
 v.append(f'<rect x="{x+397.5}" y="250" width="132.5" height="330" fill="#ebe5d6"/>')
 for j in range(5):
  y=580-330*j/4
  line(x,y,x+530,y,'#c8d1d9')
  label(x-12,y+6,str(round(scale*100*j/4))+'%',19,gray,400,'end')
  label(x+530*j/4,612,str(round(j*723.2)),19,gray,400,'middle')
 label(x+265,647,'Elapsed model time',21,gray,400,'middle')
curve(100,action(w),1,gray)
curve(100,action(s),1,teal,4)
curve(790,contrast(w),.2,gray)
curve(790,contrast(s),.2,salmon,4)
label(139,508,'Weak control',21,gray,600)
label(255,365,'Strong packet',21,teal,600)
label(926,548,'Strong packet',21,salmon,600)
label(835,443,'The shaded interval is',20,gray)
label(835,470,'the final quarter.',20,gray)
label(1080,307,'16.45% at the end',21,salmon,600)
line(56,691,1344,691,'#aabac4')
q=json.loads(Path('results.json').read_text())['runs']['1']['core']['quarter'][-1]
frac=-q['source']/(q['net']-q['source'])
label(55,737,f'Nonlinear changes account for {frac*100:.1f}% of the late decrease in core action.',29,ink,700)
label(55,783,'Net transport across the moving boundary accounts for the rest. The balance concerns signed first-harmonic action.',22,gray)
label(55,824,'The two graphs use different quantities and scales. They do not establish a conserved transfer of energy.',22,gray)
label(55,864,'The weak wave passes the clearance test. The damping layer can still affect the strong wave.',22,gray)
Path('conversion.svg').write_text('\n'.join(v+['</svg>'])+'\n')
