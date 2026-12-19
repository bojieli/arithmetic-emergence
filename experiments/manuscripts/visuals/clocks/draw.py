"""Generate 1080 x 780 GIF and poster figures from extract.py outputs."""
from pathlib import Path
import math,json,tempfile,subprocess,sys
from html import escape
import numpy as np
here=Path(__file__).resolve().parent
D=json.loads((here/'data.json').read_text())
ivory,navy,teal,rust='#fcfaf5','#122f42','#087f76','#ba4c2c'
soft,grid='#69818a','#c6d5d2'
def start(title,subtitle):
 global items
 items=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="780"><rect width="1080" height="780" fill="'+ivory+'"/>']
 txt(44,71,title,51,font='Georgia')
 txt(45,125,subtitle,30)
 line(45,155,1035,155,navy,2)
def txt(x,y,s,size=30,color=navy,bold=False,anchor='start',font='Avenir Next'):
 items.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,u,v,col=grid,w=2,dash='none'):
 items.append(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round"/>')
def circle(x,y,r,col,stroke='none',w=0):
 items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{stroke}" stroke-width="{w}"/>')
def box(x,y,w,h,col,r=0):
 items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" rx="{r}"/>')
def path(x,y,c,w=5,dash='none'):
 d=' '.join(f'{i:.2f},{j:.2f}' for i,j in zip(x,y))
 items.append(f'<polyline points="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}"/>')
def ease(x):
 a=np.clip(x,0.,1.)
 return a*a*(3-2*a)
def order(i):
 start('Which snapshot came between the others?','Numerical wave   ·   Three field snapshots with timestamps hidden')
 d=D['order']
 w=np.array(d['waves'])[:,::5]
 x=np.arange(-5,13)
 X=203+42*(x+5)
 eta=ease((i-51)/8)
 ordered=i>=65
 txt(45,201,('ONE VALID ORDER' if ordered else 'SHUFFLED INPUT' if i<22 else 'TESTING THE MIDDLE'),28,teal if ordered else navy,True)
 txt(1035,201,'Field value across space',29,navy,False,'end')
 for k in [2,1,0]:
  zh=282+144*((k+eta) if k!=2 else (2 if eta<.5 else 0))
  # C leaves its slot while A and B move down.
  slide=(ease((i-44)/7) if i<=55 else 1-ease((i-59)/7)) if k==2 else 0.
  items.append(f'<g transform="translate({-1110*slide},0)">')
  # Draw moving traces as cards during permutation.
  if 0<eta<1:box(42,zh-68,996,136,ivory,12)
  color=teal if i>=40 and k==0 else navy
  if color==teal:box(42,zh-68,996,136,'#e4f1ec',12)
  line(201,zh,977,zh,grid,2)
  Y=zh-235*w[:,x]
  if i>=22:
   for p in range(3):
    if p!=k:path(X,Y[p],grid,3,'4 7')
  path(X,Y[k],color,5)
  for q,r in zip(X,Y[k]):circle(q,r,4.5,color)
  peak=np.argmin(Y[k])
  circle(X[peak],Y[k,peak],9,rust,ivory,2)
  txt(105,zh+11,'ABC'[k],43,color,True,'middle')
  if i>=40 and k==0:txt(105,zh+48,'Middle',24,teal,True,'middle')
  items.append('</g>')
 if i>=22:
  j=0 if i>=40 else 1 if i<31 else 2
  col=teal if j==0 else rust
  if i<46:txt(1035,294+144*j,'✓' if j==0 else '×',42,col,True,'end',font='Arial Unicode MS')
 line(45,656,1035,656,navy)
 if i<22:
  txt(45,703,'Orange dots mark the sampled wave crests.',32,navy,True)
  txt(45,748,'Each trace shows the same set of spatial sites.',30)
 elif i<40:
  txt(45,703,'Try each snapshot as the middle event.',32,navy,True)
  txt(45,748,'The force law rules out B and C.',30,rust)
 elif i<65:
  txt(45,703,'Only A passes the force and interval tests.',32,teal,True)
  txt(45,748,'The inference also uses neighboring field values.',30)
 else:
  txt(45,703,'C  →  A  →  B     or     B  →  A  →  C',35,teal,True)
  txt(45,748,'The middle is known. The direction of time is still open.',30)
def dilation(i):
 d=D['boost']
 start('The moving clock accumulates less phase','Numerical fields   ·   Imposed boost at 74.9% of the wave speed')
 n=min(2560,round(2560*i/105))
 t=d['time'][n]
 txt(45,202,'PHASE DIALS',28,navy,True)
 txt(1035,202,f'Lab time   {t:05.2f}',30,navy,True,'end')
 for k,(cy,col,label) in enumerate([(319,teal,'At rest'),(540,rust,'Moving')]):
  phi=np.array(d['cycles'][k])*2*np.pi
  a=phi[n]
  cx=146
  circle(cx,cy,81,ivory,col,3)
  for j in range(24):
   q=math.pi*j/12
   r=64 if j%6==0 else 71
   line(cx+r*np.cos(q),cy+r*np.sin(q),cx+79*np.cos(q),cy+79*np.sin(q),col,3 if j%6==0 else 1.6)
  x=cx+60*np.cos(a)
  y=cy-60*np.sin(a)
  line(cx,cy,x,y,col,7)
  circle(cx,cy,7,col)
  circle(x,y,11,col)
  txt(273,cy-64,label,34,col,True)
  txt(1030,cy-64,f'{max(0,a/(2*math.pi)):.2f} cycles',34,col,True,'end')
  X=np.linspace(275,1030,len(phi))
  Y=cy+16-58*np.cos(phi)
  line(275,cy+16,1030,cy+16,grid)
  for j in (0,640,1280,1920,2560):line(X[j],cy-42,X[j],cy+74,grid,1.5)
  path(X[:n+1:3],Y[:n+1:3],col,5)
  line(X[n],cy-42,X[n],cy+74,col,1.5)
  circle(X[n],Y[n],8,col,ivory,2)
 line(45,650,1035,650,navy)
 txt(45,700,'Each full turn counts one cycle of the measured phase.',31,navy,True)
 txt(45,746,'At matched ages the moving rate is 66.28% of the rest rate.',29)
def trip(i):
 d=D['return']
 start('A near return leaves a timing discrepancy','Numerical return   ·   Mixed clock M   ·   Direct tracking with past data')
 n=min(960,round(960*i/102))
 x=np.array(d['x'])
 err=np.array(d['err'])
 X=np.arange(961)*.9+150
 txt(45,206,'AXIAL POSITION',28,teal,True)
 txt(1035,206,f'{x[n]:+.3f} wave units',30,teal,True,'end')
 txt(45,441,'CLOCK MINUS PATH PREDICTION',28,rust,True)
 txt(1035,441,f'{err[n]+0.:+.1f} µtime',30,rust,True,'end')
 for data,col,bottom,top,lo,hi,ticks in [(x,teal,371,235,-.08,1.6,[0,1.5]),(err,rust,586,462,-190,30,[0,-150])]:
  Y=lambda z:bottom-(z-lo)/(hi-lo)*(bottom-top)
  for z in ticks:
   line(150,Y(z),1014,Y(z),grid)
   txt(125,Y(z)+9,str(z).replace('-','−'),26,navy,False,'end')
  for k in [0,450,960]:line(X[k],top,X[k],bottom,soft,2,'5 6')
  path(X[:n+1],Y(data[:n+1]),col,5)
  line(X[n],top,X[n],bottom,col,2)
  circle(X[n],Y(data[n]),8,col,ivory,2)
 txt(150,623,'0',26,navy,True,'middle')
 txt(X[450],623,'450   reversal',26,navy,True,'middle')
 txt(1014,623,'960',26,navy,True,'end')
 line(45,648,1035,648,navy)
 if i<67:
  txt(45,699,f'Simulation time   {n}',32,navy,True)
  txt(45,745,'One µtime is one millionth of a simulation time unit.',29)
 else:
  txt(45,697,'Second-half gain exceeds its limit by 66.0 µtime.',32,rust,True)
  txt(45,744,'Mean over endpoints 880–960, using the incident plane.',29)
def make(name,fn,count,p):
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp)
  for i in range(count):
   fn(i)
   raw=(''.join(items)+'</svg>').encode()
   b=subprocess.check_output(['rsvg-convert'],input=raw)
   (d/f'{i:03}.png').write_bytes(b)
   if i==p:(here/(name+'.png')).write_bytes(b)
  subprocess.run(['ffmpeg','-v','error','-y','-framerate','15','-i',str(d/'%03d.png'),'-filter_complex','split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',str(here/(name+'.gif'))],check=True)
  size=(here/(name+'.gif')).stat().st_size
  print(name,count,size,flush=True)
  assert size<5000000
if __name__=='__main__':
 for args in [('order-time',order,112,98),('dilation',dilation,126,115),('return',trip,128,119)]:
  if len(sys.argv)==1 or args[0] in sys.argv[1:]:make(*args)
