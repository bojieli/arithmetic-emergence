from pathlib import Path
import math,json
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="570" viewBox="0 0 1200 570"><rect width="1200" height="570" fill="#f2f6f6"/>']
def label(x,y,s,c='#18324a',size=25,w=400,a='start'):
 v.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{a}">{s}</text>')
def line(x,y,X,Y,c='#ccdadd',w=2):
 v.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 v.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>')
rows=json.loads((Path(__file__).resolve().parents[2]/'round55/aperture/results.json').read_text())['runs']
def pos(p):return 320+258*(math.log10(p)+3)
C=['#00756a','#ad4829']
label(40,56,'The detector read every answer even without the moving pulse',size=35,w=700)
label(40,106,'Share of the total squared interaction signal inside the moving detector at time 24')
for i,s in enumerate(['With the pulse','Without the pulse']):
 dot(315+350*i,158,C[i]);label(340+350*i,166,s,C[i],25,700)
for i in range(4):
 x=320+i*258;line(x,204,x,435);label(x,473,str(10**(i-3))+'%',size=23,a='middle')
for i,name in enumerate(['W','X','Diagonal']):
 y=241+i*84;label(40,y+9,name,size=28,w=700)
 pts=[]
 for b in [0,1]:
  r,=[z for z in rows if z['axis']==i and z['blank']==b and z['tick']==120 and z['name']=='moving']
  assert r['l2']['correct']==25
  pts.append(100*r['share'])
 line(pos(pts[0]),y,pos(pts[1]),y,'#91a9b7',4)
 for b,p in enumerate(pts):
  x=pos(p);dot(x,y,C[b]);label(x+(20 if b==0 else -20),y-12,f'{p:.3g}%',C[b],24,700,'start' if b==0 else 'end')
label(40,535,'Each interval is a factor of ten. All six measurements decoded 25 of 25 products.',size=24)
Path(__file__).with_suffix('.svg').write_text(''.join(v)+'</svg>')
