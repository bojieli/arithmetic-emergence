from pathlib import Path
import json,math,subprocess
def get(name):return json.loads(Path(name+'.json').read_text())
rows=get('results')['rows'][:16]
pred=get('derivatives')['predictions'][:16]
ink='#102d46';grey='#48637b';teal='#00776b';rust='#ac3e17';paper='#fafbf8';blue='#365eb2';grid='#cad7de'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="870"><rect width="100%" height="100%" fill="{paper}"/>']
def label(x,y,z,n=18,c=ink,weight=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{n}" font-weight="{weight}" text-anchor="{align}" fill="{c}">{z}</text>')
def line(pts,c,w=3,dash=''):
 v=' '.join(str(x)+','+str(y) for x,y in pts)
 s.append(f'<polyline points="{v}" stroke="{c}" stroke-width="{w}" fill="none" stroke-dasharray="{dash or "none"}"/>')
def dots(pts,c,r=4):
 for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def chart(x,y,title,lo,hi,ticks,xt,xmin,xmax,labels=None):
 label(x-20,y-48,title,22,ink,700)
 tx=lambda v:x+(v-xmin)*525/(xmax-xmin)
 ty=lambda v:y+187*(1-(v-lo)/(hi-lo))
 for i in ticks:
  line([(x,ty(i)),(x+525,ty(i))],grid if i else '#8c9ba7',1.2)
  label(x-12,ty(i)+6,i,15,grey,400,'end')
 for i,txt in zip(xt,labels or xt):label(tx(i),y+210,txt,16,grey,400,'middle')
 return lambda vals:[(tx(i),ty(z)) for i,z in vals]
label(50,55,'Exchanging wavelengths reverses the clock response',36,ink,700)
label(52,91,'Two harmonics travel together. Their relative phase is twice the first harmonic’s phase minus the second’s.',21,grey)
tm=[0,16,32,48,64]
for x,key,ymin,ymax,ticks,title in [(90,'phase',-3,12,[-3,0,3,6,9,12],'1    Phase change on the original path  (µrad)'),(745,'tracked',-6,30,[-5,0,5,10,15,20,25,30],'2    Phase change on the shifted path  (µrad)')]:
 pt=chart(x,186,title,ymin,ymax,ticks,tm,0,64)
 for i,col in enumerate([teal,rust]):
  line(pt([(j*1.6,v*1e6) for j,v in enumerate(rows[i]['clock']['wide'][key])]),col,3.4)
  dots(pt([(j*1.6,v*1e6) for j,v in enumerate(pred[i]['clock']['wide']['fixed' if key=='phase' else 'shifted']) if j%5==0]),col,4.4)
 label(x,166,'Short first',17,teal,700);label(x+135,166,'Long first',17,rust,700);label(x+515,166,'time →',17,grey,400,'end')
pt=chart(90,527,'3    Inferred metric coefficient  × 100,000',0,20,[0,5,10,15,20],[1,4,8,12,16],.5,16.5)
label(90,508,'Short wave',17,teal,700);label(235,508,'Long wave',17,rust,700);label(605,508,'trial →',17,grey,400,'end')
for i,r in enumerate(rows,1):
 vals=[r['components'][r['case']['pair'].index(letter)]['wide']['inferred_metric']*1e5 for letter in ('H','L')]
 line(pt([(i,vals[0]),(i,vals[1])]),'#b5c4cd',2)
 for y,c in zip(vals,[teal,rust]):dots(pt([(i,y)]),c,5)
pt=chart(745,527,'4    Predicted phase change  (µrad)',-4,14,[-3,0,3,6,9,12],[-2,0,2,4,6,8,10,12],-3,12)
label(745,508,'Prior metric',17,rust,700);label(891,508,'Wave theory',17,blue,700);label(1260,508,'measured µrad →',17,grey,400,'end')
line(pt([(-3,-3),(12,12)]),grey,1.5,'7 5')
for i,r in enumerate(rows):
 q=r['clock']['wide'];v=q['fixed']*1e6
 dots(pt([(v,q['pred']['fixed']['metric']*1e6)]),rust,4.5)
 dots(pt([(v,pred[i]['clock']['wide']['fixed'][-1]*1e6)]),blue,4)
label(50,800,'The same field gives incompatible clock shifts for the two wavelengths in each trial.',22,ink,700)
label(50,837,'Top panels show matched speed 0.49. Lines show nonlinear data. Dots show predictions from the zero-source expansion.',19,grey)
s.append('</svg>')
Path('clocks.svg').write_text('\n'.join(s))
subprocess.run(['rsvg-convert','clocks.svg','-o','clocks.png'],check=True)
