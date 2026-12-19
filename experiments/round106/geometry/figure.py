from pathlib import Path
import json
from xml.sax.saxutils import escape
q=[r for r in json.loads(Path('origin.json').read_text()) if r['name'][0]=='h']
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="654" viewBox="0 0 1120 654"><rect width="1120" height="654" rx="20" fill="#102d40"/>']
white='#f6fbfe';muted='#bdd5df';grid='#49687b';colors=['#63e3d0','#ffbe67','#b5b7ff']
def text(x,y,t,n=21,c=muted,a='start',b=False):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{n}" font-weight="{700 if b else 400}" fill="{c}" text-anchor="{a}">{escape(str(t))}</text>')
def line(x,y,u,v,c=grid,w=1):
 s.append(f'<path d="M{x} {y}L{u} {v}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def point(x,y,c,r=3,a=1):s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{a}"/>')
text(38,57,'Can wave arrivals reveal spatial dimension?',40,white,b=True)
text(38,98,'Four equally spaced receivers measure how the signal changes with distance.',24)
text(38,141,'Unknown origin',22,white)
line(220,134,1060,134,grid,3)
for i in range(7):point(239+i*12,134-9*((i%3)-1),muted,4)
for i in range(4):
 x=398+i*210;point(x,134,white,8);text(x,169,'Receiver '+str(i+1),19,muted,'middle')
line(38,188,1082,188)
for i,(title,score) in enumerate([('Receivers 1, 2, 4 with assumed origin','502 of 768'),('All four with inferred origin','768 of 768')]):
 l=92+i*535;r=l+432
 text((l+r)/2,223,title,22,white,'middle',True)
 text((l+r)/2,254,score+' correct',21,muted,'middle')
 def X(x):return l+432*(x+50)/100
 def Y(y):return 465-38*(y-2)
 for z in [2,3,4,5,6]:
  line(l,Y(z),r,Y(z),grid)
  text(l-13,Y(z)+6,z,18,muted,'end')
 for z in [-50,-25,0,25,50]:
  text(X(z),511,z,18,muted,'middle')
 line(X(0),Y(6.7),X(0),Y(1.5),grid)
 for a in q:
  for x,u,t,n in a['clouds']:
   point(X(x),Y(u[0] if i else t),colors[a['target']-2],2.8,.63)
 text((l+r)/2,538,'Source offset in sites',20,muted,'middle')
s.append('<text transform="translate(33 390)rotate(-90)" font-family="Arial" fill="#bdd5df" font-size="19" text-anchor="middle">Estimated dimension</text>')
for i,c in enumerate(colors):
 x=284+i*244;point(x,572,c,6);text(x+14,579,str(i+2)+' dimensions',21,c)
text(560,625,'Compact positive inputs, noiseless readout. At 1% random gain error, four-sensor accuracy fell to 51%.',20,muted,'middle')
Path('geometry.svg').write_text(''.join(s)+'</svg>')
