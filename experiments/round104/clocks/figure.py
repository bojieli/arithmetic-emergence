from pathlib import Path
import json,math,subprocess
read=lambda name:json.loads(Path(name+'.json').read_text())
data=read('results');rows=data['rows'][:12];plane=read('plane');other=read('squared')
ink='#102d46';grey='#48637b';teal='#00776b';rust='#ac3e17';paper='#fafbf8';blue='#365eb2';grid='#cad7de'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="880"><rect width="100%" height="100%" fill="{paper}"/>']
def label(x,y,z,n=18,c=ink,weight=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{n}" font-weight="{weight}" text-anchor="{align}" fill="{c}">{z}</text>')
def line(pts,c,w=3,dash=''):
 v=' '.join(str(x)+','+str(y) for x,y in pts)
 s.append(f'<polyline points="{v}" stroke="{c}" stroke-width="{w}" fill="none" stroke-dasharray="{dash or "none"}"/>')
def dots(pts,c,r=4):
 for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def chart(x,y,title,lo,hi,ticks,xt,xmin,xmax,labels=None):
 label(x-20,y-48,title,21,ink,700)
 tx=lambda v:x+v*525
 ty=lambda v:y+187*(1-(v-lo)/(hi-lo))
 for i in ticks:
  line([(x,ty(i)),(x+525,ty(i))],grid,1.2);label(x-12,ty(i)+6,i,15,grey,400,'end')
 def f(t):return tx((t-xmin)/(xmax-xmin))
 for i,txt in zip(xt,labels or xt):label(f(i),y+210,txt,16,grey,400,'middle')
 return lambda vals:[(f(i),ty(z)) for i,z in vals]
label(50,55,'Longer wavelengths leave a measurable clock difference',36,ink,700)
label(52,91,'The comparison uses harmonic 1 divided by harmonic 2. A common fractional clock shift would give a ratio of one.',20,grey)
R=data['forecast']['ratio']
pt=chart(90,186,'1    Extended modes at a fixed detector',.96,1.42,[1,1.1,1.2,1.3,1.4],range(6),0,5,[160,320,640,1280,2560,5120])
label(90,166,'Standing',16,teal,700);label(208,166,'One period',16,blue,700);label(610,166,'sites →',16,grey,400,'end')
for y,color in [(1,rust),(R,ink)]:line(pt([(0,y),(5,y)]),color,1.8,'6 5')
for integer,col in enumerate([teal,blue]):
 pairs=[r for r in plane['rows'] if r['scale']==.04 and int(r['q']>0)==integer]
 v=pt([(i,r['ratio']) for i,r in enumerate(pairs)])
 line(v,col);dots(v,col,4)
pt=chart(745,186,'2    Localized clocks on the same trajectory',.96,1.46,[1,1.1,1.2,1.3,1.4],[0,.125,.25,.5],0,.5)
label(745,166,'Box 72',16,teal,700);label(846,166,'96',16,blue,700);label(906,166,'120',16,rust,700);label(1260,166,'speed →',16,grey,400,'end')
for y in (1,R):line(pt([(0,y),(.5,y)]),ink,1.8,'6 5')
for i,col in enumerate([teal,blue,rust]):
 v=pt([(q['case']['target'],q['wide']['end']['ratio']) for q in rows[i*4:i*4+4]])
 line(v,col);dots(v,col,4)
pt=chart(90,527,'3    Which quantity is closer to equal?',.9,1.5,[.9,1,1.1,1.2,1.3,1.4,1.5],[1,4,8,12],.5,12.5)
label(90,508,'Fractional shift',16,rust,700);label(250,508,'Squared frequency shift',16,teal,700);label(610,508,'trial →',16,grey,400,'end')
line(pt([(.5,1),(12.5,1)]),ink,1.8,'6 5')
for i,q in enumerate(rows,1):
 a=q['wide']['end']['ratio'];b=other['rows'][i-1]['ratio']
 line(pt([(i,a),(i,b)]),grid,2);dots(pt([(i,a)]),rust,5);dots(pt([(i,b)]),teal,5)
label(725,479,'4    Clock pairs consistent with one coefficient',21,ink,700)
for j,(txt,n,col) in enumerate([('Fractional shift, 20% tolerance',data['primary']['wide']['end']['ok20_common'],rust),('Fractional shift, 5% tolerance',data['primary']['wide']['end']['ok05_common'],rust),('Squared frequency shift, 5% tolerance',other['passes5'],teal)]):
 y=529+80*j
 label(745,y,txt,18,ink,600);label(1270,y,str(n)+' of 12',18,col,700,'end')
 line([(745,y+22),(1270,y+22)],grid,15)
 if n:line([(745,y+22),(745+525*n/12,y+22)],col,15)
label(50,806,'At rest the predicted sensitivity ratio is %.4f. The upper dashed line shows this value in both top panels.'%R,20,ink,700)
label(50,844,'The two quantities in panel 3 use the same localized phase data after accounting for each packet’s sampled field.',18,grey)
s.append('</svg>')
Path('limits.svg').write_text('\n'.join(s))
subprocess.run(['rsvg-convert','limits.svg','-o','limits.png'],check=True)
