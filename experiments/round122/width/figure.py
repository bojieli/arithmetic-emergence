import json
from pathlib import Path
from xml.etree import ElementTree
v=json.load(open('summary.json'))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="588" viewBox="0 0 1200 588"><rect width="100%" height="100%" fill="#fbfbf7"/><g font-family="Arial, sans-serif" fill="#16263f">']
def title(x,y,text,size=19,anchor='start',extra=''):
 svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" {extra}>{text}</text>')
def line(x,y,a,b,c='#d4d7dd',w=1,dash=''):
 svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}" {dash}/>')
title(45,52,'Phase shift and displacement respond differently to probe width',32,extra='font-weight="bold"')
title(45,88,'Distance 48   •   Average of updates 33–40   •   Magnitudes of the changes relative to a source-free run',20)
for i,(text,c) in enumerate([('Affine edge law','#007367'),('Edge law with log force','#bd441e'),('Gaussian prediction','#244b96'),('Plane approximation','#76757d')]):
 x=[45,310,620,925][i]
 line(x,127,x+40,127,c,4,'stroke-dasharray="5 4"' if i>1 else '')
 title(x+53,133,text,18)
for i,(key,heading,scale,ticks) in enumerate([('phase','Phase shift  (10⁻⁷ radians)',1e7,[2.5,3,3.5,4,4.5,5]),('centroid','Intensity centroid shift  (10⁻⁸ length units)',1e8,[2,5,8,11,14,17])]):
 l=96+582*i
 title(l,191,heading,21,extra='font-weight="bold"')
 X=lambda s:l+(float(s)-3)*(462/7)
 Y=lambda a:486-260*(a-ticks[0])/(ticks[-1]-ticks[0])
 for t in ticks:
  y=Y(t)
  title(l-15,y+6,t,17,'end')
  line(l,y,l+462,y)
 rows=v['affine'][key]['rows']
 for w in rows:title(X(w),519,w,17,'middle')
 title(l+231,559,'Probe width',19,'middle')
 plane=abs(rows['3']['observed']/(1+rows['3']['plane_error']))*scale
 line(l,Y(plane),l+462,Y(plane),'#76757d',3,'stroke-dasharray="5 4"')
 for rule,field,c in [('affine','prediction','#244b96'),('edge','observed','#bd441e'),('affine','observed','#007367')]:
  rows=v[rule][key]['rows']
  pos=[(X(w),Y(abs(r[field])*scale)) for w,r in rows.items()]
  for (x,y),(a,b) in zip(pos,pos[1:]):line(x,y,a,b,c,3,'stroke-dasharray="5 4"' if field=='prediction' else '')
  for x,y in pos:
   if rule=='edge':svg.append(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{c}"/>')
   elif field=='observed':svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
svg.append('</g></svg>')
out='\n'.join(svg)
ElementTree.fromstring(out)
Path('width.svg').write_text(out)
