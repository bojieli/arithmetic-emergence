import json
from pathlib import Path
from xml.etree import ElementTree
r=json.load(open('comparison.json'))
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1220 620" width="1220" height="620"><rect width="100%" height="100%" fill="#fafafa"/><g font-family="Arial, sans-serif" fill="#152a3b">']
def t(x,y,s,size=18,anc='start',bold='normal',color='#152a3b'):
 svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{bold}" text-anchor="{anc}">{s}</text>')
def line(x,y,a,b,w=1,c='#d9dce2'):
 svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
t(44,51,'Two lower-band probes can respond in opposite directions',32,bold='bold')
t(44,91,'Change in velocity relative to a source-free launch, in units of 10⁻⁷',21)
for i,(kind,name) in enumerate([('first','First harmonic'),('second','Second harmonic')]):
 x=763+213*i
 line(x,85,x+34,85,4,('#006e64','#ba481f')[i])
 t(x+44,91,name,18)
for j,(key,label) in enumerate([('main','Spacing 0.2'),('fine','Spacing 0.1')]):
 if key not in r['control']:continue
 obj=r['control'][key]['velocity_comparison']
 x0=100+586*j
 t(x0,152,label,24,bold='bold')
 X=lambda v:x0+219+4.38*v
 Y=lambda a:250-29*a
 for v in (-8,-6,-4,-2,0,2):
  line(x0,Y(v),x0+438,Y(v),2 if v==0 else 1,'#5c6c76' if v==0 else '#d9dce2')
  t(x0-14,Y(v)+6,v,18,'end')
 for v in (-50,-25,0,25,50):
  t(X(v),531,v,19,'middle')
 for kind,color in (('first','#006e64'),('second','#ba481f')):
  a=None
  for v in (-50,-25,0,25,50):
   q=obj[str(abs(v))]['intact'][kind]['plus' if v>=0 else 'minus']*1e7
   u=X(v);y=Y(q)
   if a is not None:line(a,b,u,y,3,color)
   a,b=u,y
   svg.append(f'<circle cx="{u}" cy="{y}" r="5" fill="{color}"/>')
t(610,581,'Initial axial speed as a percentage of c. Positive means moving away from the source.',21,'middle')
svg.append('</g></svg>')
out='\n'.join(svg)
ElementTree.fromstring(out)
Path('response.svg').write_text(out)
