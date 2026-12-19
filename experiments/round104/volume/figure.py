from pathlib import Path
import json
z=json.loads(Path('results.json').read_text())
data=[z['baseline']]+list(z['tests'].values())
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 856" width="1400" height="856">','<rect width="1400" height="856" fill="#faf9f5"/>']
ink='#132c43';gray='#617588'
colors=[ink,'#bd4627','#13745f','#7447a5']
def label(x,y,t,size=22,c=ink,weight=400,a='start'):
 v.append(f'<text font-family="Helvetica Neue, Helvetica, Arial, sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{t}</text>')
def line(x,y,x1,y1,c,w=1):
 v.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{c}" stroke-width="{w}"/>')
def curve(x,vals,scale,c):
 d=' '.join(('M' if not j else 'L')+f'{x+525*j/16:.2f},{551-290*a/scale:.2f}' for j,a in enumerate(vals))
 v.append(f'<path fill="none" stroke="{c}" stroke-width="3.5" d="{d}"/>')
 for j,a in enumerate(vals):
  if j%2==0:v.append(f'<circle cx="{x+525*j/16:.2f}" cy="{551-290*a/scale:.2f}" r="4" fill="{c}"/>')
label(55,65,'Does a larger box change how the wave evolves?',42,ink,700)
label(55,110,'The launch, microscopic rule and observation time are identical. Only the size of the periodic grid changes.',24)
for i,x in enumerate(data):
 m,n=x['volume']
 left=80+328*i
 line(left,161,left+38,161,colors[i],5)
 label(left+48,169,f'{m} × {m} × {n}',23,colors[i],600)
for x,title,unit,scale,key in [(100,'First harmonic inside the core','Action relative to initial total first-harmonic action',1,'core'),(790,'Second harmonic in the whole box','Contrast relative to initial total contrast',.25,'second')]:
 label(x,215,title,25,ink,700)
 label(x,244,unit,20,gray)
 n=4 if scale==1 else 5
 for j in range(n+1):
  y=551-290*j/n
  line(x,y,x+525,y,'#c8d1d9')
  label(x-12,y+6,str(round(j*100*scale/n))+'%',18,gray,400,'end')
 for j in range(5):label(x+525*j/4,584,str(round(j*723.2)),19,gray,400,'middle')
 label(x+262,623,'Elapsed model time',21,gray,400,'middle')
 for i,r in enumerate(data):curve(x,[w[key] for w in r['series']],scale,colors[i])
line(55,659,1345,659,'#aabac4')
label(55,709,'Extending only the axial dimension reduces final core action from 39.7% to 19.3%.',28,ink,700)
label(55,753,'The change appears late. Through time 180.8 the two central amplitudes differ by less than 0.01% of launch.',22,gray)
label(55,796,'The two plots use different measures. These finite boxes do not determine behavior in an infinite volume.',22,gray)
Path('volume.svg').write_text('\n'.join(v+['</svg>'])+'\n')
