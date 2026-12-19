from rates import *
import numpy as np
for k,(s,A) in profiles.items():
 r=np.arange(0,400.01,.05);y=s(r);a=s(r,1)[:,0];x,p=y[:,0],y[:,1]
 D=np.loadtxt('D.txt')
 g=np.fft.fft(2*x+x*x)/5
 g2=sorted(np.linalg.eigvalsh(D))
 e=.5*(a*a+p*p).mean(1)+.125*(abs(g)**2*np.array([0,g2[1],g2[3],g2[3],g2[1]])).sum(1)
 from scipy.integrate import simpson
 print(k,'spline E',4*np.pi*simpson(e*r*r,x=r)+2*np.pi*A*A/400,'E/4pi−A',simpson(e*r*r,x=r)+.5*A*A/400-A)
for j in [*jobs(),*fine()]:
 d=np.load(name(j));assert all(np.isfinite(d[k]).all() for k in d.files)
print('checked finite',len(list(jobs()))+len(list(fine())))
rows=[{k:(v if k in ('rule','kind','p') else float(v)) for k,v in r.items()} for r in csv.DictReader(open('rates.csv'))]
def sub(rows,**kw):return [r for r in rows if all(r[k]==v for k,v in kw.items())]
def spread(rows,k='ratio'):
 print(k,min(r[k] for r in rows),max(r[k] for r in rows))
def unique(rows,**kw):
 r,=sub(rows,**kw)
 return r
main=sub(rows,rule='abelian',dt=.05,width=40,start=900)
for k in ['ratio','gradient','accel','amp','minimum','res','disp','vmax']:spread(main,k)
print('early');spread(sub(rows,rule='abelian',dt=.05,width=40,start=700,end=900))
print('wide');spread(sub(rows,rule='abelian',dt=.05,start=900))
print('unscaled');spread(sub(rows,rule='abelian',kind='unscaled',width=40,start=900))
print('phase');spread([r for r in rows if r['rule']=='abelian' and r['j'] and r['width']==40 and r['start']==900])
print('fine');spread(sub(rows,rule='abelian',dt=.025,width=40,start=900))
print('p D side coarse medium fine extrapolated delta-space dt ratio width-sensitivity')
for r in main:
 a=sub(rows,rule='abelian',start=900,p=r['p'],D=r['D'],side=r['side'],kind='pair',j=0)
 v=lambda **kw:unique(a,**kw)['ratio']
 c,b,f=[v(h=2,dt=h,width=40) for h in (.1,.05,.025)]
 print(r['p'],r['D'],r['side'],c,b,f,(4*f-b)/3,v(h=1.5,dt=.1,width=40)-c,(c-b)/(b-f),max(abs(v(h=2,dt=.05,width=w)-b) for w in (30,50)))
