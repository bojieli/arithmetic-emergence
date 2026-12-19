import json
from xml.etree import ElementTree
from pathlib import Path
obs=json.load(open('summary.json'));pred=json.load(open('targets.json'))
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 580" width="1200" height="580"><rect fill="#fafaf8" width="100%" height="100%"/><g font-family="Arial, sans-serif" fill="#172836">']
def txt(x,y,s,h=19,anchor='start',bold='normal'):
 svg.append(f'<text x="{x}" y="{y}" font-size="{h}" text-anchor="{anchor}" font-weight="{bold}">{s}</text>')
def line(x,y,a,b,c='#d5d6d8',w=1):
 svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
txt(48,53,'The launch spectrum predicts the changing scalar source strength',30,bold='bold')
txt(48,99,'Total projected force relative to the zero-momentum estimate',20)
line(718,93,757,93,'#145d76',3);txt(772,99,'Prediction')
for j in range(3):svg.append(f'<circle cx="{920+18*j}" cy="93" r="4" fill="#c2461d"/>')
txt(970,99,'Measurement')
for j,key in enumerate(('main','fine')):
 l=113+568*j
 txt(l,167,('Spacing 0.2','Spacing 0.1')[j],23,bold='bold')
 q=obs[key]['observed'];p=pred[str(j+1)]['taper'][:len(q)]
 y0=.94
 X=lambda t:l+438*t/56
 Y=lambda q:460-(q-y0)*4040
 for v in [.94,.95,.96,.97,.98,.99,1.0]:
  line(X(0),Y(v),X(56),Y(v))
  txt(l-10,Y(v)+6,f'{v:.2f}',17,'end')
 for t in (0,8,16,24,32,40,48,56):txt(X(t),491,t,17,'middle')
 last=None
 for i,v in enumerate(p):
  u=X((i*.8+.3)/(j+1));w=Y(v)
  if last:line(last[0],last[1],u,w,'#145d76',2)
  last=(u,w)
 for i,v in enumerate(q):
  u=X((i*.8+.3)/(j+1));w=Y(v)
  svg.append(f'<circle cx="{u}" cy="{w}" r="{2.8 if j==0 else 2.1}" fill="#c2461d"/>')
txt(600,548,'Time since source launch. Each sample combines four consecutive updates.',20,'middle')
svg.append('</g></svg>')
out='\n'.join(svg)
ElementTree.fromstring(out)
Path('emission.svg').write_text(out)
