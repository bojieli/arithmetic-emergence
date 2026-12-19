"""Independent continuum linear estimate including spatially extended pulse overlap."""
import numpy as np,csv
from run import area,name
from numpy.polynomial import Polynomial as poly
c=np.sqrt(.95)
S=poly([0,0,0,10,-15,6])
m1=np.sqrt((1-np.cos(2*np.pi/5))/4)
mc=np.sqrt(np.linalg.eigvalsh((np.diag(4-2*np.cos(2*np.pi*np.arange(5)/5))-np.roll(np.eye(5),1,axis=1)-np.roll(np.eye(5),-1,axis=1))/8)[0])
def calc(t,r,h,n=256):
 x=np.arange(-400,400,h)
 b=r-1
 H=2*b*S+b*b*S*S
 K=H.integ()
 y=np.clip((c*t-x-96)/32,0,2)
 z=np.minimum(y,2-y)
 D=16*np.where(y>1,2*K(1)-K(z),K(z))
 T=t+D/c;X=x-D
 rho2=1+H(z)
 amp=(rho2+1)/2;mix=(1-rho2)/2
 k=np.arange(n)*(.8/n)
 wf=np.exp(-.5*(12*k)**2)
 wf[0]*=.5
 e=np.zeros_like(x)
 for start in range(0,len(x),128):
  sl=slice(start,start+128)
  arg=X[sl,None]*k
  a=np.cos(arg)*wf
  g=-np.sin(arg)*wf*k*c
  for m in (m1,mc):
   w=np.sqrt(m*m+c*c*k*k)
   v=T[sl,None]*w
   ct=np.cos(v);st=np.sin(v)
   l=ct-1j*(m/w)*st
   qt=(a*(-w*st-1j*m*ct)).sum(1)
   qx=(g*l).sum(1)
   q=(a*l).sum(1)
   e[sl]+=abs(amp[sl]*qt+mix[sl]*qx)**2+abs(mix[sl]*qt+amp[sl]*qx)**2+rho2[sl]*m*m*abs(q)**2
 center=32*area(r)
 return np.sum(x*e)/np.sum(e),e[abs(x-center)<24].sum()/np.sum(e)
if __name__=='__main__':
 out=[]
 for r in (.8,1.25):
  for t in (200,216,224,232,240,248,256):
   p,d=calc(t,r,.125)
   w,l=calc(t,r,.25,320)
   print(r,t,p,d,w,l,flush=True)
   assert abs(p-w)<1e-7
   a=name(.125,.0625,r,0)
   if a.exists():
    z=np.load(a)['q'][4*t]
    out.append(dict(r=r,t=t,ideal=32*area(r),center=p,measured=z[16],diff=z[16]-p,ret=d,actual=z[17],gap=z[17]-d))
 if len(out)==14:
  with open('dispersion.csv','w') as f:
   wr=csv.DictWriter(f,fieldnames=out[0]);wr.writeheader();wr.writerows(out)
