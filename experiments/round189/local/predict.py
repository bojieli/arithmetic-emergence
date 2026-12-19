from svd import svd
from pathlib import Path
from array import array
from itertools import product
import math,cmath,json,subprocess as sp,tempfile
delta=math.tau/5
labels=list(product([1,2],range(5),range(5)))
panels=['one','three','row','nine','full']
target=[cmath.exp(1j*delta*(a*b%5)) for _,a,b in labels]
def dot(u,v):return math.fsum(x*y for x,y in zip(u,v))
def fit(traces):
 rows=[[z.real for z in t]for t in traces]+[[z.imag for z in t]for t in traces]
 y=[v.real for v in target]+[v.imag for v in target]
 s,U,V=svd(rows);rank=sum(x>s[0]*1e-12 for x in s)
 w=[0.]*len(traces[0]);opts=[]
 for j in range(rank):
  coef=dot(y,U[j])/s[j]
  w=[z+coef*v for z,v in zip(w,V[j])]
  pred=[dot(row,w) for row in rows]
  err=max(abs(complex(pred[k],pred[k+50])-target[k])for k in range(50))
  scale=sum(map(abs,w))
  opts.append(dict(rank=rank,keep=j+1,cond=s[0]/s[j],err=err,l1=scale,l2=math.hypot(*w),cost=err+scale*1e-7,w=w))
 best=min(opts,key=lambda r:r['cost'])
 best.update(s=s,fullerr=opts[-1]['err'],fullnorm=opts[-1]['l1'])
 return best
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/predict'
  sp.run(['c++','-std=c++17','-O3','theory.cpp','-o',exe],check=True)
  launch,W=json.load(open('launch.json'))
  x=array('d',sp.check_output([exe],input=' '.join(map(str,W)).encode()))
  assert len(x)==50*200*5*2
  z=list(map(complex,x[::2],x[1::2]))
 out={}
 for p,name in enumerate(panels):
  t=[z[i*1000+p:(i+1)*1000:5]for i in range(50)]
  if p==4:print('snapshot verification',max(abs(row[99]-phase*launch[2])for row,phase in zip(t,target)))
  for n in [1,25,50,75,100,150,200]:
   fitrow=fit([[u[99]]if n==1 else u[:n]for u in t]);out[name+str(n)]=fitrow
   print(name,n,*[('%.5g'%fitrow[k])for k in ('rank','keep','cond','err','l1','cost','fullerr','fullnorm')])
 Path('filter.json').write_text(json.dumps(out,separators=(',',':')))
