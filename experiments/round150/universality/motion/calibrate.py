import sys,json,subprocess
from pathlib import Path
from math import sin,cos,acos,pi,sqrt
sys.path.insert(0,str(Path('../../../round119/delayed').resolve()))
from cases import fp,design,K
def wave(p,d,r,high):
 k=K/d**2;h=1+K-k
 lam=design(r,False)[0]/d**2+4*k*sin(.1*p/d)**2+4*h*sin(.5*p/d)**2
 if high:lam=12*(1+K)-lam
 u,t,v,w=1.,0.,0.,1.
 for j in range(4):
  g=2+.04*(fp(j)-lam)
  u,t,v,w=g*u-v,g*t-w,u,t
 theta=acos((u+w)/2)
 return (cos(theta)-u)/t,-sin(theta)/t,theta*d/.8
if __name__=='__main__':
 args=''.join(' '.join(map(str,[d,r,*design(r,False)[4]]))+'\n' for d in (1,2) for r in (1,2))
 out={}
 for row in subprocess.check_output([sys.argv[1]],input=args,text=True).splitlines():
  d,r,n,a,b=map(float,row.split());r=int(r);d=int(d)
  k=K/d**2;h=1+K-k
  c=sqrt(.04*(k+25*h))
  def speed(p):
   _,im,_=wave(p,d,r,False)
   return .04*(k*a*sin(.2*p/d)+5*h*b*sin(p/d))/im
  for pct in (0,25,-25,50,-50,99):
   high=pct==99
   target=0 if high else pct*c/100
   l=0.;u=.7
   for _ in range(64):
    p=(l+u)/2
    if speed(p)<abs(target):l=p
    else:u=p
   p=0 if target==0 else p*(1 if pct>0 else -1)
   re,im,omega=wave(p,d,r,high)
   assert abs(speed(p)-target)<1e-12
   out[f'{d}/{r}/{pct}']=dict(p=p,velocity=target,re=re,im=im,omega=omega,overlaps=[a,b])
   print(d,r,pct,p,target,omega)
 Path('launches.json').write_text(json.dumps(out,indent=1))
