import math,subprocess as sp,tempfile,json,cmath,itertools,gzip
from pathlib import Path
def templates(exe,D=2,L=36,shifts=[(0,0)]):
 jobs=[(D,L,m,b,x,y)for x,y in shifts for m,b in itertools.product((1,2),range(3))]
 rows=sp.check_output([exe],input=''.join(' '.join(map(str,j))+'\n'for j in jobs),text=True).splitlines()
 out=[]
 for k,r in enumerate(rows):
  z=list(map(float,r.split()));assert len(z)==1220
  if k%3==0:out.extend([(z[i::4],0.)for i in (0,1)])
  out.extend([(z[2::4],1.),(z[3::4],1j)])
 return out
def fit(bases):
 w=[0j]*305;orth=[]
 for x,target in bases:
  v=x[:]
  for _ in range(2):
   for b in orth:
    s=math.sumprod(b,v);v=[a-s*y for a,y in zip(v,b)]
  r=math.hypot(*v)
  if r<1e-11*math.hypot(*x):continue
  b=[a/r for a in v];orth.append(b)
  s=(target-sum(a*z for a,z in zip(x,w)))/math.sumprod(b,x)
  w=[a+s*y for a,y in zip(w,b)]
 err=max(abs(sum(a*z for a,z in zip(x,w))-target)for x,target in bases)
 return w,err
def make(params):
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/predict';sp.run(['c++','-std=c++17','-O3','predict.cpp','-o',exe],check=True)
  return [fit(templates(exe,**p))for p in params]
if __name__=='__main__':
 W,err=make([{}])[0]
 print('err',err,'norm',sum(map(abs,W)))
 W0=[complex(*z)*.00032 for z in json.loads(Path('../../round197/apart/fit.json').read_text())[-1]]
 print('weight difference',math.hypot(*map(abs,[x-y for x,y in zip(W,W0)]))/math.hypot(*map(abs,W)))
