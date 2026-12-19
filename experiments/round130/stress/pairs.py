"""Staggered symmetric source. One ordered plane-wave pair per record."""
from math import sin,cos,asin,sqrt,pi,hypot
from pathlib import Path
import json,sys
K0=.20890894205034952
h=.2
def weights(e):return K0*e*e,1+K0-K0*e*e
def f5(x):return x*(x*x-5*x+5)**2
def divpoly(c,x,y):
 return sum(c[i]*sum(x**j*y**(i-1-j) for j in range(i)) for i in range(1,len(c)))
def d5(x,y):return divpoly([0,25,-50,35,-10,1],x,y)
def cov(a,dt=h):return [2*sin(x/2)/(dt if i==0 else 1) for i,x in enumerate(a)]
def sq(a,dt=h):return [x*x for x in cov(a,dt)]
def plus(a,b,s=1):return [x+s*y for x,y in zip(a,b)]
def spatial(k,e):
 K,H=weights(e)
 return sum(4*K*sin(z/2)**2+4*H*sin(5*z/2)**2 for z in k)
def neutral(k,e,sign=1):
 omega=2*asin(h*sqrt(spatial(k,e))/2)/h
 return [-sign*h*omega,*k]
def J(a,b,e):
 K,H=weights(e)
 return [v*(-1 if i==0 else K+H*d5(x,y)) for i,(v,x,y) in enumerate(zip(cov(plus(a,b,-1)),sq(a),sq(b)))]
def outer(j):
 return [[u*v/4 for v in j] for u in j]
def div(k,T):
 return [sum(x*y for x,y in zip(k,c)) for c in zip(*T)]
def sample(a,b,e,label):
 p=plus(a,b)
 k=cov(p)
 T=outer(J(a,b,e))
 K,H=weights(e)
 return dict(label=label,e=e,K=K,H=H,h=h,phase_a=a,phase_b=b,omega=-(p[0])/h,
             theta=p[1:],k=k,T=T,divergence=div(k,T),shell=spatial(p[1:],e)-k[0]**2)
def main():
 rows=[]
 for e in [1,.25,.03125]:
  a=neutral([.13,-.24,.09],e)
  b=neutral([-.05,.21,.1],e)
  for lab,q in [('sum',b),('difference',[-x for x in b]),('stationary',neutral([-.13,.24,.09],e,-1)),('diagonal',[-x for x in a]),('off_shell',[b[0]+.03,*b[1:]])]:
   if lab=='stationary':q=neutral([.24,-.13,-.09],e,-1)
   rows.append(sample(a,q,e,lab))
 Path('sources.json').write_text(json.dumps(rows,indent=1)+'\n')
 for row in rows[:5]:print(row['label'],row['k'],hypot(*row['divergence']),row['shell'])
if __name__=='__main__':main()
