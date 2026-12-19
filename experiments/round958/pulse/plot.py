import numpy as np
from pathlib import Path
from xml.etree import ElementTree as ET
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 435" width="900" height="435"><rect width="900" height="435" fill="#fcfaf6"/>']
def label(x,y,s,size=15,color='#193345',weight=400,anchor='start'):
 v.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}" font-family="Arial,sans-serif">{s}</text>')
def X(x):return 80+780*(x-1)/1.4
def Y(y):return 336-y*420
label(45,39,'One pulse travels at two speeds as the vacuum changes',26,weight=700)
label(45,69,'Right-moving lobe at time 2   ·   125 labels   ·   Axial spacing 0.001   ·   Initial peak amplitude 1',16)
edge=X(.35+2*.712768189823743)
v.append(f'<rect x="{edge}" y="104" width="{860-edge}" height="232" fill="#f2e9dd"/>')
for y in [0,.1,.2,.3,.4,.5]:
 v.append(f'<path d="M80 {Y(y)}H860" stroke="#ccd4d6"/>')
 label(65,Y(y)+5,f'{y:.1f}',14,anchor='end')
for x in np.arange(1,2.41,.2):label(X(x),360,f'{x:.1f}',14,anchor='middle')
for k,col,title in [(0,'#006c71','Fixed vacuum  ρ = 1'),(10,'#aa421f','Scaled vacuum  ρ = 10/h')]:
 z=np.load(next(Path('.').glob(f'pulse6000_*_{k}.npz')))
 x,y=z['x'],z['y']
 path=' '.join(f'{X(a):.2f},{Y(b):.2f}' for a,b in zip(x,y) if 1<=a<=2.4)
 v.append(f'<polyline points="{path}" fill="none" stroke="{col}" stroke-width="3"/>')
 label(X(1.425 if k==0 else 1.926),98,title,16,col,700,'middle')
label(470,388,'Distance from launch center',15,anchor='middle')
label(45,419,'Vertical axis shows mean displacement. Shading begins at the fixed-vacuum cone plus the initial half-width.',14)
v.append('</svg>')
s=''.join(v)
ET.fromstring(s)
Path('pulse.svg').write_text(s)
