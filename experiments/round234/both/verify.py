from full_certificate import *
from choose import sets
def prove(q,r,col):
 w=[B.from_q(F(str(x))) for x in r['weights']]
 p=len(w)
 assert len(q)==p+1
 errors=[]
 for j in col:
  c=q[-1][j]-sum(w[i]*q[i][j] for i in range(p))
  errors.append(c.upper())
 noise=F(isqrt(8*sum(x.upper()**2 for x in w)//5)+1,R*10**8)
 bias=F(max(errors)*6,1000*R)
 def ceil13(x):return 1+(x*10**13).numerator//(x*10**13).denominator
 return dict(noise=ceil13(noise),bias=ceil13(bias),combined=ceil13(noise+bias))
if __name__=='__main__':
 data=json.loads(Path('selected.json').read_text())
 old=json.loads(Path('previous.json').read_text())
 out={}
 for d in (1,2,3):
  m=matrix(d)
  out[d]={}
  for tag,col in sets(d).items():
   q=dict(fresh=prove(m,data[str(d)][tag],col),frozen=prove(m,old[str(d)]['all'],col))
   print(d,tag,q,flush=True)
   out[d][tag]=q
 Path('certificate.json').write_text(json.dumps(out,indent=1))
