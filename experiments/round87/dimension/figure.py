import json,math
from pathlib import Path
from xml.sax.saxutils import escape
r=json.loads(Path('results.json').read_text())
v={k:list(map(float,w)) for k,*w in (l.split() for l in Path('records.txt').read_text().splitlines())}
u=[list(map(float,l.split()[1:])) for l in Path('wide.txt').read_text().splitlines() if l.startswith('row')]
fit=[u[0][-2]]+[(u[i][-2]+u[i-1][-2])/2 for i in range(4,1129,4)]
z=[u[0][-1]]+[(u[i][-1]+u[i-1][-1])/2 for i in range(4,1129,4)]
assert max(abs(x-y) for x,y in zip(z,v['r08']))<1e-13
s=['<svg width="1120" height="600" viewBox="0 0 1120 600" xmlns="http://www.w3.org/2000/svg"><rect width="1120" height="600" rx="18" fill="#102d40"/>']
white='#f5fbfc';muted='#bed7e1';teal='#50dfc7';amber='#ffc06e';pink='#ffa5a0';grid='#426275'
def txt(x,y,label,size=22,color=muted,anchor='start',bold=False):
 w='bold' if bold else 'normal'
 s.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{escape(str(label))}</text>')
def line(x,y,a,b,c=grid,w=1):
 s.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}" />')
def point(x,y,c,rad=7):
 s.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/>')
txt(40,56,'A 2D field can reproduce a 3D return signal',39,white,bold=True)
txt(40,96,'The same 2D grid gives two different readings when the source and detector change.',24)
line(40,120,1080,120)
txt(40,161,'Difference from a 3D point response',24,white,bold=True)
txt(653,161,'Estimated dimension',24,white,bold=True)
line(613,148,613,500)
X=lambda t:110+461*t/1128
Y=lambda x:227+216*(-math.log10(max(x,1e-16))/16)
for a in [0,4,8,12,16]:
 y=Y(10**-a);line(X(0),y,X(1128),y)
 letter=str(a).translate(str.maketrans('012468','⁰¹²⁴⁶⁸'))
 txt(94,y+7,'10⁻'+letter if a else 1,21,muted,'end')
for t in [0,376,752,1128]:txt(X(t),473,f'{t:,}',21,muted,'middle')
txt(X(564),503,'Elapsed ticks',21,white,'middle')
for p,c,x,l in [(v['r01'],amber,60,'2D point'),(fit,teal,255,'2D fitted profile')]:
 point(x,191,c);txt(x+17,198,l,21,c)
 for i in range(1,283,3):
  a=max(abs(p[j]-z[j]) for j in range(i,min(283,i+3)))
  point(X(4*i),Y(a),c,2.8)
cir={a['id']:a['ratio'] for a in r['direction'] if a['m']==600}
left,right=751,988
DR=lambda R:2*R/(3-R)
YT=lambda d:413-163*(d-2)
for value in [2,2.5,3]:
 y=YT(value);line(708,y,1035,y)
 txt(694,y+8,value,23,muted,'end')
for k,d,c in [('r08',r['wide']['truth']['estimates'][-1],pink),('radial',r['wide']['fit']['estimates'][-1],teal)]:
 y1=YT(d);y2=YT(DR(cir[k]));line(left,y1,right,y2,c,4)
 point(left,y1,c,11 if k=='r08' else 6)
 point(right,y2,c,8)
txt(884,234,'3D point',21,pink,'middle',True)
txt(849,417,'2D fitted profile',21,teal,'middle',True)
txt(left,470,'Return',21,white,'middle');txt(left,496,'alone',21,white,'middle')
txt(right,470,'One marked',21,white,'middle');txt(right,496,'direction',21,white,'middle')
line(40,523,1080,523)
txt(40,553,'Left shows the largest absolute difference per three readings on a logarithmic scale.',21)
txt(40,582,'The fitted profile can span 6,500 sites from the center. The directional test uses shifted copies.',21)
Path('dimension.svg').write_text(''.join(s)+'</svg>')
