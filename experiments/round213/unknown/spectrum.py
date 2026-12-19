from math import cos,sin,tau,hypot,atan2
from collections import Counter
import json
from pathlib import Path
def modes(j,q,m):
 theta=tau*j/4
 if m==0:return [4-2*cos((theta+tau*l)/5)-2*cos(tau*q/10)for l in range(5)]
 # Real symmetric 10-dimensional representation of the 5 by 5 Hermitian block.
 h=[[0j]*5 for _ in range(5)]
 for x in range(5):
  h[x][x]=4-2*cos(tau*(q/10+m*x/5))
  h[x][(x+1)%5]=-1 if x<4 else -complex(cos(theta),sin(theta))
  h[(x+1)%5][x]=h[x][(x+1)%5].conjugate()
 a=[[0.]*10 for _ in range(10)]
 for x in range(5):
  for y in range(5):
   a[x][y]=a[x+5][y+5]=h[x][y].real
   a[x+5][y]=h[x][y].imag;a[x][y+5]=-h[x][y].imag
 for _ in range(1000):
  err,i,l=max((abs(a[i][l]),i,l)for i in range(10)for l in range(i))
  if err<1e-14:break
  u,v,w=a[i][i],a[l][l],a[i][l]
  alpha=.5*atan2(2*w,u-v);s,c=sin(alpha),cos(alpha)
  for k in range(10):
   if k in (i,l):continue
   x,y=a[k][i],a[k][l]
   a[k][i]=a[i][k]=x*c+y*s
   a[k][l]=a[l][k]=-x*s+y*c
  a[i][i]=u*c*c+2*w*c*s+v*s*s
  a[l][l]=u*s*s-2*w*c*s+v*c*c
  a[i][l]=a[l][i]=0
 assert err<1e-14
 diag=sorted(a[i][i]for i in range(10))
 assert max(abs(x-y)for x,y in zip(diag[::2],diag[1::2]))<1e-12
 return [(x+y)/2 for x,y in zip(diag[::2],diag[1::2])]
def spectrum():
 groups={}
 for j in range(4):
  for q in range(10):
   for m in range(5):
    for eig in modes(j,q,m):
     a=4-2*round(cos(tau*j/4))-2*(-1)**q
     key=(round(eig,10),a,j%2)
     groups.setdefault(key,[]).append(eig)
 out=[]
 for (_,a,p),v in groups.items():
  assert max(v)-min(v)<1e-12
  out.append([sum(v)/len(v),a,p,len(v)])
 assert sum(a[-1]for a in out)==1000
 return out
if __name__=='__main__':
 z=spectrum();print('transverse spectral groups',len(z))
 Path('modes.json').write_text(json.dumps(z,separators=(',',':')))
