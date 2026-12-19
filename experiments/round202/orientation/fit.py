import math,subprocess as sp,tempfile,json,cmath,itertools,gzip
from pathlib import Path
def templates(exe,q=1,D=2,L=36,shifts=[(0,0)]):
 jobs=[(D,L,m,q,b,x,y)for x,y in shifts for m,b in itertools.product((1,2),range(3))]
 rows=sp.check_output([exe],input=''.join(' '.join(map(str,j))+'\n'for j in jobs),text=True).splitlines()
 out=[]
 for k,r in enumerate(rows):
  z=list(map(float,r.split()));assert len(z)==1300
  if k%3==0:out.extend([(z[i::4],0.)for i in (0,1)])
  out.extend([(z[2::4],1.),(z[3::4],1j)])
 return out
