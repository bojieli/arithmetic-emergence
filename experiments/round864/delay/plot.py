from extended import *
from pathlib import Path
g=np.load('../../round858/memory/mixed_1.0_0.125_1100_10000_145.npz')['R'][:721]-np.load('../../round858/memory/weak_1.0_0.125_1100_10000_145.npz')['R'][:721]
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 490" width="920" height="490" font-family="Arial" fill="#152b44"><rect width="920" height="490" fill="#fff"/>']
def label(x,y,s,size=14,col='#152b44'):
 svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}">{s}</text>')
def line(x,y,X,Y,col='#dce4eb'):
 svg.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{col}"/>')
def curve(y,c,d,w=2):
 points=' '.join(f'{x:.1f},{v:.1f}' for x,v in zip(t+135,y))
 svg.append(f'<polyline stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}" fill="none" points="{points}"/>')
label(26,34,'Moving the same pulse earlier reverses the late clock difference',23)
teal='#00726e';orange='#c04d17'
label(26,63,'Earlier arrival',16,teal);label(157,63,'Original arrival',16,orange);label(340,63,'Solid curves show simulations. Dashes show predictions.')
svg.append('<rect x="675" y="81" width="180" height="340" fill="#eff2f5"/>')
label(694,99,'Late rate window',14)
label(22,116,'Incident field');label(34,135,'(ppm)')
for y,v in [(109,0),(160,'−3166')]:
 line(135,y,855,y);label(85,y+5,v)
for x,col in [('early',teal),('pulse',orange)]:curve(109-read(x,'w')[:,7]*16110,col,'none')
label(23,199,'M minus W age  (millionths of a simulation time unit)',16)
for v in [-2000,0,2000,4000,6000]:
 y=366-v*.026
 line(135,y,855,y,'#a3b3c0' if v==0 else '#dce4eb');label(83,y+5,v)
for x in range(0,721,120):label(125+x,446,x)
for y,v,col in [(b,f,teal),(a,g,orange)]:
 curve(366-y*.026,col,'none',2.3);curve(366-v[:721]*.026,'#233954','5 5',1.5)
label(692,231,'+17.20 ppm',15,orange);label(697,392,'−17.39 ppm',15,teal)
label(436,476,'Simulation time',16)
Path('timing.svg').write_text(''.join(svg)+'</svg>')
