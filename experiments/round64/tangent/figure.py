from pathlib import Path
import math,json
cases=json.loads(Path('results.json').read_text())
assert len(cases)==18
items=['<svg xmlns="http://www.w3.org/2000/svg" width="1260" height="820" viewBox="0 0 1260 820"><rect width="1260" height="820" fill="#fcfbf5"/>']
def label(x,y,s,size=18,color='#142c36',anchor='start',weight=400):
 items.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" font-family="Helvetica,Arial,sans-serif">{s}</text>')
def line(x,y,a,b,c,w=1):
 items.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 items.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
def header(x,s):
 label(x,132,s,21,weight=600)
teal='#017969'
orange='#c04c20'
label(36,48,"Predicting the internal phase of a moving wave",35,weight=700)
dot(42,83,teal);label(60,89,"Full spatial perturbation model",20)
dot(397,83,orange);label(415,89,"Scalar model based on speed and a stationary oscillator",20)
header(36,"Speed")
header(128,"Axis")
header(200,"Write")
header(311,"Largest phase error in radians")
header(790,"Largest local rate error in percent")
for j,left in enumerate([311,790]):
 ticks=[.001,.01,.1,1] if not j else [.001,.01,.1,1,10]
 xmin=-3
 width=410
 def x(v):return left+width*(math.log10(v)-xmin)/(len(ticks)-1)
 for t in ticks:
  label(x(t),162,f'{t:g}',16,anchor='middle')
  line(x(t),175,x(t),700,'#e3e1d7')
 cutoff=x(.2 if not j else .1)
 line(cutoff,175,cutoff,700,'#3f5057',2)
 for i,p in enumerate(cases):
  y=188+29*i
  if not j:
   if i%6==0:
    label(36,y+6,str(p['s']/100),19,weight=700)
    if i:line(36,y-15,1200,y-15,'#cbcfc6')
   label(128,y+6,['W','X','Diag'][p['d']],17)
   label(210,y+6,p['age']//5,17)
  vals=[max(r[m]['full']['peak'] if j==0 else 100*r[m]['tag']['local'] for r in p['records']) for m in ['spatial','scalar']]
  assert all(ticks[0]<=t<=ticks[-1] for t in vals)
  u,v=map(x,vals)
  line(u,y,v,y,'#9ca9aa',2)
  dot(u,y,teal);dot(v,y,orange)
label(36,738,'Each row shows the worst error over four written phases. The vertical lines mark 0.20 rad and 0.1%.',19)
label(36,770,'Rates use every sliding 20-unit window. Both scales are logarithmic. The spatial model requires the initial field,',19)
label(36,795,'a known writing procedure and a three-dimensional simulation of the neutral wave and its perturbation.',19)
Path('forecast.svg').write_text('\n'.join(items+['</svg>'])+'\n')
