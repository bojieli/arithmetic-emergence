from pathlib import Path
import numpy as np,csv
from html import escape
W,H=1110,604
out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter,Arial,sans-serif" fill="#16263d"><rect width="100%" height="100%" fill="#fbfaf7"/>']
def text(x,y,t,size=15,align='start',color='#16263d',weight=400):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" font-weight="{weight}" fill="{color}">{escape(str(t))}</text>')
def line(x,y,u,v,color='#dbddd9',width=1,dash=''):
 out.append(f'<path d="M{x},{y} L{u},{v}" fill="none" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>')
def curve(x,y,c,w,dash=''):
 out.append('<polyline stroke="'+c+'" stroke-width="'+str(w)+'" fill="none" stroke-linejoin="round" stroke-dasharray="'+(dash or 'none')+'" points="'+' '.join(f'{i:.2f},{j:.2f}' for i,j in zip(x,y))+'"/>')
def dot(x,y,c):
 out.append(f'<circle cx="{x}" cy="{y}" r="3.8" fill="{c}"/>')
text(45,48,'A dispersing packet can pass the clock test',29,weight=700)
text(45,78,'Weak mixed profile W   /   original interaction   /   h = 1.25, Δt = .05   /   energy and clock tracked separately',16,color='#53647a')
cases=[('A','Full kick','#15546c'),('B','Analytic boost','#178366'),('C','10% amplitude kick','#be4c2a')]
for i,(k,label,c) in enumerate(cases):
 x=[94,365,689][i]
 line(x,116,x+29,116,c,3)
 text(x+41,122,label,17,color=c,weight=600)
for col in [0,1]:
 x=[91,621][col];r=x+430;top=185;btm=487
 if col==0:lo,hi=-.05,1.12;xl,xh=0,900;ticks=[0,.2,.4,.6,.8,1];gate=.8
 else:lo,hi=-570,570;xl,xh=200,900;ticks=[-500,-250,0,250,500];gate=500
 X=lambda t:x+(t-xl)*(r-x)/(xh-xl);Y=lambda y:btm-(y-lo)*(btm-top)/(hi-lo)
 text(x,165,['Moving energy in radius 36 / initial','Clock residual in 100-unit windows, ppm'][col],18,weight=600)
 for y in ticks:
  line(x,Y(y),r,Y(y));text(x-11,Y(y)+5,f'{y:g}',14,'end')
 for y in ([gate] if col==0 else [-gate,gate]):line(x,Y(y),r,Y(y),'#8c6340',1.6,'6 5')
 for v in ([0,200,400,600,800,900] if col==0 else [200,400,600,800,900]):
  line(X(v),btm,X(v),btm+5,'#53647a')
  text(X(v),btm+23,v,14,'middle')
 for case,label,c in cases:
  if not col:
   e=np.load(f'compact/weak_motion_{case}_900_1.25_0.05.npz')['en'][1]
   curve(X(np.arange(len(e))*10),Y(e/e[0]),c,2.7)
  else:
   d=next(d for d in csv.DictReader(open('secondary.csv')) if d['case']==case and d['family']=='weak' and d['h']=='1.25' and d['dt']=='0.05')
   a=np.array([float(d[f'bin{i}']) for i in range(7)])
   u=X(250+100*np.arange(7));curve(u,Y(a),c,2.7)
   for i,j in zip(u,Y(a)):dot(i,j,c)
 text((x+r)/2,539,['Lab time','Window center'][col],15,'middle')
text(45,576,'Dashed limits mark 80% energy retention and ±500 ppm. The reduced packet also passes the amplitude and overlap gates.',15,color='#53647a')
Path('comparison.svg').write_text(''.join(out)+'</svg>')
