from array import array
import sys,math,json
from pathlib import Path
from statistics import fmean
from forecast import J0,amp0,K
from xml.etree import ElementTree
expected=json.load(open('images.json'))
p0=-J0(amp0)/(4*math.pi*.04*(25+K)*60**2)
out={}
for key,n in [('fold',1000),('main',1200),('large',1280)]:
 data=json.load(open(key+'.json'))
 z=expected[str(n)]['fine']
 vals={b:data[b]['summary']['local_gradient_over_point'] for b in ('reference','upper')}
 with open(key+'.bin','rb') as f:
  v=array('d');v.fromfile(f,42*11)
  if sys.byteorder!='little':v.byteswap()
 track=[v[t*11+8]/v[t*11]/p0 for t in range(40)]
 assert abs(fmean(track)-vals['reference'])<1e-10
 out[n]=dict(expected=z['mean'],observed=vals,blocks=[fmean(track[j:j+4]) for j in range(0,40,4)])
for n in [1000,1280]:
 z=out[n]
 z['grad_ratio']=z['expected']/out[1200]['expected']
 z['obs_ratio']={k:v/out[1200]['observed'][k] for k,v in z['observed'].items()}
print(out)
Path('profile.json').write_text(json.dumps(out,indent=1))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1250" height="600" viewBox="0 0 1250 600"><rect width="100%" height="100%" fill="#fbfbfa"/><g fill="#142739" font-family="Arial, sans-serif">']
def t(x,y,s,h=19,anc='start',bold='normal',c='#142739'):
 svg.append(f'<text x="{x}" y="{y}" font-size="{h}" font-weight="{bold}" text-anchor="{anc}" fill="{c}">{s}</text>')
def line(x,y,a,b,w=1,c='#cbd4dd'):
 svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
t(45,54,'A periodic copy can weaken the gradient before its center wave arrives',31,bold='bold')
t(45,94,'Inward scalar gradient at distance 60 divided by the static point-source prediction',21)
t(100,163,'Measured while the probe evolves',23,bold='bold')
t(730,163,'Mean over 40 updates',23,bold='bold')
X=lambda i:105+i*55
Y=lambda r:478-(r-.6)*665
for q in [.6,.7,.8,.9,1.]:
 line(90,Y(q),626,Y(q))
 t(78,Y(q)+7,f'{q:.1f}',17,'end')
for i in (0,3,6,9):t(X(i),518,f'{112+.8*i+.3:.1f}',18,'middle')
t(350,566,'Time in simulation units',19,'middle')
for n,c in [(1000,'#ae4718'),(1200,'#00695d'),(1280,'#224f9c')]:
 pts=out[n]['blocks']
 for i in range(9):line(X(i),Y(pts[i]),X(i+1),Y(pts[i+1]),3,c)
 for i,v in enumerate(pts):
  if n!=1280 or i%2==0:svg.append(f'<circle cx="{X(i)}" cy="{Y(v)}" r="{5 if n!=1280 else 3}" fill="{c}"/>')
t(150,269,'N1200 and N1280 nearly coincide',19,c='#00695d')
t(165,437,'N1000',20,c='#ae4718')
for x,q in [(748,'Side N'),(953,'Measured'),(1130,'Predicted')]:t(x,231,q,19,'middle','bold')
for i,(n,c) in enumerate([(1000,'#ae4718'),(1200,'#00695d'),(1280,'#224f9c')]):
 y=294+i*73
 for x,q in [(748,n),(953,f"{out[n]['observed']['reference']:.4f}"),(1130,f"{out[n]['expected']:.4f}")]:t(x,y,q,23,'middle',c=c)
 line(711,y+23,1210,y+23)
t(716,515,'Prediction includes retarded fields from periodic',18)
t(716,543,'copies of a dispersing Gaussian source.',18)
svg.append('</g></svg>')
x='\n'.join(svg)
ElementTree.fromstring(x)
Path('volume.svg').write_text(x)
