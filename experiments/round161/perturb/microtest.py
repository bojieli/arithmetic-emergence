"""Direct unfurled small-grid finite-difference check, pure Python 3."""
from cmath import exp
from math import sin,cos,log,pi,sqrt
import json
from pathlib import Path
n=10;N=n**3
K=.20890894205034952;C=12*(1+K)
phase=[exp(2j*pi*i/5) for i in range(5)]
def nbr(i,r):
 x=i%n;y=i//n%n;w=i//n//n
 return ((i-x+(x+r)%n,0),(i+n*((y+r)%n-y),(r*x)%5),(i+n*n*((w+r)%n-w),0))
def graph(a,b,d):return [[(j,k,h) for r,h in ((1,a),(-1,a),(d,b),(-d,b)) for j,k in nbr(i,r)] for i in range(N)]
L=graph(K,1.,5)
fp=[-.8+.2*log([84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914][i%4]) for i in range(10)]
src=[.12*exp(1j*.141*i)*(.7+.3*cos(.23*i)) for i in range(N)]
det=[.08*exp(1j*.032*i)*(1.+.4*sin(.71*i)) for i in range(N)]
def lift(a,h):return [[(z*phase[h*j%5]).real for j in range(5)] for z in a]
def prev(a,h):return [z*exp(.13j*h) for z in a]
def filt(a):
 return [v-sum(t*(v-a[j]) for j,k,t in L[i])/C for i,v in enumerate(a)]
def full(g,active,E):
 q=lift(src if active else [0]*N,1);p=lift(prev(src,1) if active else [0]*N,1)
 for tick in range(10):
  if tick==4:
   for h,u in ((q,det),(p,prev(det,2))):
    for i,x in enumerate(lift(u,2)):
     for k in range(5):h[i][k]+=x[k]
  mu=[sum(v)/5 for v in q];S=filt(mu);B=[s/sqrt(1+s*s) for s in S]
  a=[[x+S[i]-mu[i] for x in v] for i,v in enumerate(q)]
  F=[];Z=[]
  for i,v in enumerate(a):
   forces=[];sq=0.
   for z,az in enumerate(v):
    t=0.
    for j,k,w in E[i]:
     d=az-a[j][(z+k)%5]
     t+=w*(B[i]+B[j])*d;sq+=.5*w*d*d
    forces.append(t)
   mean=sum(forces)/5
   Z.append(g*(mean+sq/5/(1+S[i]*S[i])**1.5)-S[i]**5)
   F.append([g*(u-mean) for u in forces])
  G=filt(Z)
  for i,v in enumerate(q):
   for z,vz in enumerate(v):
    lap=sum(w*(vz-q[j][(z+k)%5]) for j,k,w in L[i])
    p[i][z]=2*vz-p[i][z]+.04*(fp[tick]*vz-lap+F[i][z]+G[i])
  q,p=p,q
 return [sum(x)/5 for x in q],[.4*sum(phase[-2*k%5]*v for k,v in enumerate(x)) for x in q]
def diff(g,E):
 a=full(g,True,E);b=full(g,False,E)
 return [[u-v for u,v in zip(X,Y)] for X,Y in zip(a,b)]
def approx(E):
 q=src;prevq=prev(src,1)
 m=[0.]*N;old=m
 r=[0j]*N;last=r
 p=det;prevp=prev(det,2)
 for tick in range(10):
  def step(a,b,h,force=None):
   return [2*v-b[i]+.04*(fp[tick]*v-sum(w*(v-a[j]*(phase[k*h%5] if h else 1.)) for j,k,w in L[i])+(force[i] if force else 0)) for i,v in enumerate(a)]
  src1=[.25*sum(w*abs(v-q[j]*phase[k])**2 for j,k,w in E[i]) for i,v in enumerate(q)]
  if tick>=4:
   s=filt(m)
   term=[sum(w*(s[i]+s[j])*(v-p[j]*phase[2*k%5]) for j,k,w in E[i]) for i,v in enumerate(p)]
   r,last=step(r,last,2,term),r
   p,prevp=step(p,prevp,2),p
  m,old=step(m,old,0,filt(src1)),m
  q,prevq=step(q,prevq,1),q
 return m,r
def compare(E):
 target=approx(E)
 z={}
 for g in (.16,.08,.04,.02):
  a=diff(g,E)
  z[str(g)]=[max(abs(x/g**(h+1)-y) for x,y in zip(a[h],target[h])) for h in range(2)]
 b=diff(-g,E)
 parity=max(abs(x-(-1)**(h+1)*y) for h in range(2) for x,y in zip(a[h],b[h]))
 seq=list(z.values())
 rates=[(u[0]/v[0],u[1]/v[1]) for u,v in zip(seq,seq[1:])]
 return dict(errors=z,ratios=rates,parity=parity,passed=parity<1.e-12 and all(3.5<k<4.5 for r in rates for k in r))
if __name__=='__main__':
 out=[compare(E) for E in (L,graph(.8*K,.2*K,4))]
 Path('microtest.json').write_text(json.dumps(out,indent=2)+'\n')
 print(out)
