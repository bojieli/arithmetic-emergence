from dynamics import *
from random import Random
def estimate(u,theta):
 a=2*cos(2*theta)
 f=lambda m:(u[m-1]-a*u[m]+u[m+1])/(2-a)
 return (f(len(u)-2)-f(1))/(len(u)-3)
def phasecycle(z):
 return complex(z[1]-z[3],z[2]-z[0])*.5
@lru_cache(None)
def acquire(r,n,p,q,g,N):
 info,d=create(r,n,p,q)
 data=[]
 for j in range(4):
  ts=trajectory(info,d,j*pi/2,g,N)
  data.append([abs(x[1][0][1])**2 for x in ts])
 theta=info[0][0]
 c=phasecycle([estimate(z,theta)for z in data])
 a=phasecycle([(z[-1]-z[0])/N for z in data])
 bound=sqrt(2)*2*(2+2*abs(cos(2*theta)))/(N-2)/(2-2*cos(2*theta))
 return a,c,bound
def loop(r,n,a,b,N,g=.002):
 target=features(r,0,1/n,(0,0,0))[0]+3.90*(1+K-K/n**2)
 v=[at(r,n,delta*x/3,delta*y/3,target) for x,y in box(a,b,3)]
 z=[acquire(r,n,p,q,g,N)for p,q in zip(v,v[1:]+v[:1])]
 ref=exp(1j*tau*pow(r,-1,5)*a*b/5)
 def err(k):return abs(prod(phase(x[k])for x in z)-ref)
 # If an edge has relative error u<=.5 then its phase error <=2u. Allocate .0009 radians to noise.
 margin=.0009/(2*sum(k/abs(c)for _,c,k in z))
 return dict(r=r,n=n,a=a,b=b,N=N,naive=err(0),corrected=err(1),contrast=min(abs(x[1])for x in z),allowance=margin)
if __name__=='__main__':
 rows=[loop(r,n,a,b,N) for r in (1,-1,2,-2)for n in (2,8)for a,b in [(1,2),(2,3),(4,3)]for N in (17,49)]
 for N in [17,49]:
  z=[x for x in rows if x['N']==N]
  print(N,max(x['naive']for x in z),max(x['corrected']for x in z),min(x['contrast']for x in z),min(x['allowance']for x in z))
 Path('intensity.json').write_text(json.dumps(rows,indent=1))
