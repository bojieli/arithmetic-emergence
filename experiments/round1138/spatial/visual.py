from pathlib import Path
from compare import *
def issue(step):
 x,z=(sensor(paths[step],name)[0] for name in ('rest','axial'))
 age=PchipInterpolator(x,t)(z)
 return age-T
base=issue(0)
fine=issue(1) if (paths[1]/'axial-modes.npz').exists() else None
navy='#18344b';fire='#c64727';teal='#007c75';wash='#fcfaf4';line='#d0d8da'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="960" viewBox="0 0 800 640">',f'<rect width="800" height="640" fill="{wash}"/>']
def txt(x,y,s,size=17,color=navy,b=400,a='start'):
 out.append(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" fill="{color}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def draw(x,y,X,Y,c,w=1):
 out.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def panel(y,start,stop):
 xx=lambda t:95+665*(t-start)/(stop-start)
 yy=lambda e:y+64-e*310
 for e in [-.4,-.2,0,.1]:
  draw(95,yy(e),760,yy(e),navy if not e else line)
  txt(85,yy(e)+6,str(e),16,a='end')
 for k in range(start,stop+1,200 if start==2000 else 1000):
  draw(xx(k),y+33,xx(k),yy(-.4),line)
  txt(xx(k),yy(-.4)+24,str(k),15,a='middle')
 for h,c,w in [(base,fire,3.5),(fine,teal,1.5)]:
  if h is None:continue
  pts=' '.join(f'{xx(k):.2f},{yy(h[k]):.2f}' for k in range(start,stop+1))
  out.append(f'<polyline fill="none" stroke="{c}" stroke-width="{w}" points="{pts}"/>')
 for k in (2174,3256):
  X=xx(k);Y=yy(base[k])
  if k>stop or k<start:continue
  out.append(f'<circle cx="{X}" cy="{Y}" r="5" fill="{navy}"/>')
  if start==2000:
   txt(X+15 if k==2174 else X-92,Y+6 if k==2174 else Y-40,f'{k}   {base[k]:+.3f}',17,navy,700)
txt(26,39,'One endpoint drives the largest clock discrepancy',26,navy,650)
txt(26,72,'Speed .3   ·   calibrated age minus predicted age',20)
draw(28,103,64,103,fire,4);txt(77,109,'h = 1',18,fire,650)
draw(174,103,210,103,teal,3);txt(223,109,'h = .5',18,teal,650)
txt(748,109,'Fixed time step .05',17,a='end')
panel(130,2000,3400)
txt(26,386,'The discrepancy later in the run',21,navy,600)
panel(385,3000,8000)
txt(426,628,'Laboratory time',17,a='middle')
out.append('</svg>')
Path('driver.svg').write_text('\n'.join(out))
