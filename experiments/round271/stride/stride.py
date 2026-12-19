import sys,json,itertools
from math import prod
from pathlib import Path
sys.path.insert(0,'../../round250/stress')
import core
from core import *
f0=shape(0)[2]**2/2
D=f0/.32
def neutral(r,b,e,p):
 k=K*e*e
 L=[sqrt(a/2)*(exp(1j*j*x)-1)for x in p for t,a in [(1,k),(s,1+K-k)] for j in [-t,t]]
 l=sum(abs(x)**2 for x in L)
 z,t,g=shape(l)
 return l,t,[z]+[g*x for x in L]
def box(x,m):
 return (1+2*sum(cos(j*x)for j in range(1,m//2+1)))/m
def trial(b,n):
 M2=4*D*K*sum(sin(pi*x/s)**2 for x in b)
 B=4*D*K*sum(sin(pi*x/s)**4 for x in b)
 L=4*D*K*sum(sin(2*pi*x/s)**2 for x in b)
 c=sqrt(f0*(1+K)/8)*s
 e=1/n;h=.2*e;k=K*e*e
 obs=[];expected=[];div=0
 for v in (0,.8):
  P=v*sqrt(M2/(1-v*v))
  t=next(i for i,x in enumerate(b)if x)
  p,q=[mode(0,0,e,[(sign*P*h/c if i==t else 0)+tau*x/s for i,x in enumerate(b)],sign)for sign in (1,-1)]
  T,d,*_=kernel(0,0,e,p,q)
  x=[tau*2*a/s for a in b]
  l,_,_=neutral(0,0,e,x)
  f=shape(l)[2]**2/(1+shape(l)[0])
  g=[1]+[sqrt(f/8*(k+(1+K-k)*(s*box(a,s))**2))for a in x]
  w=[a*z for a,z in zip(d,g)]
  W=sum(z*z for z in w[1:])
  C=[[z/(g[i]*g[j])+(((W if i==j else 0)-w[i]*w[j])/4 if i*j else 0)for j,z in enumerate(row)]for i,row in enumerate(T)]
  div=max(div,hypot(*(sum(a*z for a,z in zip(row,w))for row in C))/(hypot(*w)*hypot(*(a for row in C for a in row))))
  sig=(1,-1,-1,-1)
  A=2*sum(a*a*sig[i]*sig[j] for i,row in enumerate(C)for j,a in enumerate(row))-sum(C[i][i]*sig[i]for i in range(4))**2
  obs.append(A/(W-w[0]**2))
  expected.append((B+P*P)*(B+P*P+L)/L)
 return dict(b=b,obs=obs,limit=expected,error=max(abs(t/u-1)for t,u in zip(obs,expected)),div=div,change=obs[1]-obs[0],filtered=[(obs[1]-obs[0])*prod(box(a,r)**2 for a in x)for r in [3,5,15]])
out=[]
for s in (3,5,15):
 # sign reversals and permutations of spatial labels can be checked separately. Use full triples.
 core.features=neutral
 for n in (32,512):
  z=[trial(b,n)for b in itertools.product(range(-(s//2),s//2+1),repeat=3) if any(b)]
  row=dict(s=s,n=n,count=len(z),error=max(x['error']for x in z),div=max(x['div']for x in z),minimum=min(x['change']for x in z),max_after=[max(abs(x['filtered'][j])for x in z)for j in range(3)],example=next(x for x in z if x['b']==(0,0,1)))
  out.append(row)
  print({k:v for k,v in row.items()if k!='example'})
Path('results.json').write_text(json.dumps(out,indent=1))
