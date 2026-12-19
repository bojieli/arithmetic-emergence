from pathlib import Path
from statistics import fmean
import json,xml.etree.ElementTree as ET
def read(k):return json.loads(Path(k+'.json').read_text())
d=read('matched1300')
data=[]
for r in range(4,81,4):
 rows=[u for u in d['profiles'] if u['t']==600 and u['r']==r]
 data.append((r,*[fmean(v[k]['full']/v[k]['point'] for v in rows) for k in ('potential','inward')]))
z=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 760" width="1280" height="760"><rect width="1280" height="760" fill="#fff"/><g font-family="Arial, sans-serif" fill="#18283b">']
def text(x,y,label,size=19,bold=False,anchor='start',color='#18283b'):
 z.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{700 if bold else 400}">{label}</text>')
def line(x,y,u,v,color,width=1,dash=''):
 z.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')
text(65,64,'Where does the field agree with a point source?',36,True)
text(65,106,'A freely evolving packet of width 24, measured at time 120 across six directions',23)
colors=['#0b6065','#b53b19']
for i,k in enumerate(['Potential / predicted 1/r potential','Gradient / predicted inverse-square gradient']):
 x=115+515*i
 line(x,157,x+46,157,colors[i],5)
 text(x+56,164,k,20,True,color=colors[i])
X=lambda r:125+12.8*r
Y=lambda v:577-308*v
z.append(f'<rect x="{X(56)}" y="{Y(1.2)}" width="{X(64)-X(56)}" height="{Y(0)-Y(1.2)}" fill="#e0eee0"/>')
for j in range(7):
 v=j/5
 line(X(0),Y(v),X(80),Y(v),'#344e64' if j==5 else '#dfe7ed',2 if j==5 else 1,'7 6' if j==5 else '')
 text(108,Y(v)+6,f'{v:.1f}',18,anchor='end')
for x in range(0,81,8):
 line(X(x),577,X(x),584,'#455d72')
 text(X(x),608,str(x),18,anchor='middle')
line(X(0),Y(1.2),X(0),577,'#455d72')
line(X(0),577,X(80),577,'#455d72')
for i,col in enumerate(colors):
 pts=' '.join(f'{X(row[0]):.3f},{Y(row[i+1]):.3f}' for row in data)
 z.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"/>')
 for row in data:
  z.append(f'<circle cx="{X(row[0])}" cy="{Y(row[i+1])}" r="4" fill="{col}" stroke="white"/>')
text(X(60),415,'56–64',20,True,'middle','#264825')
text(X(60),444,'test radii',17,False,'middle','#264825')
text(640,648,'Distance from the center of the packet',21,True,'middle')
text(65,697,'A ratio of 1 means agreement. Shading marks the radii selected before the run. Other radii are diagnostic.',19)
text(65,728,'The source is extended and spreading. The measurement window is finite and the outer wavefront is still moving.',19)
z.append('</g></svg>')
out='\n'.join(z)
ET.fromstring(out)
Path('profile.svg').write_text(out)
