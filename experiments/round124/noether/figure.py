from config import *
from cases import K,a0,strength
import math,json
import xml.etree.ElementTree as ET
obs=json.load(open('main.json'))
pred=json.load(open('discrete.json'))
c2=.04*(25+K)
eta=-.001*strength(a0)/(4*math.pi*c2*40**2)
def X(i):return 105+20*i
def Y(v):return 394-95*v
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 690" width="1200" height="690"><rect width="100%" height="100%" fill="#fafaf7"/><g font-family="Arial, sans-serif" fill="#142536">']
def word(x,y,s,size=20,anchor='start',c='#142536',bold='normal'):
 svg.append(f'<text fill="{c}" x="{x}" y="{y}" font-weight="{bold}" font-size="{size}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c,w=1):
 svg.append(f'<path d="M{x} {y} L{u} {v}" fill="none" stroke="{c}" stroke-width="{w}"/>')
word(48,51,'Two probes with positive conserved charge move in opposite directions',32,bold='bold')
word(48,92,'Change in axial velocity  (10⁻⁸ simulation units)',21)
line(685,86,737,86,'#233345',3)
word(751,92,'Prediction')
for k in (925,944,963):svg.append(f'<circle fill="#fafaf7" cx="{k}" cy="86" r="4" stroke="#233345" stroke-width="2"/>')
word(976,92,'Measurement')
for v in (-2,-1,0,1,2):
 line(X(0),Y(v),X(40),Y(v),'#8b929b' if v==0 else '#d6dadd',2 if v==0 else 1)
 word(85,Y(v)+7,v,19,'end')
for t in range(9):word(X(5*t),622,t,19,'middle')
word(505,663,'Time after probe injection',21,'middle')
for name,key,color,label,direction in [('upper','upper5','#b34215','Upper band','Away from source'),('reference','lower5','#00695d','Lower band','Toward source')]:
 track=[v*eta*1e8 for v in pred[key]['track']]
 u=obs[name]['velocity']
 data=[(v-u[0])*1e8 for v in u]
 for i in range(40):line(X(i),Y(track[i]),X(i+1),Y(track[i+1]),color,3)
 for i,v in enumerate(data):svg.append(f'<circle cx="{X(i)}" cy="{Y(v)}" r="4" fill="#fafaf7" stroke="{color}" stroke-width="2"/>')
 y=Y(data[-1])
 word(937,y-9,label,23,c=color,bold='bold')
 word(937,y+23,direction,20)
 word(937,y+54,f'ΔV = {data[-1]:+.3f} × 10⁻⁸',19)
svg.append('</g></svg>')
out='\n'.join(svg)
ET.fromstring(out)
Path('velocity.svg').write_text(out)
