from pathlib import Path
from xml.etree import ElementTree
import json
data=json.load(open('summary.json'))
g=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1220 670" width="1220" height="670"><rect width="100%" height="100%" fill="#fbfbfa"/><g font-family="Arial, sans-serif" fill="#15283d">']
def t(x,y,s,size=20,anc='start',bold='normal',c='#15283d'):
 g.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{bold}" text-anchor="{anc}">{s}</text>')
def line(x,y,a,b,w=1,c='#d9dce2'):
 g.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
t(44,52,'Finer spacing weakens the outward response in the blended law',32,bold='bold')
t(44,95,'Mean acceleration divided by the predicted inward acceleration of a point probe',22)
X=lambda v:677+332*v
for a in (-1.25,-1.,-.75,-.5,-.25,0.,.25,.5,.75,1.):
 line(X(a),178,X(a),576,2 if a==0 else 1,'#354251' if a==0 else '#d9dce2')
 t(X(a),609,f'{a:g}',18,'middle')
t(457,150,'Outward',21,'middle','bold','#ae461b')
t(842,150,'Inward',21,'middle','bold','#00695d')
for j,(key,label) in enumerate([('full','Full interaction'),('blend','One/four blend')]):
 y0=218+213*j
 t(44,y0-18,label,20,bold='bold')
 for i,eps in enumerate(('1','½')):
  y=y0+i*92
  t(124,y+20,'ε = '+eps,20)
  for b,c in [('lower','#00695d'),('upper','#ae461b')]:
   row=data[key+b][str(i+1)]
   obs=row['point_ratio'];pred=row['expectation']
   x=X(obs)
   g.append(f'<rect x="{min(x,X(0))}" y="{y}" width="{abs(x-X(0))}" height="30" fill="{c}"/>')
   line(X(pred),y-5,X(pred),y+35,3,'#15283d')
   t(x+6 if b=='upper' else x-6,y-9,f'{obs:+.3f}',18,'start' if b=='upper' else 'end')
line(251,365,1100,365)
t(610,650,'Orange indicates the upper band, green the lower band. Dark ticks mark the finite-packet predictions.',18,'middle')
g.append('</g></svg>')
out='\n'.join(g)
ElementTree.fromstring(out)
Path('spacing.svg').write_text(out)
