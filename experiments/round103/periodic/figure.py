from pathlib import Path
import json
D=Path('packet5.txt').read_text().splitlines()
a=[list(map(float,l.split())) for l in D if l.startswith('5 ')]
p=[list(map(float,l.split()[2:])) for l in D if l.startswith('momentum ')]
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 914" width="1400" height="914">','<rect width="1400" height="914" fill="#faf9f5"/>']
ink='#132c43';teal='#017268';salmon='#c04426';gray='#617588'
def label(x,y,t,size=22,c=ink,weight=400,a='start'):
 v.append(f'<text font-family="Helvetica Neue, Helvetica, Arial, sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{t}</text>')
def line(x,y,x1,y1,c,w=1):
 v.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{c}" stroke-width="{w}"/>')
def curve(x,vals,c,w=3):
 d=' '.join(('M' if not j else 'L')+f'{x+530*j/1808:.2f},{583-330*a:.2f}' for j,a in enumerate(vals))
 v.append(f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>')
label(55,64,'The moving wave changes which modes carry its momentum',40,ink,700)
label(55,108,'At each site the five counter values decompose into a mean and two oscillating components.',25)
label(55,150,'Amplitude 70   •   14,464 ticks   •   500 × 500 × 1,000 spatial sites   •   Periodic boundaries without damping',21,gray)
for x,title,unit in [(100,'Contrast across the counters','Squared amplitude relative to initial total contrast'),(790,'Axial momentum by component','Signed momentum relative to initial total momentum')]:
 label(x,210,title,25,ink,700)
 label(x,238,unit,20,gray)
 for j in range(5):
  y=583-330*j/4
  line(x,y,x+530,y,'#c8d1d9')
  label(x-12,y+6,str(j*25)+'%',19,gray,400,'end')
  label(x+530*j/4,616,str(round(j*723.2)),19,gray,400,'middle')
 label(x+265,650,'Elapsed model time',21,gray,400,'middle')
curve(100,[x[20]/a[0][16] for x in a],teal,4)
curve(100,[(x[16]-x[20])/a[0][16] for x in a],salmon,4)
curve(790,[x[2]/p[0][0] for x in p],teal,4)
curve(790,[(x[0]-x[1]-x[2])/p[0][0] for x in p],salmon,4)
curve(790,[x[1]/p[0][0] for x in p],ink,4)
label(216,324,'First harmonic',21,teal,600)
label(217,553,'Second harmonic',21,salmon,600)
label(1080,312,'First harmonic',21,teal,600)
label(901,466,'Counter mean',21,ink,600)
label(1030,551,'Second harmonic',21,salmon,600)
line(55,684,1345,684,'#aabac4')
label(55,731,'At the end, the counter mean carries 45.1% of the initial axial momentum.',29,ink,700)
label(55,774,'Of this signed contribution, 98.2% lies outside the moving core. The counter mean drops out of the contrast measure.',21,gray)
label(55,818,'The momentum calculation uses centered differences between neighboring sites. Its total changes by 0.085%.',21,gray)
label(55,861,'This finite simulation does not establish exact momentum conservation or the long-term stability of a particle.',21,gray)
Path('momentum.svg').write_text('\n'.join(v+['</svg>'])+'\n')
