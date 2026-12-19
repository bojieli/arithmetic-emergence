"""Independent first-contact formula and noiseless alias checks."""
from math import pi,sqrt
import subprocess,tempfile,json,cmath
from pathlib import Path
import bound
delta=2*pi/5
def generate():
 for L in [12,24]+list(range(36,217,12))+[300,420]:
  for a in range(5):
   for b in range(5):
    for q in [-2,-1,0,1,2]:
     for r in range(4):
      i=1+r+4*(q+2)+20*(b+5*(a+5*L))
      u=i*sqrt(2)%(2*pi)
      v=i*sqrt(7)%(2*pi)
      w=i*sqrt(13)%(5*L)
      yield 'normal',(L,a,b,q,7,u,v,w,0,0)
      if L==60 and q==1:
       yield 'pilot slip',(L,a,b,q,7,u,v,w,delta,0)
       yield 'independent',(L,a,b,q,7,u,v,w,i*sqrt(3)%(2*pi),i*sqrt(5)%(2*pi))
      if L>=36 and r==0 and q==1:
       for mask in range(1,7):yield f'mask{mask}',(L,a,b,q,mask,u,v,w,0,0)
def check():
 records=list(generate())
 with tempfile.TemporaryDirectory() as d:
  exe=d+'/contact'
  subprocess.run(['c++','-O3','-std=c++17','contact.cpp','-o',exe],check=True)
  raw=''.join(' '.join(map(str,row))+'\n' for _,row in records)
  rr=subprocess.check_output([exe],text=True,input=raw).splitlines()
 assert len(records)==len(rr)
 cert=bound.universal()
 lengths={L:bound.fixed(L) for L in {r[0] for _,r in records} if L>=36}
 out={}
 for (what,(L,a,b,q,mask,alpha,beta,origin,rp,rm)),line in zip(records,rr):
  x=list(map(float,line.split()))
  z=[complex(*x[i:i+2]) for i in [0,2,4]]
  mag=list(map(abs,z))
  h=.0005*.04**next(k for k in range(1,6) if 2*k%5==b)
  target=q*a*b*delta-2*(rp+rm)
  phase=cmath.phase(z[0]**2*(z[1]*z[2]).conjugate())
  err=abs(cmath.phase(cmath.exp(1j*(phase-target))))
  active=min(mag)>1e-11
  ratio=min(mag)/max(mag)
  gate=active and ratio>.5
  hit=active and round(phase/delta)%5==q*a*b%5
  nominal=[(1 if mask & (1<<c) else 0)*h*cmath.exp(1j*(2*alpha-beta-4*q*col*next(k for k in range(1,6) if 2*k%5==b)*delta+2*shift+2*pi*j*origin/L)) for c,(col,j,shift) in enumerate([(a,1,0),(20,13,rp),(35,-11,rm)])]
  alias=sum(abs(k-m)/h for k,m in zip(z,nominal))
  o=out.setdefault(L,{}).setdefault(what,dict(total=0,active=0,ratio_gate=0,product=0,worst_error=0,min_ratio=1,max_ratio=0,max_alias=0))
  o['total']+=1
  o['active']+=active
  o['ratio_gate']+=gate
  o['product']+=hit
  o['min_ratio']=min(o['min_ratio'],ratio)
  o['max_ratio']=max(o['max_ratio'],ratio)
  o['max_alias']=max(o['max_alias'],alias)
  if mask==7:o['worst_error']=max(o['worst_error'],err)
  if L>=36:
   assert alias<=cert['alias_sum'] and gate==(mask==7)
   if mask==7:assert err<=lengths[L]['angle']
   if what=='normal':assert hit
 return dict(certificate=cert,fixed=lengths,observed=out)
if __name__=='__main__':
 r=check()
 out=r['observed']
 for L in out:print(L,out[L]['normal'])
 print('controls',out[60])
 Path('results.json').write_text(json.dumps(r,indent=2)+'\n')
