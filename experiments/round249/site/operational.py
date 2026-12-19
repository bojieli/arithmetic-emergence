"""R213 centered-launch cosine polynomials, through 120 ticks."""
from signals import *
from collections import Counter
import math,json
def mult(v,c):
 # Spectral x=.04λ, Y_n=g_n u_n, coefficients of (c−x)·v.
 y=[0.]*(len(v)+1)
 y[0]=(c-2*b0)*v[0]
 y[1]=2*v[0]
 for i in range(1,len(v)):
  y[i]+=v[i]*(c-1-g[(i+2)%4]/g[i%4])
  y[i-1]+=v[i];y[i+1]+=v[i]
 return y
def doubleT(v):
 a=1+b0;b=1+1/b0
 y=mult(mult(mult(mult(v,a),b),a),b)
 for j,x in enumerate(mult(mult(v,(a+b)/2),(a+b)/2)):y[j]-=4*x
 for j,x in enumerate(v):y[j]+=2*x
 return y
poly=[[1.],[x/2 for x in doubleT([1.])]]
for j in range(2,31):
 v=doubleT(poly[-1])
 for i,a in enumerate(poly[-2]):v[i]-=a
 poly.append(v)
scale=.64*((1+1/b0)/2)**2*(1+b0*b0)/2
def measure(u):
 y=[u[i]*g[i%4] for i in range(121)]
 cosines=[math.fsum(u*v for u,v in zip(y,p)) for p in poly]
 R=[]
 for t in (1,2,4,8):
  w=[(2 if j else 1)*math.exp(-scale*j*j/(4*t)) for j in range(31)]
  R.append(math.fsum(a*b for a,b in zip(cosines,w))/math.fsum(w))
 x,z=[math.log2(R[i]/R[i+2]) for i in range(2)]
 d=round(x)
 return x,z,d if d>0 and max(abs(x-d),abs(z-d))<=.45 else None
if __name__=='__main__':
 bank,H,large=matrix()
 pred={tuple(map(int,k[:4])):measure(u)for k,u in zip(rows('key.txt'),rows('record.txt')) if k[4]==0 and k[2] in W}
 for d in D:
  a=[v for k,v in pred.items() if k[0]==d]
  print('d',d,'decisions',Counter(x[2]for x in a),'ranges',[(min(x[j]for x in a),max(x[j]for x in a)) for j in (0,1)])
 for key,y in large.items():
  d,r,w,b=key
  print(d,r,'original',*pred[d,r,24,b],'fivefold',*measure(y))
 with open('slopes.json','w') as out:json.dump([[list(k),v] for k,v in pred.items()],out)
