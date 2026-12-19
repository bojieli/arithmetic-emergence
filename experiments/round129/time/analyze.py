from symbol import *
import math,json
from pathlib import Path
def read(file):return json.loads(Path(file+'.json').read_text())
cl=read('clocks');rr=read('rays')
# Verify exact transfer using the full four-tick matrix and gradients by centered differences.
errs=[];errs2=[]
for x in cl:
 if not x['ok']:continue
 d=x['d'];s=x['s'];b=x['b'];law=x['law'];p=x['p'];F=x['F']
 l,_,j,_=wave(d,p,law);gap=gap1 if s=='r1'else gap2
 l+=gap/d**2;j+=gap/d**2
 z=dispersion(d,s,p,F,b,law)
 t=1-l/C if s=='nx' else 1
 a0,b0,a1,b1=1.,0.,0.,1.
 for g,A in [(g0,X0),(g1,Y0),(g1,Y0),(g0,X0)]:
  stiff=l+t*t*(-2*gamma*(F*g)/hypot(1,F*g)*j+(5*b*(F*g/d)**4 if s=='nx'else 0))
  m=A-.04*stiff
  a0,b0,a1,b1=m*a0-a1,m*b0-b1,a0,b0
 errs.append(abs(2*cos(.8*z[0]/d)-a0-b1))
 def wt(r):return dispersion(d,s,r,F,b,law)[0]
 u=1e-4
 errs2.append(abs(z[1]-(8*(wt(p+u)-wt(p-u))-wt(p+2*u)+wt(p-2*u))/(12*u)))
print('trace and velocity',max(errs),max(errs2))
pairs={(x['d'],x['r'],x['key'],x['law'],x['s'],x['b']):x for x in cl}
rows=[]
for (d,r,key,law,s,b),x in pairs.items():
 if s!='nx' or b!=1 or not x['ok']:continue
 ref=pairs[d,r,key,law,'r2',1]
 off=pairs[d,r,key,law,'nx',0]
 rows.append(dict(d=d,r=r,key=key,law=law,difference=x['ratio']-ref['ratio'],isolated=x['ratio']-off['ratio']))
print('number unrecorded',sum(not x['ok']for x in cl),len(cl))
for key in ['.01','root']:
 for d in [1,8,64,1024]:
  print(d,key,[x['difference']for x in rows if x['d']==d and x['key']==key and x['law']=='blend'])
print('ray weak worst',max(abs(x['theta']/x['linear']-1)for x in rr if x['A']==1e-6))
print('ray reversal',max(x['reversal']for x in rr))
print('weak ray control',max(abs(x['theta']/x['linear']-1)for x in rr if x['A']==.01 and x['b']==0))
deflection=[]
f0=4*K0/(25*(1+K0))
E6=(g0**6+g1**6)/2
for x in rr:
 if x['law']!='blend' or x['b']!=1 or x['A']!=.01:continue
 d=x['d'];p=x['p'];A=x['A']
 c2=free*(1+K0)
 attraction=gamma*R0*f0*A*sqrt(2*pi/math.e)
 repulsion=10*Hfast*E6*A**4*math.exp(-2)*sqrt(pi/2)/c2
 zero=sqrt(repulsion/attraction)
 pred=(repulsion/p**2-attraction)/d**2
 deflection.append(dict(d=d,p=p,A=A,pred=pred,theta=x['theta'],threshold=zero))
 if d in [8,64,1024]and p in [.1,1]:print('asymp',deflection[-1])
Path('summary.json').write_text(json.dumps(dict(trace=max(errs),group=max(errs2),pair=rows,asymp=deflection),indent=1))
