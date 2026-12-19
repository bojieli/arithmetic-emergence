from full_rank import system
from bound import solve,dot
from pathlib import Path
import json,math
def sets(d):
 U=260*d+1
 return {tag:[j*U+i for j in range(1+motion) for i in range(count)] for tag,count,motion in [
 ('base',20*d-2,0),('drift',20*d-2,1),('wide',U,0),('both',U,1)]}
def choose(Q,cols):
 A=[[v[j] for j in cols] for v in Q]
 J,g=A[:-1],A[-1]
 s=math.sqrt(8/5)*1.e-8
 R=[[dot(x,y)+(s/.006)**2*(i==j) for i,x in enumerate(J)] for j,y in enumerate(J)]
 w=solve(R,[dot(x,g) for x in J])
 residual=[x-dot(w,v) for x,v in zip(g,zip(*J))]
 scale=min(.003/sum(map(abs,residual)),.25*s/math.sqrt(sum(dot(row,residual)**2 for row in J)))
 coeff=[x*scale for x in residual]
 return dict(weights=w,direction=coeff,predicted=2*dot(g,coeff),l1=sum(map(abs,coeff)))
if __name__=='__main__':
 out={}
 for d in (1,2,3):
  q=system(d)
  out[d]={}
  for tag,cols in sets(d).items():
   z=choose(q,cols)
   print(d,tag,z['predicted'],z['l1'])
   out[d][tag]=z
 Path('selected.json').write_text(json.dumps(out,indent=1))
