from pathlib import Path
import math,json,subprocess
def read(p):return json.loads(Path(p+'.json').read_text())
r=read('results')['runs']
a=read('audit')['windows']
t=read('tangent')['groups']
p=read('polar')
ink='#112b43';grey='#4c6881';teal='#00786b';rust='#b14419';paper='#fafaf6';blue='#34549c'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="800"><rect width="100%" height="100%" fill="{paper}"/>']
def label(x,y,z,n=18,c=ink,weight=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{n}" font-weight="{weight}" text-anchor="{align}" fill="{c}">{z}</text>')
def line(pts,c,w=3,dash=''):
 v=' '.join(str(x)+','+str(y) for x,y in pts)
 s.append(f'<polyline points="{v}" stroke="{c}" stroke-width="{w}" fill="none" stroke-dasharray="{dash or "none"}"/>')
def dots(pts,c):
 for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
def chart(x,y,title,lo,hi,ticks,xt,labels,xmax):
 label(x-20,y-48,title,21,ink,700)
 tx=lambda v:x+v*475/xmax
 ty=lambda v:y+176*(1-(v-lo)/(hi-lo))
 for i,txt in ticks:
  line([(x,ty(i)),(x+475,ty(i))],'#ced8d8',1)
  label(x-12,ty(i)+6,txt,15,grey,400,'end')
 for i,txt in zip(xt,labels):label(tx(i),y+199,txt,16,grey,400,'middle')
 return lambda vals:[(tx(i),ty(z)) for i,z in vals]
label(48,52,'Reversing the source leaves the deflection unchanged',34,ink,700)
label(50,86,'Moving packet in a driven lattice    /    First harmonic    /    Matched trials with source strengths +10, 0 and −10',19,grey)
tm=[0,16,32,48,64]
pt=chart(100,176,'1    Applied transverse gradient  × 1,000',-6,6,[(i,i) for i in [-6,-3,0,3,6]],tm,tm,64)
for o,color in [(5,teal),(7,rust)]:
 line(pt([(i*1.6,x*1000) for i,x in enumerate(r[o]['series']['gradient'])]),color,3)
label(100,157,'+10 source',17,teal,700);label(270,157,'−10 source',17,rust,700);label(565,157,'time →',16,grey,400,'end')
pt=chart(700,176,'2    Transverse displacement  × 1,000,000',-20,0,[(i,i) for i in [-20,-15,-10,-5,0]],tm,tm,64)
for o,color in [(5,teal),(7,rust)]:
 vals=pt([(i*1.6,x*1e6) for i,x in enumerate(r[o]['series']['Ax'])])
 if o==5:line(vals,color,3)
 else:dots(vals[::3]+vals[-1:],color)
label(700,157,'+10 line',17,teal,700);label(865,157,'−10 dots',17,rust,700);label(1165,157,'time →',16,grey,400,'end')
pt=chart(100,485,'3    Outward velocity change  × 10⁷',0,7,[(i,i) for i in [0,2,4,6]],[0,4,10,16],[8,12,18,24],16)
v=[];w=[]
for b,key in [(8,'near'),(12,'r1'),(18,'mid'),(24,'far')]:
 z=next(x for x in t if x['group']==key and x['j']==10)
 v.append((b-8,-1e7*z['metrics']['Ax_bend']['even']))
 w.append((b-8,-1e9*p[key]['broadened']['bend']))
for row,color in [(v,teal),(w,blue)]:line(pt(row),color);dots(pt(row),color)
label(100,467,'Tangent field',17,teal,700);label(255,467,'Ray estimate',17,blue,700);label(575,467,'offset →',16,grey,400,'end')
pt=chart(700,485,'4    Peak phase difference in radians',-13,-5,[(i,f'10^{i}') for i in [-13,-11,-9,-7,-5]],range(4),[1,3,7,13],3)
for k,color in [('even_odd',rust),('even_even',teal)]:
 row=[x for x in a if not x['tangent'] and x['strength']==10 and x['amp']==.15 and x['bg']==x['r']==1]
 pts=pt([(i,math.log10(x[k]['peak'])) for i,x in enumerate(row)])
 line(pts,color);dots(pts,color)
label(700,467,'Sign sensitive',17,rust,700);label(867,467,'Even',17,teal,700);label(1170,467,'sites averaged →',16,grey,400,'end')
label(50,738,'The packet bends away for either source sign. Averaging over nearby sites removes almost all of the signed phase.',20,ink,700)
label(50,772,'Panels 1, 2 and 4 use the nonlinear field at transverse offset 12. Panel 3 uses a weak probe and an approximate dispersion model.',17,grey)
s.append('</svg>')
Path('clockforce.svg').write_text('\n'.join(s))
subprocess.run(['rsvg-convert','clockforce.svg','-o','clockforce.png'],check=True)
